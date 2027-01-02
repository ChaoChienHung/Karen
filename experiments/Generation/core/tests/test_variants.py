"""Contracts every variant of this module must keep."""

import importlib
import unittest
from unittest.mock import patch

import torch

from Generation.core import pretrained, registry
from Generation.core.train import _build_arg_parser
from Generation.core.variant import Variant

SCRATCH = ("gpt2-dev", "llama-dev")


class Tokenizer:
    """Enough of a tokenizer for a model that only needs the vocabulary size."""

    def __len__(self):
        return 64


class RegistryTest(unittest.TestCase):
    def test_pretrained_loading_keeps_family_defaults(self):
        from Generation.GPT2 import pretrained as gpt
        from Generation.Llama import pretrained as llama

        for family, config, lora in [(gpt, gpt.GPT2PretrainedConfig(), False),
                                     (llama, llama.Llama2_7bConfig(), True)]:
            with self.subTest(model=config.model_name_or_path), \
                    patch("transformers.AutoModelForCausalLM.from_pretrained") as load, \
                    patch.object(pretrained, "BitsAndBytesConfig") as quantize, \
                    patch.object(pretrained, "prepare_model_for_kbit_training") as prepare, \
                    patch.object(pretrained, "get_peft_model") as wrap:
                result = family.load_model(config=config, tokenizer=Tokenizer(),
                                           cache_dir="cache", device_map="auto")
                load.assert_called_once_with(config.model_name_or_path, cache_dir="cache",
                                             device_map="auto", quantization_config=quantize.return_value if lora else None)
                load.return_value.resize_token_embeddings.assert_called_once_with(64)
                if lora:
                    quantize.assert_called_once_with(load_in_8bit=True)
                    prepare.assert_called_once_with(load.return_value)
                    self.assertEqual(set(wrap.call_args.args[1].target_modules), set(config.lora_target_modules))
                    self.assertIs(result, wrap.return_value)
                else:
                    prepare.assert_not_called()
                    wrap.assert_not_called()
                    self.assertIs(result, load.return_value)


    def test_every_arch_resolves_to_the_variant_it_names(self):
        self.assertTrue(registry.arches())
        for arch, module in registry.VARIANTS.items():
            with self.subTest(arch=arch):
                spec = registry.variant(arch)
                self.assertIsInstance(spec, Variant)
                self.assertEqual(spec.arch, arch)      # the name written into args.json
                self.assertEqual(spec.module, module)

    def test_every_model_type_loads_from_its_variant(self):
        for model_type, (module, name) in registry.MODEL_TYPES.items():
            with self.subTest(model_type=model_type):
                self.assertIs(registry.model_class(model_type),
                              getattr(importlib.import_module(f"Generation.{module}.model"), name))
        self.assertIsNone(registry.model_class("gpt2"))   # transformers already knows this one

    def test_a_tokenizer_name_is_always_available(self):
        for arch in registry.arches():
            with self.subTest(arch=arch):
                self.assertTrue(registry.default_tokenizer_name(arch, registry.variant(arch).model_name_or_path))


class ArgumentTest(unittest.TestCase):
    def test_defaults_alone_are_enough_to_start(self):
        for arch in registry.arches():
            with self.subTest(arch=arch):
                args = _build_arg_parser(registry.variant(arch)).parse_args([])
                self.assertEqual(args.engine, "trainer")
                self.assertEqual(args.seed, 42)

    def test_each_variant_keeps_its_own_settings(self):
        """A variant's options come from its own config, not from another variant's."""
        pretrained = _build_arg_parser(registry.variant("gpt2")).parse_args([])
        self.assertEqual(pretrained.lora_target_modules, "c_attn,c_proj")
        llama = _build_arg_parser(registry.variant("Llama-2-7b")).parse_args([])
        self.assertEqual(llama.lora_target_modules, "q_proj,v_proj")

    def test_variants_do_not_share_an_option_name_by_accident(self):
        for arch in SCRATCH:
            with self.subTest(arch=arch):
                args = _build_arg_parser(registry.variant(arch)).parse_args(["--scratch_n_layer", "3"])
                self.assertEqual(args.scratch_n_layer, 3)


class ScratchModelTest(unittest.TestCase):
    """The models written here train; the pretrained variants need downloads, so they are not covered."""

    def build(self, arch):
        spec = registry.variant(arch)
        args = _build_arg_parser(spec).parse_args(
            ["--max_length", "16", "--scratch_n_layer", "2", "--scratch_n_head", "2", "--scratch_d_model", "32"])
        return spec.build(args, Tokenizer())

    def test_one_step_changes_the_weights(self):
        for arch in SCRATCH:
            with self.subTest(arch=arch):
                torch.manual_seed(0)
                model = self.build(arch)
                ids = torch.randint(0, 64, (2, 8))
                loss = model(input_ids=ids, labels=ids).loss
                self.assertTrue(torch.isfinite(loss))
                loss.backward()
                self.assertTrue(any(p.grad is not None and p.grad.abs().sum() > 0 for p in model.parameters()))

    def test_the_same_seed_gives_the_same_loss(self):
        losses = []
        for _ in range(2):
            torch.manual_seed(0)
            model = self.build("gpt2-dev")
            ids = torch.arange(16).reshape(2, 8)
            losses.append(model(input_ids=ids, labels=ids).loss.item())
        self.assertEqual(losses[0], losses[1])


if __name__ == "__main__":
    unittest.main()

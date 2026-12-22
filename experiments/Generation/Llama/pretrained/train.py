"""Train this variant.

    python -m Generation.Llama.pretrained.train [options]

The loop, the dataset and the run layout are shared; see Generation/core/train.py.
"""

from Generation.core.train import main

from .variant import VARIANT

if __name__ == "__main__":
    main(VARIANT)

"""Datasets: evaluation/eval_sets/<set>.jsonl holds one {"id", "prompt", "answer"} per line."""
import hashlib
import json

from core import ROOT


def load_cases(name, split):
    """Return the cases and a fingerprint of the file. These sets have no separate test split."""
    if split != 'validation':
        raise SystemExit(f'{name} has no {split} split; the offline sets are for validation only.')
    raw = (ROOT / 'evaluation/eval_sets' / f'{name}.jsonl').read_bytes()
    rows = [json.loads(line) for line in raw.decode('utf-8').splitlines() if line.strip()]
    if any('answer' not in row for row in rows):
        raise SystemExit(f'{name} has no answers to score against; use llm.eval for it.')
    return [{'id': row['id'], 'group': name, 'request': {'prompt': row['prompt']}, 'expected': row['answer']}
            for row in rows], hashlib.sha256(raw).hexdigest()


def load_context(name):
    """No data is shared between cases."""
    return {}, ''

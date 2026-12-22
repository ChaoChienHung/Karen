import unittest

from core.data import load_cases
from core.scoring import score


class DataTest(unittest.TestCase):
    def test_exact_match_set(self):
        cases, _ = load_cases('exact_match', 'validation')
        self.assertEqual(score(cases, {c['id']: c['expected'] for c in cases}), {'exact_match': 1.0})
        self.assertEqual(score(cases, {c['id']: '' for c in cases}), {'exact_match': 0.0})

    def test_sets_that_cannot_be_scored_are_refused(self):
        for name, split in (('exact_match', 'test'), ('smoke_prompts', 'validation')):
            with self.assertRaises(SystemExit):
                load_cases(name, split)


if __name__ == '__main__':
    unittest.main()

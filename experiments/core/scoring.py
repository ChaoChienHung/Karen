"""How results are judged. This is the only file to replace when the metric changes.

  keep(result)           what to save of a pipeline's result for one case
  correct(case, output)  whether that case counts as solved; used for the paired test
  score(cases, outputs)  metrics to report; core.compare shows the top-level numbers
"""


def keep(result):
    return result['text'].strip()


def correct(case, output):
    return output == case['expected']


def score(cases, outputs):
    return {'exact_match': sum(correct(c, outputs[c['id']]) for c in cases) / len(cases)}

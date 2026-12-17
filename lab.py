"""20 · Why does a model say “I can’t answer”?"""
import json
import math


def sigmoid(x):
    return 1/(1+math.exp(-x))


def lab20(rng):
    """Separate action, reason and wording for the archive assistant."""
    rows = []
    for s, m, q in [(1, 0, .2), (1, 0, .8), (0, 1, .8), (1, 1, .8)]:
        year, seal, gap = 2-2*s-2*m, 3*s, 3*m
        margin = math.log(math.exp(seal)+math.exp(gap))-year
        rows.append(dict(sealed=s, missing=m, wording=q, decision_margin=margin,
                         reason_margin=seal-gap, apology_rate=q*sigmoid(margin)))
    return rows


if __name__ == "__main__":
    result = lab20(None)
    print(json.dumps(result, indent=2, allow_nan=False))

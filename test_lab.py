import math
import unittest
from lab import lab20


def same(value, expected):
    if isinstance(expected, (float, int)):
        if not math.isclose(value, expected, rel_tol=1e-9, abs_tol=1e-10):
            raise AssertionError(f"Observed {value}, expected {expected}")
    else:
        for x, y in zip(value, expected, strict=True):
            same(x, y)


class Chapter20(unittest.TestCase):
    def test_experiment(self):
        r = lab20(None)
        same(r[0]['decision_margin'], r[1]['decision_margin'])
        same(r[0]['apology_rate']*4, r[1]['apology_rate'])


if __name__ == "__main__":
    unittest.main()

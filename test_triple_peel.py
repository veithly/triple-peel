from itertools import combinations
from random import Random
import unittest
from triple_peel import plan, verify


def oracle(n, rules):
    rows = [frozenset(t) for t in rules]
    for seed in combinations(range(n), 4):
        seen = frozenset(seed)
        if len({r for r in rows if r <= seen}) != 4:
            continue
        for _ in range(n):
            seen = seen.union(*(r for r in rows if len(r & seen) >= 2))
        if len(seen) == n:
            return True
    return False


class PlannerTests(unittest.TestCase):
    basis = list(combinations(range(4), 3))

    def test_minimum(self):
        self.assertEqual(plan(4, self.basis), (tuple(range(4)), ()))
        self.assertIsNone(plan(3, [(0, 1, 2)]))

    def test_exhaustive(self):
        total = list(combinations(range(5), 3))
        for mask in range(1 << len(total)):
            rows = [t for i, t in enumerate(total) if mask >> i & 1]
            result = plan(5, rows)
            self.assertEqual(result is not None, oracle(5, rows))
            if result:
                self.assertTrue(verify(5, rows, result))

    def test_random(self):
        rng = Random(6)
        for n in range(4, 11):
            for _ in range(50):
                rows = [e for e in combinations(range(n), 3) if rng.randrange(4) == 0]
                result = plan(n, rows)
                self.assertEqual(result is not None, oracle(n, rows))
                if result:
                    self.assertTrue(verify(n, rows, result))

    def test_corrupt(self):
        edges = self.basis + [(1, 2, 4)]
        for bad in [None, [None, None], ([0,1,2,3], [(2,2,4)]),
                    ([0,1,2,3], [(0,1,2)]), ([0,1,2,3], [(0,2,4)]),
                    ([0,1,2,3], [(True,2,4)])]:
            self.assertFalse(verify(5, edges, bad))

    def test_bad_input(self):
        for row in [(1,1,2), (0,1), (-1,2,3), (1,2,4), (1,2,False)]:
            with self.assertRaises(ValueError):
                plan(4, [row])

    def test_reordering(self):
        rules = self.basis + [(3,4,5), (1,3,4)]
        self.assertEqual(plan(6, rules), plan(6, [r[::-1] for r in rules * 2]))


if __name__ == '__main__':
    unittest.main()

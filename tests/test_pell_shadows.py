"""Regression tests for PS1–PS3 using explicit sets and reference orbits."""

import unittest
from collections import Counter
from itertools import pairwise, product

from src import homometry
from src.pell_shadows import bounds, lengths, support


class TestPellShadows(unittest.TestCase):
    def test_first_pair(self):
        self.assertEqual(lengths(5), (1, 3, 7, 17, 41, 99))
        self.assertEqual(support(2, 1), (0, 1, 5, 10, 11, 13, 16))
        self.assertEqual(support(2, 3), (0, 1, 3, 6, 11, 12, 16))
        self.assertEqual(bounds(8)["first_no_wrap"], 3769)

    def test_domain(self):
        for args in [(0, 0), (2, -1), (3, 8), (3, 0, 16), (3, 0, 26)]:
            with self.assertRaises(ValueError):
                support(*args)

    def test_integer_differences(self):
        for r in range(1, 5):
            u = lengths(r)
            h = sum(u[1:])
            for k in {u[-1], u[-1] + u[-2], h, h + 1, h + 7}:
                sets = [support(r, w, k) for w in range(1 << r)]
                self.assertEqual(len(set(sets)), 1 << r)
                expected = Counter(y - x for x, y in product(sets[0], repeat=2))
                for a, b in zip(sets, reversed(sets)):
                    self.assertEqual(len(a), k)
                    self.assertEqual(a, tuple(k + h - 1 - x for x in reversed(b)))
                    self.assertEqual(
                        Counter(y - x for x, y in product(a, repeat=2)), expected
                    )

    def test_cyclic_range_against_reference(self):
        for r in range(2, 5):
            row = bounds(r)
            k, d = row["k"], row["span"]
            words = [support(r, w) for w in range(1 << r)]
            for a in words:
                gaps = [y - x for x, y in pairwise(a)]
                self.assertEqual(max(gaps), 3 * k - d)
                self.assertEqual(gaps.count(3 * k - d), 1)
            for n in range(d + 1, row["all_n_from"] + 1):
                self.assertEqual(len({homometry.icv(a, n) for a in words}), 1)
                classes = {homometry.dihedral_canon(a, n) for a in words}
                self.assertEqual(
                    len(classes), row["classes"] // (2 if n == 3 * k else 1)
                )

    def test_exceptional_reflection(self):
        for r in range(2, 8):
            u = lengths(r)
            pivot = u[-2] - 1 + sum(u[1:-1])
            mask = (1 << (r - 1)) - 1
            for w in range(mask + 1):
                a = support(r, w)
                b = support(r, w ^ mask)
                self.assertNotEqual(a, b)
                self.assertEqual({(pivot - x) % (3 * u[-1]) for x in a}, set(b))


if __name__ == "__main__":
    unittest.main()

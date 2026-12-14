"""Regression and independent checks for the nine-point triples."""

from collections import Counter
from itertools import combinations
from math import gcd
from random import Random
import unittest

from src.homometry import icv, dihedral_canon
from src.pell_shadows import history_support
from src.third_arrangement import (
    COLUMNS,
    anchored_fibre,
    correlation,
    lifted_fibres,
    orbit,
    strides,
    triple,
)


class TestThirdArrangement(unittest.TestCase):
    def test_42_affine_explanation(self):
        a, b = (history_support(((1, 2), (4, 5)), w) for w in range(2))
        c = (0, 1, 3, 4, 6, 7, 20, 32, 35)
        self.assertEqual(set(c), {(1 - 13 * x) % 42 for x in a})
        self.assertEqual(set(b), {(14 - 13 * x) % 42 for x in b})
        self.assertEqual(
            {dihedral_canon(s, 42) for s in (a, b, c)},
            {dihedral_canon(s, 42) for s in triple(14)},
        )
        self.assertEqual(len(strides(14)), 9)

    def test_strip_involution(self):
        u, v, w = ({(x, y) for x, col in enumerate(t) for y in col} for t in COLUMNS)
        for a, b in ((u, w), (w, u), (v, v)):
            self.assertEqual({(i, (-i - j) % 3) for i, j in a}, b)
        self.assertEqual(
            len(
                {
                    tuple(
                        sorted(
                            Counter(
                                (x - z, (j - k) % 3) for x, j in t for z, k in t
                            ).items()
                        )
                    )
                    for t in (u, v, w)
                }
            ),
            1,
        )

    def test_both_complete_searches(self):
        for m in range(8, 23):
            n = 3 * m
            lifted, _ = lifted_fibres(m)
            for u in (1, m + 1, 2 * m + 1):
                family = triple(m, u)
                classes = {dihedral_canon(s, n) for s in family}
                self.assertEqual(len(classes), 3)
                self.assertEqual(classes, lifted[correlation(family[0], n)])
                self.assertEqual(classes, anchored_fibre(icv(family[0], n), n)[0])

    def test_stride_equivalence(self):
        for m in range(8, 23):
            n = 3 * m
            by_vector = {}
            for u in range(n):
                if gcd(u, m) == 1:
                    by_vector.setdefault(icv(triple(m, u)[0], n), set()).add(u)
            expected = {frozenset((u, (m - u) % n)) for u in strides(m)}
            self.assertEqual({frozenset(p) for p in by_vector.values()}, expected)
        self.assertNotEqual(icv(triple(14, 1)[0], 42), icv(triple(14, -1)[0], 42))

    def test_random_larger_circles(self):
        rng = Random(42)
        for _ in range(60):
            m = rng.randint(23, 180)
            n = 3 * m
            u = rng.choice(strides(m))
            family = triple(m, u)
            self.assertEqual(len({icv(s, n) for s in family}), 1)
            self.assertEqual(len({dihedral_canon(s, n) for s in family}), 3)
            for s in family:
                self.assertEqual(orbit(s, n), dihedral_canon(s, n))
                self.assertEqual(correlation(s, n), correlation(family[0], n))
            mirrored = triple(m, m - u)
            self.assertEqual(
                {orbit(s, n) for s in mirrored}, {orbit(s, n) for s in family}
            )

    def test_line_and_largest_gap(self):
        for m in range(8, 80):
            a, b, c = triple(m)
            a, b = (sorted((x + m - 1) % (3 * m) for x in s) for s in (a, b))
            self.assertEqual(
                Counter(y - x for x, y in combinations(a, 2)),
                Counter(y - x for x, y in combinations(b, 2)),
            )
            self.assertEqual(max(y - x for x, y in zip(c, c[1:] + (3 * m,))), m - 1)

    def test_invalid_input(self):
        for m, u in ((7, 1), (14, 7), (12, 3), (8, 0)):
            with self.assertRaises(ValueError):
                triple(m, u)
        with self.assertRaises(ValueError):
            anchored_fibre((1,) * 21, 42)


if __name__ == "__main__":
    unittest.main()

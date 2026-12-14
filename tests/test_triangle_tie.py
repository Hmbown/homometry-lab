"""Independently check every triangle and every four-site window in the film."""

from collections import Counter
from itertools import combinations
import unittest

from src.homometry import dihedral_canon, icv
from src import triangle_tie as t


class TriangleTie(unittest.TestCase):
    def test_tie(self):
        t.verify()
        a, b = t.ROWS
        self.assertNotEqual(dihedral_canon(a, 18), dihedral_canon(b, 18))
        self.assertEqual(icv(a, 18), icv(b, 18))
        decks = [
            Counter(dihedral_canon(s, 18) for s in combinations(row, 3))
            for row in (a, b)
        ]
        self.assertEqual(decks[0], decks[1])
        self.assertEqual((decks[0].total(), len(decks[0])), (84, 27))
        for row, s in zip((a, b), ((2, 8, 14), (1, 7, 13))):
            self.assertTrue(set(s) <= set(row))
            self.assertEqual(dihedral_canon(s, 18), (0, 6, 12))

    def test_four(self):
        def fours(row):
            return sum(
                dihedral_canon(p, 18) == (0, 1, 2, 3) for p in combinations(row, 4)
            )

        self.assertEqual([fours(row) for row in t.ROWS], [2, 1])

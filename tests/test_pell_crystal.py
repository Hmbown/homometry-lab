"""Check the illustrated inverse problem independently against interval classes."""

from itertools import combinations
import unittest

from src.homometry import dihedral_canon, icv
from src.pell_diffraction import ROWS, intensities, reconstruct, triples, amplitudes


class Crystal(unittest.TestCase):
    def test_exact_search(self):
        self.assertEqual(reconstruct(), (495, 48, sorted(ROWS), 24))
        data = tuple((x, 0) for x in [16] + [2, 4] * 5 + [2])
        minor = dihedral_canon((0, 3, 7), 12)
        fits = set()
        for row in combinations(range(12), 4):
            match = icv(row, 12) == (1,) * 6
            self.assertEqual(intensities(row) == data, match, row)
            if match:
                fits.add(dihedral_canon(row, 12))
            expected = [
                t for t in combinations(row, 3) if dihedral_canon(t, 12) == minor
            ]
            self.assertEqual(triples(row), expected)
        self.assertEqual(fits, set(ROWS))

    def test_wave_and_triangle(self):
        a, b = ROWS
        self.assertAlmostEqual(amplitudes(a)[6], 2)
        self.assertAlmostEqual(amplitudes(b)[6], -2)
        self.assertEqual(triples(a), [])
        self.assertEqual(triples(b), [(0, 3, 7)])

    def test_music(self):
        try:
            from src.pell_crystal import CUTS, music
        except ModuleNotFoundError as exc:
            if exc.name in ("PIL", "numpy"):
                self.skipTest(str(exc))
            raise
        self.assertEqual(CUTS[-1], 64)
        score = list(music())
        for t, expected in [(13.45, ROWS[0]), (16.45, ROWS[1]), (32, (0, 3, 7))]:
            self.assertEqual(
                sorted(k - 60 for s, k, _, _ in score if s == t), list(expected)
            )

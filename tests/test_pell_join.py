"""Independent checks for PM1, the finite pairs and the search."""

from collections import Counter
from itertools import combinations
from pathlib import Path
import runpy
import subprocess
import tempfile
import unittest

from src.homometry import dihedral_canon
from src.pell_join import PAIRS, absent, bits, line, verify
from src.pell_shadows import lengths, support

ROOT = Path(__file__).resolve().parents[1]


class Join(unittest.TestCase):
    def test_reference(self):
        check = runpy.run_path(str(ROOT / "results/2026-12-13-pell-join/missing.py"))[
            "check_depth"
        ]
        for d in range(2, 7):
            check(d)
        for d, n in ((2, 17), (3, 47), (4, 109)):
            for w in range(1 << (d - 1)):
                dots = support(d, w)
                x = bits(lengths(d), w)
                self.assertEqual(x, sum(1 << v for v in dots))
                ref = Counter(dihedral_canon(t, n) for t in combinations(dots, 3))
                for a, b in PAIRS[d]:
                    self.assertEqual(
                        line(x, a, b), ref[dihedral_canon((0, a, a + b), n)]
                    )

    def test_positive(self):
        for d in range(2, 15):
            n, count, ties = verify(d, PAIRS[d])
            self.assertEqual((count, ties), (1 << (d - 1), []))
            self.assertTrue(
                any(
                    n - a - b in (lengths(d)[-1], 2 * lengths(d)[-1])
                    for a, b in PAIRS[d]
                )
            )

    def test_failed_candidate(self):
        self.assertEqual(
            verify(12, ((15226, 65564), (2423, 31046))),
            (128111, 2047, [(1144, 1149, (6334, 11713))]),
        )
        self.assertEqual(set(absent(3, 47)), {17, 34, 41, 44, 45, 46})
        with self.assertRaises(ValueError):
            verify(3, ((2, 8), (9, 15)))

    def test_search(self):
        with tempfile.TemporaryDirectory() as temp:
            exe = Path(temp) / "search"
            subprocess.run(
                ["c++", "-std=c++17", "-O3", "src/pell_join_search.cpp", "-o", exe],
                check=True,
            )
            result = subprocess.run(
                [str(exe), "7", "1567", "893", "2000", "300", "50"],
                capture_output=True,
                text=True,
                check=True,
            )
            d, n, _, bad, a, b, c, e = map(
                int, result.stdout.strip().splitlines()[-1].split()
            )
            self.assertEqual((d, n, bad), (7, 1567, 0))
            self.assertEqual(verify(d, ((a, b), (c, e))), (1567, 64, []))

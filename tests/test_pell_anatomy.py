"""Check PA1–PA3, including independent polynomial counts and seam cases."""

from itertools import combinations
import json
from pathlib import Path
import runpy
import unittest

import numpy as np
from src.homometry import dihedral_canon
from src.pell_local import LocalPanel
from src.pell_panels import PellPanels
from src.pell_shadows import support, lengths
from src.pell_transfer import certificate, prediction
from src.minimum_measurements import counts, masks

root = Path(__file__).resolve().parents[1] / "results" / "2026-12-12-pell-anatomy"
record = json.loads((root / "checks.json").read_text())


class Anatomy(unittest.TestCase):
    def test_closure(self):
        self.assertEqual(certificate(), record["line"])

    def test_base(self):
        script = runpy.run_path(str(root / "reproduce.py"))
        self.assertEqual(
            json.loads(json.dumps(script["check_small"]())), record["base"]
        )
        for d in range(1, 5):
            panel = LocalPanel(d)
            for w in range(1 << (d - 1)):
                copies = [
                    dihedral_canon(t, panel.n) for t in combinations(support(d, w), 3)
                ]
                ref = [
                    copies.count(dihedral_canon((0, a, a + b), panel.n))
                    for a, b in panel.queries
                ]
                self.assertEqual(panel.readings(w), ref)
                self.assertEqual(panel.decode(ref), w)

    def test_formula(self):
        fib = [0, 1]
        for _ in range(12):
            fib.append(sum(fib[-2:]))
        for d in range(4, 10):
            rows = [masks(support(d, w), None) for w in range(1 << d)]
            u = lengths(d)
            x = counts(rows, (2, 3))
            for w, v in enumerate(x):
                k = w & 7
                step = fib[d - 1] if k in (0, 7) else fib[d - 4] if k in (3, 4) else 0
                self.assertEqual(v - x[1], step)
            for j in range(1, d - 1):
                p, q = u[j], u[j - 1]
                x = counts(rows, (q, p + q))
                for w, v in enumerate(x):
                    e = ((w ^ (w >> 1)) >> j) & 1
                    self.assertEqual(v - x[0], e * (p - q) * fib[d - j - 2])
                h = d - j - 4
                if h < 0:
                    continue
                x = counts(rows, (p, 8 * p + 3 * q))
                for w, v in enumerate(x):
                    idx = ((w >> j) & 7) ^ (7 if (w >> (j + 3)) & 1 else 0)
                    self.assertEqual(
                        v - x[0], prediction(idx, p, q, fib[h + 1] - fib[h], fib[h])
                    )

    def test_windows(self):
        for j in range(3, 9):
            s, r, q, p = lengths(j)[-4:]
            L = p + 2 * q
            # H above level j+1 has no effect in these windows.
            starts = [
                sum(1 << x for x in support(j + 1, w) if x < L)
                for w in range(1 << (j + 1))
            ]
            for w in range(1 << j):
                total = sum(
                    (x & (x >> a)).bit_count()
                    for x in (starts[w], starts[-1 - w])
                    for a in (q, p + q)
                )
                self.assertLessEqual(total, r + s + (q + r) // 2)

    def test_readers(self):
        for d in [11, 14, 15, 18]:
            m = PellPanels(d)
            words = np.arange(1 << (d - 1))
            for circle in [False, True]:
                panel = LocalPanel(d, circle)
                for (j, read), pattern in zip(panel.local, panel.queries):
                    x = m.column(*pattern, panel.n)
                    width = 3 if 1 <= j <= d - 14 and (j - 1) % 3 == 0 else 1
                    target = ((words ^ (words >> 1)) >> j) & ((1 << width) - 1)
                    np.testing.assert_array_equal(
                        np.fromiter(map(read, x), int), target
                    )
                for w in [0, len(words) // 3, len(words) - 1]:
                    values = [m.column(*g, panel.n)[w] for g in panel.queries]
                    self.assertEqual(panel.readings(w), values)
                    self.assertEqual(panel.decode(values), w)

    def test_pairing_controls(self):
        panels = json.loads(
            (root.parent / "2026-12-12-scaling" / "panels.json").read_text()
        )
        for name in ("S23-a", "S23-b"):
            self.assertEqual(record["23"]["panels"][name]["verified"], panels[name])
        for depth, originals, limits in [("20", 4, (5, 21)), ("21", 2, (8, 17))]:
            swaps = [
                v for k, v in record[depth]["combinations"].items() if "-old" not in k
            ]
            self.assertEqual(len(swaps), originals * (2 * originals - 1))
            self.assertEqual(swaps.count(0), originals)
            self.assertEqual((min(v for v in swaps if v), max(swaps)), limits)

    def test_large(self):
        for d in [23, 32, 60]:
            panel = LocalPanel(d)
            self.assertEqual(len(panel.queries), d - 1 - 2 * ((d - 12) // 3))
            w = ((1 << (d - 1)) - 1) * 17 // 37
            self.assertEqual(panel.decode(panel.readings(w)), w)
        panel = LocalPanel(23)
        levels = sorted(panel.count(i << 1, (3, 27), None) for i in range(8))
        self.assertEqual(min(np.diff(levels)), 3194)
        self.assertEqual(panel.count(0, (3, 27), None), 1255816074)
        for key in ["S23-a", "S23-b"]:
            row = record["23"]["panels"][key]["verified"]
            self.assertEqual(row["answer_pairs"], 4194303)
            (tie,) = row["exceptions"]
            for w, v in zip(tie["words"], tie["third"]):
                self.assertEqual(
                    [panel.count(w, (a, t - a), panel.n) for _, a, t in row["offsets"]],
                    tie["counts"],
                )
                self.assertEqual(panel.count(w, (1, 8), panel.n), v)
            self.assertNotEqual(*tie["third"])


if __name__ == "__main__":
    unittest.main()

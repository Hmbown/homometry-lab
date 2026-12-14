"""RP1 direct polynomial checks, RP2 certificate and S20 decoder regression."""

from pathlib import Path
from itertools import combinations
import json
import runpy
import unittest
from src.homometry import dihedral_canon
from src.pell_shadows import lengths, support, bounds
from src.pell_gap_obstruction import lookup
from src.minimum_measurements import counts, masks

root = Path(__file__).resolve().parents[1] / "results"
repair = root / "2026-12-12-pell-repair"
scaling = root / "2026-12-12-scaling"


class Repair(unittest.TestCase):
    def test_new_decoder(self):
        decode = runpy.run_path(str(scaling / "decode.py"))["lookup"]
        self.assertEqual(
            decode("S20-old", 13665951, 15506404)["words"], [319688, 319698]
        )
        for x, y, w in [(13899824, 12856061, 319688), (13899778, 12855998, 319698)]:
            self.assertEqual(decode("S20", x, y), dict(words=[w]))

    def test_pairs(self):
        panels = json.loads((scaling / "panels.json").read_text())
        for key in ["S20", "S20-b", "S20-c", "S20-d", "S21", "S21-b", "S22"]:
            row = panels[key]
            self.assertEqual(row["ties"], 0)
            self.assertEqual(row["classes"], row["answer_pairs"])
            self.assertTrue(all(v < row["classes"] for v in row["distinct_counts"]))
            p, q = lengths(int(key[1:3]))[-1:-3:-1]
            for _, a, c in row["offsets"]:
                residues = [
                    (gap * pow(q, -1, p)) % p for gap in (a, c - a, row["n"] - c)
                ]
                self.assertGreaterEqual(
                    sum(min(v, p - v) > p // 12000 for v in residues), 2
                )

    def test_obstruction(self):
        table = json.loads((repair / "obstruction.json").read_text())
        self.assertEqual(json.loads(json.dumps(lookup())), table)
        self.assertEqual(table["triples"], 30)
        self.assertEqual(
            [row["abs_e"] for row in table["rows"] if row["tie"] is None],
            [3, 44, 45, 54, 55, 96],
        )
        for e in [40, 43]:
            self.assertEqual(table["rows"][e]["tie"], [0, 1])

    def test_shortest(self):
        rows = json.loads((repair / "checks.json").read_text())
        for d in range(2, 10):
            n = rows[str(d)]["n"]
            u = lengths(d)
            p, q, r = u[-1], u[-2], u[-3]
            D = bounds(d)["span"]
            points = [support(d, w) for w in range(1 << (d - 1))]
            for mod, g in [(None, 3 * p - D), (n, min(n - D, 3 * p - D))]:
                values = counts([masks(s, mod) for s in points], (q - r, r + g), mod)
                for i in range(len(values) // 2):
                    self.assertIn(values[i] - values[-1 - i], (1, 2) if mod else (-1,))
                if d <= 4 and mod:
                    pattern = dihedral_canon((0, q - r, q + g), mod)
                    for s, x in zip(points, values):
                        self.assertEqual(
                            x,
                            sum(
                                dihedral_canon(t, mod) == pattern
                                for t in combinations(s, 3)
                            ),
                        )
        for d in range(2, 23):
            row = rows[str(d)]
            self.assertEqual(sum(row["circle"].values()), 1 << (d - 2))
            self.assertEqual(row["line"], {"-1": 1 << (d - 2)})


if __name__ == "__main__":
    unittest.main()

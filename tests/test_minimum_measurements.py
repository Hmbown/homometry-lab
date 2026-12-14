"""Reference orbit counts, exact cubic controls, and finite panel regressions."""

import csv
import json
import unittest
from collections import Counter
from itertools import combinations, product
from pathlib import Path

from src.homometry import dihedral_canon
from src.minimum_measurements import (
    candidates,
    collisions,
    counts,
    decode,
    direct_count,
    gap_pairs,
    masks,
    spectral_interval,
    threshold_edges,
)

root = Path(__file__).resolve().parents[1] / "results/2026-12-12-minimum-measurements"


def folded(s, n):
    h = Counter((x + y - 2 * z) % n for x, y, z in product(s, repeat=3))
    return tuple(h[i] + h[n - i] - 2 * h[0] for i in range(1, n // 2 + 1))


class TestMeasurements(unittest.TestCase):
    def test_reference(self):
        for n in (5, 7, 11, 13, 17, 19):
            s = tuple(x for x in range(n) if x % 4 != 1)
            reference = Counter(dihedral_canon(t, n) for t in combinations(s, 3))
            row = masks(s, n)
            for a, b in combinations(range(1, n), 2):
                ab = (a, b - a)
                val = reference[dihedral_canon((0, a, b), n)]
                self.assertEqual(counts([row], ab, n), (val,))
                self.assertEqual(direct_count(s, ab, n), val)
            reps = [
                dihedral_canon((0, a, a + b), n)
                for a, seconds in gap_pairs(n, n - 1)
                for b in seconds
            ]
            self.assertEqual(len(set(reps)), len(reps))
            self.assertEqual(len(reps), (n * n - 1) // 12)
            for a, seconds in gap_pairs(None, n - 1):
                for b in seconds:
                    self.assertEqual(
                        counts([masks(s, None)], (a, b)), (direct_count(s, (a, b)),)
                    )

    def test_invalid(self):
        for n in [3, 9, 15]:
            with self.assertRaises(ValueError):
                counts([], (1, 2), n)
        with self.assertRaises(ValueError):
            counts([], (1, 4), 5)
        with self.assertRaises(ValueError):
            threshold_edges([(0, 0)] * 4, [(1, 2)])
        with self.assertRaises(ValueError):
            decode([dict(i=2, j=3)], [True])

    def test_panels(self):
        info = json.loads((root / "panels.json").read_text())
        points = candidates()
        for n, name, radius in [(3769, "circle", 4), (None, "line", 5)]:
            p = info[name]
            rows = [masks(s, n) for s in points]
            with (root / (name + "-codes.csv")).open() as f:
                records = list(csv.DictReader(f))
            cols = [counts(rows, (a, c - a), n) for _, a, c in p["offsets"]]
            self.assertEqual(collisions(cols), 0)
            self.assertEqual([len(set(c)) for c in cols], p["distinct"])
            for k, col in zip(("first", "second"), cols):
                self.assertEqual(col, tuple(int(r[k]) for r in records))
            tree = p["tree"]
            self.assertEqual(len(tree), 7)
            values = [counts(rows, (e["a"], e["b"]), n) for e in tree]
            for w, row in enumerate(zip(*values)):
                for delta in (0, -radius, radius):
                    bits = [v + delta >= e["threshold"] for e, v in zip(tree, row)]
                    self.assertEqual(decode(tree, bits), w)
                    self.assertEqual(
                        "".join(str(int(b)) for b in bits), records[w]["bits"]
                    )
            filename = name + ".json"
            chunks = json.loads((root / filename).read_text())["chunks"]
            self.assertEqual(chunks[0]["lo"], 1)
            self.assertEqual(chunks[-1]["hi"], (3769 // 3 if n else 3768 // 2) + 1)
            self.assertTrue(all(a["hi"] == b["lo"] for a, b in zip(chunks, chunks[1:])))
            total = sum(c["patterns"] for c in chunks)
            self.assertEqual(
                total,
                json.loads((root / "independent.json").read_text())[name]["patterns"],
            )
            self.assertEqual(total, 1183780 if n else 3549456)

    def test_spectrum(self):
        intervals = [spectral_interval(w) for w in range(128)]
        with (root / "spectrum.csv").open() as f:
            self.assertEqual(
                intervals,
                [
                    (int(r["lower_milli"]), int(r["upper_milli"]))
                    for r in csv.DictReader(f)
                ],
            )
        ordered = sorted(intervals)
        self.assertGreater(
            min(b[0] - a[1] for a, b in zip(ordered, ordered[1:])), 44500
        )

    def test_cubic_needs_distances(self):
        a, b = (0, 1, 4), (0, 2, 7)
        self.assertNotEqual(dihedral_canon(a, 13), dihedral_canon(b, 13))
        self.assertEqual(folded(a, 13), folded(b, 13))
        for p in [3, 5, 7, 11, 13]:
            for k in range(1, p):
                seen = {}
                for s in combinations(range(p), k):
                    dist = tuple(
                        sorted(min(y - x, p - y + x) for x, y in combinations(s, 2))
                    )
                    key = dist, folded(s, p)
                    cls = dihedral_canon(s, p)
                    self.assertEqual(seen.setdefault(key, cls), cls)


if __name__ == "__main__":
    unittest.main()

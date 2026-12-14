"""Independent small-set tests of ST1–ST3, plus the large panel receipts."""

from collections import Counter
from itertools import combinations
import json
import runpy
from pathlib import Path
import unittest
import numpy as np
from sympy import nextprime
from src.homometry import dihedral_canon
from src.minimum_measurements import direct_count, counts, masks
from src.pell_panels import PellPanels
from src.pell_shadows import support, lengths
from src.two_count_digits import design, probes, readouts, recover, tiny_support


class Scaling(unittest.TestCase):
    def test_digits(self):
        for r in (1, 2):
            _, _, k, D = design(r)
            for w in range(2 ** (r + 1)):
                s = tiny_support(r, w)
                self.assertEqual((len(set(s)), s[0], s[-1]), (k, 0, D))
                xy = readouts(r, w)
                self.assertEqual(recover(r, *xy), w)
                for n in [None, 2 * D + 1]:
                    self.assertEqual(
                        tuple(direct_count(s, (a, b - a), n) for _, a, b in probes(r)),
                        xy,
                    )
        for r in [19, 99]:
            w = (1 << r) + 37
            self.assertEqual(recover(r, *readouts(r, w)), w)
        with self.assertRaises(ValueError):
            recover(1, 0, 12)

    def test_single_obstruction(self):
        shapes = []
        for w in range(4):
            s = tiny_support(1, w)
            pairs = Counter(y - x for x, y in combinations(s, 2))
            if w == 0:
                base = pairs
            self.assertEqual(pairs, base)
            shapes.append(
                Counter(tuple(sorted((b - a, c - b))) for a, b, c in combinations(s, 3))
            )
        all_shapes = set().union(*shapes)
        self.assertEqual(len(all_shapes), 44844)
        self.assertLessEqual(
            max(len({row[t] for row in shapes}) for t in all_shapes), 3
        )

    def test_reference(self):
        for d in (2, 3):
            for top in (0, 1):
                m = PellPanels(d, top)
                k = m.u[-1] + top * m.u[-2]
                n = m.span + 1
                while n % 3 == 0:
                    n += 1
                s = [support(d, w, k) for w in range(2 ** (d - 1))]
                ref = [
                    Counter(dihedral_canon(tr, n) for tr in combinations(row, 3))
                    for row in s
                ]
                for a in range(1, n // 3 + 1):
                    for b in range(a, (n - a) // 2 + 1):
                        key = dihedral_canon((0, a, a + b), n)
                        self.assertEqual(list(m.column(a, b, n)), [v[key] for v in ref])
        for d in (4, 6, 8, 9):
            for top in (0, 1):
                m = PellPanels(d, top)
                k = m.u[-1] + top * m.u[-2]
                for n in (None, int(nextprime(m.span))):
                    rows = [masks(support(d, w, k), n) for w in range(2 ** (d - 1))]
                    for a, b in [(1, 2), (m.span // 7, m.span // 5), (1, 1)]:
                        self.assertEqual(
                            tuple(m.column(a, b, n)), counts(rows, (a, b), n)
                        )

    def test_exact_span(self):
        # Enumerate the extremes of every short arc and count its interior
        # points. At these lengths each triple has one unique such arc.
        def hist(row, n, limit):
            result = np.zeros(limit + 1, dtype=np.int64)
            r = list(row)
            if n:
                r += [x + n for x in row]
            for i in range(len(row)):
                for j in range(i + 2, len(r)):
                    span = r[j] - r[i]
                    if span > limit:
                        break
                    result[span] += j - i - 1
            return result

        for d in range(2, 7):
            u = lengths(d)
            p, q = u[-1], u[-2]
            D = PellPanels(d).span
            g = 3 * p - D
            for n in [None, D + 1, 3 * p - 1, 3 * p, 3 * p + 1, 2 * D + 1]:
                edge = q + min(g, n - D if n else g)
                for w in range(1 << (d - 2)):
                    a = hist(support(d, w), n, edge)
                    b = hist(support(d, (1 << (d - 1)) - 1 - w), n, edge)
                    self.assertTrue(np.array_equal(a[:-1], b[:-1]))
                    self.assertEqual(a[-1] == b[-1], n == 3 * p)

    def test_prefix_tail(self):
        # The final middle term can subtract mass before the end of the tail.
        # At d=5 it changes the upper bound 4 to the actual mass 3.
        for d in range(3, 9):
            u = lengths(d)
            h = sum(u[1 : d - 2])
            q, r, t = u[-2], u[-3], u[-4]
            for w in range(1 << (d - 2)):
                v = (1 << (d - 2)) - 1 - w
                T = support(d - 2, v, r + t)
                tail = sum(x >= q for x in T)
                upper = sum(
                    u[i] - u[i - 1] if (w >> (i - 1)) & 1 else u[i - 1]
                    for i in range(1, d - 2)
                )
                self.assertEqual(T[-1] + 1, q + h)
                self.assertLessEqual(tail, upper)
                self.assertLess(upper, t)
                if d == 5 and w == 0:
                    self.assertEqual((tail, upper), (3, 4))

    def test_lookup(self):
        fn = (
            Path(__file__).resolve().parents[1] / "results/2026-12-12-scaling/decode.py"
        )
        mod = runpy.run_path(str(fn))
        lookup = mod["lookup"]
        p = mod["data"]["L12"]["exceptions"][0]
        self.assertEqual(lookup("L12", *p["counts"])["words"], [648, 672])
        self.assertEqual(lookup("L12", *p["counts"], 1)["words"], [648])
        self.assertEqual(lookup("S8", 368, 381)["words"], [42])
        self.assertEqual(lookup("S8", 0, 0)["words"], [])

    def test_panels(self):
        data = json.loads(
            (
                Path(__file__).resolve().parents[1]
                / "results/2026-12-12-scaling/panels.json"
            ).read_text()
        )
        for d in range(2, 23):
            row = data[f"S{d}"]
            self.assertEqual(row["answer_pairs"], 1 << (d - 1))
        self.assertEqual(data["S22-old"]["all_even_words_separated"], 2**20)
        self.assertEqual(data["S9"]["scaled_tied_pairs"], 8)
        for name in ("S20-old", "S21-old", "S22-old", "T20", "T21"):
            row = data[name]
            self.assertEqual(len(row["exceptions"]), row["ties"])
            for e in row["exceptions"]:
                self.assertEqual(sum(v >= e["threshold"] for v in e["third"]), 1)


if __name__ == "__main__":
    unittest.main()

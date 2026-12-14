"""Check PL2 against full columns on small examples and the scalar decoder."""

from itertools import combinations
import unittest
import numpy as np
from src.homometry import dihedral_canon
from src.pell_shadows import support
from src.pell_panels import PellPanels
from src.pell_line import patterns, readings
from src.pell_local import LocalPanel
from src.pell_multiscale import (
    MultiscalePanel,
    budget,
    certificate,
    factors,
    fibonacci,
    schedule,
)


class Multiscale(unittest.TestCase):
    def test_certificate(self):
        self.assertEqual(
            certificate(), dict(high_rank=23, states=156, outputs=1472, products=2944)
        )

    def test_circle_caveat(self):
        table = []
        for w in range(4):
            s = support(3, w)
            triples = [dihedral_canon(t, 47) for t in combinations(s, 3)]
            table.append(
                [
                    triples.count(dihedral_canon((0, a, a + b), 47))
                    for a, b in patterns(3)
                ]
            )
        self.assertEqual(table[2], [1, 5])
        self.assertEqual(table[2], table[3])
        self.assertEqual(len(set(map(tuple, table))), 3)

    def test_counter_depth(self):
        # Compare the general block intersections with the line recurrence.
        # Skip PA3 query setup so this checks just the deep counter.
        d = 1000
        counter = LocalPanel.__new__(LocalPanel)
        counter._setup(d, False)
        word = ((1 << (d - 1)) - 1) * 57 // 97
        pair = tuple(counter.count(word, g, None) for g in patterns(d))
        self.assertEqual(pair, readings(d, word))

    def test_scalar_circle(self):
        for d in (2, 3, 4):
            panel = MultiscalePanel(d)
            n = panel.n
            for w in range(1 << (d - 1)):
                triples = [dihedral_canon(t, n) for t in combinations(support(d, w), 3)]
                for a, b in (*panel.queries, *patterns(d), (1, 1)):
                    expected = triples.count(dihedral_canon((0, a, a + b), n))
                    self.assertEqual(panel.count(w, (a, b), n), expected)

    def test_interior_pair(self):
        for j in [5, 6, 7]:
            low = PellPanels(j + 1)
            x, y = [low.column(*p) for p in patterns(j + 1)]
            x, y = x - x[0], y - y[0]
            for h in [3, 4, 6]:
                k = j + 2
                high = PellPanels(k + h)
                fib = fibonacci(h)
                cols = [high.column(*p).reshape(-1, 1 << j) for p in patterns(k)]
                for i, (r, s) in enumerate(zip(*cols)):
                    a, b, c, f = factors(i & 7, fib[-4], fib[-3])
                    np.testing.assert_array_equal(r - r[0], a * x + c * y)
                    np.testing.assert_array_equal(s - s[0], b * x + f * y)

    def test_schedule(self):
        for d in (1, 3, 7, 15, 27, 28, 30, 35, 60, 100, 200, 1000):
            # Compute Z from the scalar recurrence rather than the PL1 matrices.
            z = [17, 34]
            w = [-4, 24]
            for k in range(d):
                z.append(2 * z[-1] + z[-2] + w[k])
                w.append(16 + 4 * k - w[-1] - 2 * w[-2])
            u = [1, 3]
            for _ in range(d):
                u.append(2 * u[-1] + u[-2])
            seq = fibonacci(d)
            j = d - 23
            for start, stop in schedule(d):
                self.assertEqual(start, j)
                self.assertLess(stop, j)
                scale = seq[d - j - 2]
                limit = 4 * (u[j + 2] + u[j + 1])
                for i in range(stop, j):
                    self.assertGreater(scale * (z[i - 5] if i >= 5 else 1), limit)
                j = stop
            self.assertLessEqual(j, 5)
        self.assertEqual([budget(d) for d in (60, 100, 1000)], [24, 26, 38])

    def test_decode(self):
        for d in [3, 28, 35, 40]:
            panel = MultiscalePanel(d)
            self.assertEqual(len(panel.queries), budget(d))
            w = ((1 << (d - 1)) - 1) * 7 // 23
            for candidate in [w, w ^ ((1 << (d - 1)) - 1)]:
                values = panel.readings(candidate)
                self.assertEqual(panel.decode(values), candidate)
                if d >= 28:
                    # Stress the two extreme possible errors at each circular cut.
                    for offset in (0, 2):
                        altered = values.copy()
                        for idx, (j, _) in enumerate(panel.pairs):
                            L = sum(panel.u[j + 1 : j + 3])
                            for pos in (13 + 2 * idx, 14 + 2 * idx):
                                g = panel.queries[pos]
                                altered[pos] = (
                                    panel.count(candidate, g, None) + offset * L
                                )
                        self.assertEqual(panel.decode(altered), candidate)


if __name__ == "__main__":
    unittest.main()

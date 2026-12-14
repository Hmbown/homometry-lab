"""PL1 checks against subset enumeration and independent ST2 block recursion."""

import unittest
from collections import Counter
from itertools import combinations

from src.pell_line import certificate, decode, patterns, readings
from src.pell_panels import PellPanels
from src.pell_shadows import support


class TestPellLine(unittest.TestCase):
    def test_certificate(self):
        self.assertEqual(
            certificate(),
            dict(
                states=136,
                dimension=142,
                gap_checks=142,
                gaps=[17, 34, 81, 220, 521, 1234],
            ),
        )

    def test_subsets(self):
        for d in range(1, 6):
            for word in range(1 << (d - 1)):
                table = Counter(
                    tuple(sorted((y - x, z - y)))
                    for x, y, z in combinations(support(d, word), 3)
                )
                observed = tuple(table[pat] for pat in patterns(d))
                self.assertEqual(observed, readings(d, word))
                self.assertEqual(decode(d, observed), word)

    def test_panels(self):
        for d in range(6, 11):
            panel = PellPanels(d)
            first, second = [panel.column(*pat) for pat in patterns(d)]
            for word, (a, b) in enumerate(zip(first, second, strict=True)):
                observed = int(a), int(b)
                self.assertEqual(observed, readings(d, word))
                self.assertEqual(decode(d, observed), word)

    def test_circle_extension(self):
        for d in range(2, 10):
            panel = PellPanels(d)
            n = panel.span + max(max(gaps) for gaps in patterns(d)) + 1
            if n % 3 == 0:  # PellPanels assumes 3 does not divide the order.
                n += 1
            for a, b in patterns(d):
                self.assertTrue((panel.column(a, b, n) == panel.column(a, b)).all())

    def test_long_words(self):
        for d in (20, 60, 100):
            full = (1 << (d - 1)) - 1
            for word in (0, 1, full, full // 3, full // 7):
                self.assertEqual(decode(d, readings(d, word)), word)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            patterns(0)
        with self.assertRaises(ValueError):
            readings(6, 32)
        for d in [2, 5, 6, 10]:
            with self.assertRaises(ValueError):
                decode(d, ())
            with self.assertRaises(ValueError):
                decode(d, (-1,) * len(patterns(d)))


if __name__ == "__main__":
    unittest.main()

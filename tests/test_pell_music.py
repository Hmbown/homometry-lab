"""Check the chord lesson separately from the large-circle verifier."""

from collections import Counter
from importlib.util import find_spec
from itertools import combinations
from pathlib import Path
import unittest

import numpy as np

from src.homometry import dihedral_canon


@unittest.skipUnless(find_spec("PIL"), "Pillow is needed for the film")
class Music(unittest.TestCase):
    def test_chord_lesson(self):
        from src.pell_music import CHORDS, MINOR, pairs, events

        self.assertEqual(CHORDS, ((0, 1, 4, 6), (0, 1, 3, 7)))
        self.assertEqual(MINOR, (0, 3, 7))
        self.assertEqual(len({dihedral_canon(c, 12) for c in CHORDS}), 2)
        for i, c in enumerate(CHORDS):
            counts = Counter(
                min((a - b) % 12, (b - a) % 12) for a, b in combinations(c, 2)
            )
            self.assertEqual(counts, Counter(range(1, 7)))
            self.assertEqual(set(pairs(c)), set(counts))
            triples = Counter(dihedral_canon(t, 12) for t in combinations(c, 3))
            self.assertEqual(triples[dihedral_canon(MINOR, 12)], i)
            self.assertEqual(set(MINOR) <= set(c), bool(i))
            strikes = [n - 60 for t, n, *_ in events() if t == 1.45 + 3 * i]
            self.assertEqual(tuple(strikes), c)
            for k in range(1, 7):
                a, b = [n for t, n, *_ in events() if t == 5 + k + 0.5 * i]
                self.assertEqual(b - a, k)
                self.assertEqual({a % 12, b % 12}, set(pairs(c)[k]))
        self.assertEqual([n for t, n, *_ in events() if t == 20], [60, 63, 67])

    def test_rhythm(self):
        from src.pell_music import SETS, drums, events, CUTS, matches

        for w in range(2):
            start = 24 + 4 * w
            slots = [
                round((t - start) * 47 / 4) for t in drums() if start <= t < start + 4
            ]
            self.assertEqual(tuple(slots), SETS[w])
        self.assertFalse(any(24 <= t < 32 for t, *_ in events()))
        self.assertEqual(
            [tuple(len(matches(x, g)) for g in (2, 7)) for x in SETS],
            [(0, 2), (1, 2), (1, 3), (0, 3)],
        )
        self.assertEqual(CUTS[-1], 60)
        self.assertTrue(all(t + gate <= 60 for t, _, gate, _ in events()))

    def test_audio(self):
        from src.pell_music import RATE, score

        pcm = score()
        self.assertEqual(pcm.shape, (60 * RATE, 2))
        self.assertLess(np.max(np.abs(pcm.astype(float))), 32767)
        # Check frequencies at the isolated C minor strike and the two chords.
        for start, notes in [
            (1.45, [60, 61, 64, 66]),
            (4.45, [60, 61, 63, 67]),
            (20, [60, 63, 67]),
        ]:
            lo = round((start + 0.08) * RATE)
            a = pcm[lo : lo + RATE, 0]
            fft = np.abs(np.fft.rfft(a * np.hanning(RATE)))
            found = [
                n
                for n in range(60, 72)
                if fft[round(440 * 2 ** ((n - 69) / 12))] > fft.max() * 0.18
            ]
            self.assertEqual(found, notes)

    @unittest.skipUnless(
        Path("/System/Library/Fonts/Apple Symbols.ttf").exists(), "macOS render"
    )
    def test_layout(self):
        from src.pell_music import CUTS, draw

        for i in range(len(CUTS) - 1):
            self.assertEqual(draw(i, 2.88, side=1080).size, (1080, 1080))

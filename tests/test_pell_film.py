"""Check the on-screen clues against canonical triple subsets."""

from collections import Counter
from importlib.util import find_spec
from itertools import combinations
from pathlib import Path
import unittest

from src.homometry import dihedral_canon
from src.pell_join import PAIRS
from src.pell_line import patterns
from src.pell_shadows import support


class Film(unittest.TestCase):
    def test_story(self):
        rows = []
        for w in range(4):
            s = support(3, w)
            histogram = Counter(dihedral_canon(t, 47) for t in combinations(s, 3))
            self.assertNotIn(41, {y - x for x, y in combinations(s, 2)})

            def counts(probes):
                return tuple(
                    histogram[dihedral_canon((0, a, a + b), 47)] for a, b in probes
                )

            rows.append((counts(((2, 2), (7, 7))), counts(PAIRS[3])))
            if w >= 2:
                self.assertEqual(counts(patterns(3)), (1, 5))
                line = Counter(
                    tuple(sorted((y - x, z - y))) for x, y, z in combinations(s, 3)
                )
                self.assertEqual(
                    tuple(line[g] for g in patterns(3)), ((0, 2), (1, 3))[w - 2]
                )
        self.assertEqual(
            rows,
            [((0, 2), (5, 1)), ((1, 2), (6, 1)), ((1, 3), (6, 3)), ((0, 3), (5, 2))],
        )
        self.assertTrue({42, 3, 5} <= set(support(3, 2)))
        self.assertEqual(dihedral_canon((42, 3, 5), 47), dihedral_canon((0, 2, 10), 47))

    @unittest.skipUnless(
        find_spec("PIL") and Path("/System/Library/Fonts/Avenir Next.ttc").exists(),
        "Mac render dependencies",
    )
    def test_scenes(self):
        from src import pell_film as film

        self.assertEqual(film.CUTS[-1], 66)
        self.assertEqual([len(film.matches(s, 7)) for s in film.SETS], [2, 2, 3, 3])
        self.assertEqual(
            len({tuple(sorted(film.histogram(s).items())) for s in film.SETS}), 1
        )
        self.assertEqual(film.cloud().shape, (8192, 2))
        for i in range(len(film.CUTS) - 1):
            self.assertEqual(film.draw(i, 3.8, side=1080).size, (1080, 1080))

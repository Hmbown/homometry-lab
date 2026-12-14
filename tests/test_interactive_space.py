"""Cross-check every mathematical engine in the unified interactive index.html."""

from cmath import exp, pi
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
import shutil
import subprocess
import unittest

from src.homometry import dihedral_canon, icv
from src.pell_diffraction import ROWS as DIFF_ROWS, amplitudes, intensities, triples
from src import triangle_tie as tt


ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "index.html"


def math_script() -> str:
    return INDEX.read_text(encoding="utf-8").split('<script id="math">')[1].split("</script>")[0]


class InteractiveSpace(unittest.TestCase):
    @unittest.skipUnless(shutil.which("node"), "Needs Node to check JavaScript")
    def test_diffraction_and_triads(self):
        script = math_script() + """
        const rows = JSON.parse(require('fs').readFileSync(0, 'utf8'));
        const out = rows.map(s => [
          diffractionPeaks(s),
          complexAmplitude(s, 6),
          minorTriads(s),
          dihedralOrbit(s, 12)
        ]);
        console.log(JSON.stringify(out));
        """
        rows = list(combinations(range(12), 4))
        observed = json.loads(
            subprocess.check_output(
                ["node", "-e", script], input=json.dumps(rows), text=True
            )
        )
        self.assertEqual(len(observed), 495)
        for row, (peaks, amp6, tris, orbit) in zip(rows, observed, strict=True):
            py_int = intensities(row)
            for h, (a, b) in enumerate(peaks, start=1):
                self.assertEqual((a, b), py_int[h])
                wave = sum(exp(2j * pi * h * x / 12) for x in row)
                self.assertAlmostEqual(a + b * 3**0.5, abs(wave) ** 2, places=10)
            py_amp6 = amplitudes(row)[6]
            self.assertAlmostEqual(amp6[0], py_amp6.real, places=10)
            self.assertAlmostEqual(amp6[1], py_amp6.imag, places=10)
            self.assertEqual([tuple(t) for t in tris], triples(row))
            self.assertEqual(tuple(int(x) for x in orbit.split(",")), dihedral_canon(row, 12))

    @unittest.skipUnless(shutil.which("node"), "Needs Node to check JavaScript")
    def test_four_circles_and_triangle_tie(self):
        script = math_script() + """
        const c4 = CIRCLES_47.map(s => [triples47(s, 2).length, triples47(s, 7).length]);
        const da = triangles18ByShape(TIE_A);
        const db = triangles18ByShape(TIE_B);
        const deckA = Object.fromEntries([...da].map(([k, v]) => [k, v.length]));
        const deckB = Object.fromEntries([...db].map(([k, v]) => [k, v.length]));
        console.log(JSON.stringify({
          c4,
          deckA,
          deckB,
          runsA: runs4In18(TIE_A),
          runsB: runs4In18(TIE_B)
        }));
        """
        data = json.loads(subprocess.check_output(["node", "-e", script], text=True))
        # Four circles distinct (count2, count7) pairs
        self.assertEqual(data["c4"], [[0, 2], [1, 2], [1, 3], [0, 3]])
        self.assertEqual(len({tuple(p) for p in data["c4"]}), 4)

        # 18-step 9-dot tie: exact match on all 27 shapes and 84 total triangles
        self.assertEqual(data["deckA"], data["deckB"])
        self.assertEqual(len(data["deckA"]), 27)
        self.assertEqual(sum(data["deckA"].values()), 84)
        self.assertEqual(data["deckA"]["6-6-6"], 1)

        # Compare shape counts with independent Python implementation
        py_a = Counter(tt.shape(t) for t in combinations(tt.ROWS[0], 3))
        py_b = Counter(tt.shape(t) for t in combinations(tt.ROWS[1], 3))
        self.assertEqual(py_a, py_b)
        self.assertEqual(
            { "-".join(map(str, k)): v for k, v in py_a.items() },
            data["deckA"],
        )

        # Four-in-a-row runs separate A (2) from B (1)
        self.assertEqual(data["runsA"], [[0, 1, 2, 3], [1, 2, 3, 4]])
        self.assertEqual(data["runsB"], [[0, 1, 2, 3]])

    def test_copy_hygiene(self):
        # Ensure clean prose without em-dashes or spaced en-dashes in interactive UI files.
        for path in [INDEX, ROOT / "lab/app.js"]:
            text = path.read_text(encoding="utf-8")
            self.assertNotIn("\u2014", text, f"Unexpected em-dash in {path.name}")
            self.assertNotIn(" \u2013 ", text, f"Unexpected spaced en-dash in {path.name}")
        # Confirm SHAPE_A and SHAPE_B share identical ICV on Z_12
        self.assertEqual(icv(DIFF_ROWS[0], 12), (1,) * 6)
        self.assertEqual(icv(DIFF_ROWS[1], 12), (1,) * 6)

"""Compare the offline lab's exact peak arithmetic with a direct complex wave sum."""

from cmath import exp, pi
from itertools import combinations
import json
from pathlib import Path
import shutil
import subprocess
import unittest

from src.homometry import dihedral_canon

DEMO = (
    Path(__file__).resolve().parents[1] / "results/2026-12-13-pell-crystal/index.html"
)


@unittest.skipUnless(shutil.which("node"), "Optional JavaScript check requires Node")
class DiffractionLab(unittest.TestCase):
    def test_all_four_site_rows(self):
        script = DEMO.read_text().split('<script id="math">')[1].split("</script>")[0]
        rows = list(combinations(range(12), 4))
        script += """
        const rows = JSON.parse(require('fs').readFileSync(0,'utf8'));
        console.log(JSON.stringify([census(),rows.map(s=>[peaks(s),triangles(s)])]));
        """
        count, observed = json.loads(
            subprocess.check_output(
                ["node", "-e", script], input=json.dumps(rows), text=True
            )
        )
        self.assertEqual(count, [495, 48, 2])
        minor = dihedral_canon((0, 3, 7), 12)
        for row, (peaks, tris) in zip(rows, observed, strict=True):
            for h, (a, b) in enumerate(peaks, start=1):
                amplitude = sum(exp(2j * pi * h * x / 12) for x in row)
                self.assertAlmostEqual(a + b * 3**0.5, abs(amplitude) ** 2, places=10)
            expected = [
                list(t) for t in combinations(row, 3) if dihedral_canon(t, 12) == minor
            ]
            self.assertEqual(sorted(tris), expected)

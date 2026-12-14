"""Cross-check every setting exposed by the offline switch experiment."""

from collections import Counter
import json
from pathlib import Path
import re
import shutil
import subprocess
import unittest

from src.homometry import icv
from src.pell_shadows import support


ROOT = Path(__file__).resolve().parents[1]


class Lab(unittest.TestCase):
    @unittest.skipUnless(shutil.which("node"), "Needs Node to check JavaScript")
    def test_all_settings(self):
        source = (
            (ROOT / "index.html")
            .read_text()
            .split('<script id="math">')[1]
            .split("</script>")[0]
        )
        source += """
        for(let bits=1;bits<=4;bits++)for(let word=0;word<(1<<bits);word++){
          const s=support(bits,word);
          console.log(JSON.stringify([bits,word,s,[...pairs(s)]]));
        }
        """
        lines = subprocess.check_output(["node", "-e", source], text=True).splitlines()
        self.assertEqual(len(lines), 30)
        for entry in lines:
            bits, word, row, table = json.loads(entry)
            self.assertEqual(tuple(row), support(bits + 1, word))
            # Choose a large enough circumference to prevent any shorter wrap.
            ref = icv(support(bits + 1, 0), 2 * row[-1] + 1)
            self.assertEqual(
                dict((d, len(v)) for d, v in table),
                {d: n for d, n in enumerate(ref, 1) if n},
            )
            self.assertEqual(
                Counter((i, j) for d, v in table for i, j in v if j - i == d),
                Counter((i, j) for i in row for j in row if j > i),
            )

    def test_local_links(self):
        for page in ROOT.rglob("*.md"):
            if any(p.startswith(".") for p in page.relative_to(ROOT).parts):
                continue
            for ref in re.findall(r"\]\(([^)]+)\)", page.read_text()):
                if not ref.startswith(("https://", "http://", "#")):
                    target = (page.parent / ref.split("#")[0]).resolve()
                    self.assertTrue(
                        target.is_relative_to(ROOT) and target.exists(),
                        (page.name, ref),
                    )

"""Cross-check the circle example and the streamed S23 search counter."""

from collections import Counter
from itertools import combinations
import json
from pathlib import Path
import subprocess
import tempfile
import unittest

import numpy as np
from src.homometry import dihedral_canon
from src.pell_panels import PellPanels
from src.pell_local import LocalPanel
from src.pell_shadows import support

root = Path(__file__).resolve().parents[1]
example = root / "results/2026-12-13-pell-match/circles.html"


class Match(unittest.TestCase):
    def test_puzzle(self):
        s = example.read_text().split("const sets=", 1)[1]
        displayed, _ = json.JSONDecoder().raw_decode(s)
        self.assertEqual(displayed, [list(support(3, w)) for w in range(4)])
        self.assertEqual(len({dihedral_canon(x, 47) for x in displayed}), 4)
        answers = []
        for x in displayed:
            pairs = Counter(min(b - a, 47 + a - b) for a, b in combinations(x, 2))
            if not answers:
                common = pairs
            self.assertEqual(pairs, common)
            self.assertEqual(sum(pairs.values()), 136)
            hist = Counter(dihedral_canon(t, 47) for t in combinations(x, 3))
            row = []
            for step in [2, 7]:
                count = sum(
                    (t + step) % 47 in x and (t + 2 * step) % 47 in x for t in x
                )
                self.assertEqual(count, hist[dihedral_canon((0, step, 2 * step), 47)])
                row.append(count)
            answers.append(row)
        self.assertEqual(answers, [[0, 2], [1, 2], [1, 3], [0, 3]])

    def test_s23(self):
        data = json.loads((root / "results/2026-12-12-scaling/panels.json").read_text())
        row = data["S23"]
        self.assertEqual(row["classes"], 1 << 22)
        self.assertEqual(row["answer_pairs"], row["classes"])
        self.assertEqual(row["ties"], 0)
        self.assertTrue(all(k < row["classes"] for k in row["distinct_counts"]))
        m = LocalPanel(23)
        for name in ("S23-a", "S23-b"):
            lhs, rhs = data[name]["exceptions"][0]["words"]
            pair = []
            for w in (lhs, rhs):
                got = [m.count(w, (a, end - a), m.n) for _, a, end in row["offsets"]]
                self.assertEqual(got, row["former_ties"][str(w)])
                pair.append(got)
            self.assertNotEqual(*pair)

    def test_streaming(self):
        # Force both cached and direct paths, reusing buffers across shapes.
        with tempfile.TemporaryDirectory() as tmp:
            exe = Path(tmp) / "counts"
            subprocess.run(
                ["c++", "-std=c++17", "-O2", "-Isrc", "-x", "c++", "-", "-o", exe],
                input=b"""
#include "pell_counts.hpp"
#include <iostream>
int main(){
  int d, n, top, cap, a, b;
  while(std::cin >> d >> n >> top >> cap){
    pell::Counts m(d,n,top);
    m.cache_limit=cap;
    while(std::cin >> a >> b && a){
      auto x=m.column(a,b);
      std::cout.write(reinterpret_cast<const char *>(x.data()), x.size()*sizeof(int));
    }
  }
}
""",
                check=True,
                cwd=root,
            )
            cases = []
            expected = []
            for d in (2, 3, 5, 10, 12):
                for top in (0, 1):
                    m = PellPanels(d, top)
                    for n in (None, m.span + 1 + (m.span % 3 == 2)):
                        if n and d <= 3:
                            points = [
                                support(d, w, m.u[-1] + top * m.u[-2])
                                for w in range(1 << (d - 1))
                            ]
                            reference = [
                                Counter(
                                    dihedral_canon(t, n) for t in combinations(s, 3)
                                )
                                for s in points
                            ]
                        for cap in [max(0, d - 3), 23]:
                            cases.append((d, n or 0, top, cap))
                            gaps = [(1, 1), (1, 2), (m.span // 6, m.span // 3), (2, 3)]
                            if d <= 3:
                                gaps.extend(
                                    (a, b)
                                    for a in range(1, m.span // 3 + 1)
                                    for b in range(a, (m.span + 1 - a) // 2 + 1)
                                )
                            for a, b in gaps:
                                cases.append((a, b))
                                x = m.column(a, b, n)
                                if n and d <= 3:
                                    key = dihedral_canon((0, a, a + b), n)
                                    self.assertEqual(
                                        x.tolist(), [table[key] for table in reference]
                                    )
                                expected.append(x)
                            cases.append((0, 0))
            raw = subprocess.check_output(
                [exe],
                input="".join(" ".join(map(str, c)) + "\n" for c in cases).encode(),
            )
            np.testing.assert_array_equal(
                np.frombuffer(raw, np.int32), np.concatenate(expected)
            )


if __name__ == "__main__":
    unittest.main()

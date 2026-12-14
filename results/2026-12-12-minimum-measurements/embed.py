"""Refresh the offline decoder's data section after regenerating the CSVs."""

import csv
import json
from pathlib import Path

here = Path(__file__).resolve().parent


def records(name):
    with (here / name).open() as f:
        return list(csv.DictReader(f))


rows = []
for r, v in zip(records("circle-codes.csv"), records("spectrum.csv"), strict=True):
    assert r["word"] == v["word"]
    rows.append(
        dict(
            word=int(r["word"]),
            first=int(r["first"]),
            second=int(r["second"]),
            bits=r["bits"],
            s=(int(v["lower_milli"]) + int(v["upper_milli"])) / 2000,
        )
    )
tree = json.loads((here / "panels.json").read_text())["circle"]["tree"]
page = here / "explore.html"
lines = page.read_text().splitlines()
idx = next(i for i, line in enumerate(lines) if line.startswith("const rows="))
lines[idx] = "const rows=" + json.dumps(rows) + ", tree=" + json.dumps(tree) + ";"
page.write_text("\n".join(lines) + "\n")

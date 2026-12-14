"""Look up exact pattern counts within a named panel."""

from pathlib import Path
import argparse
import json
import numpy as np
from src.pell_panels import PellPanels

data = json.loads(Path(__file__).with_name("panels.json").read_text())


def lookup(name, first, second, extra=None, even=False):
    p = data[name]
    if even and name not in ("S22", "S22-old"):
        raise ValueError("the even-word control is defined for S22")
    m = PellPanels(int(name.split("-")[0][1:]), int(name.startswith("T")))
    match = np.ones(p["classes"], dtype=bool)
    if even:
        match[1::2] = False
    for (_, a, b), target in zip(p["offsets"], (first, second)):
        match &= m.column(a, b - a, p["n"]) == target
    words = np.flatnonzero(match).tolist()
    if len(words) < 2:
        return dict(words=words)
    record = next(x for x in p["exceptions"] if x["words"] == words)
    if extra is None:
        return dict(
            words=words, ask_at_least=record["threshold"], pattern=p["extra_offsets"]
        )
    return dict(
        words=[
            w
            for w, x in zip(words, record["third"])
            if (x >= record["threshold"]) == extra
        ]
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", choices=data)
    parser.add_argument("first", type=int)
    parser.add_argument("second", type=int)
    parser.add_argument("--extra", type=int, choices=(0, 1))
    parser.add_argument("--even", action="store_true")
    args = parser.parse_args()
    print(json.dumps(lookup(**vars(args))))

"""Reproduce example counts and the scale comparison, optionally caching readings."""

import argparse
import json
from pathlib import Path

from src import pell_line as line
from src import pell_multiscale as circle


def replay(d, cache):
    print(line.certificate())
    print(circle.certificate())
    small = circle.MultiscalePanel(3)
    for word in (2, 3):
        values = [small.count(word, g, small.n) for g in line.patterns(3)]
        print("word", word, "line", line.readings(3, word), "circle", small.n, values)

    for depth in (60, 100, 200, 500, 1000):
        previous = depth - 1 - 2 * ((depth - 12) // 3)
        print(depth, "PA3", previous, "PL2", circle.budget(depth))
    word = ((1 << (d - 1)) - 1) * 57 // 97
    readings = line.readings(d, word)
    if line.decode(d, readings) != word:
        raise ArithmeticError("line round trip")
    print("line recovered at depth", d)
    panel = circle.MultiscalePanel(d)
    print("circle order", panel.n)
    values = []
    if cache:
        cache.mkdir(parents=True, exist_ok=True)
    for i, gaps in enumerate(panel.queries):
        path = cache / f"d{d}-q{i}.json" if cache else None
        key = [word, panel.n, *gaps]
        if path and path.exists():
            record = json.loads(path.read_text())
            if record[:-1] != key:
                raise ValueError("cache mismatch")
            value = record[-1]
        else:
            value = panel.count(word, gaps, panel.n)
            if path:
                path.write_text(json.dumps([*key, value]))
        values.append(value)
        print("count", i + 1, "of", len(panel.queries), flush=True)
    if panel.decode(values) != word:
        raise ArithmeticError("circle round trip")
    print("circle recovered at depth", d)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("depth", type=int, nargs="?", default=60)
    parser.add_argument("--cache", type=Path)
    args = parser.parse_args()
    replay(args.depth, args.cache)

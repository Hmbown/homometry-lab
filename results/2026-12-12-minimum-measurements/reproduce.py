"""Regenerate the finite panels and check each word by independent routes."""

import csv
import json
from itertools import combinations
from pathlib import Path

import numpy as np
from src.minimum_measurements import (
    candidates,
    masks,
    counts,
    direct_count,
    collisions,
    threshold_edges,
    decode,
    spectral_interval,
)
from src.pell_shadows import lengths
from recheck import at_two

here = Path(__file__).resolve().parent
points = candidates()
for w, s in enumerate(points):
    assert masks(s, None)[0] == at_two(w)
vals = set(range(1, 7))
for u, v in combinations((0,) + lengths(8), 2):
    vals.update([u + v, v - u])
menu = [(a, b) for a, b in combinations(sorted(vals), 2) if a + b <= 3768]


def panel(n, patterns):
    rows = [masks(s, n) for s in points]

    def checked(ab):
        col = counts(rows, ab, n)
        assert col == tuple(direct_count(s, ab, n) for s in points)
        return col

    pair = [checked(ab) for ab in patterns]
    assert collisions(pair) == 0 and len(set(zip(*pair))) == 128
    tree = threshold_edges(rows, menu, n)
    threshold_cols = [checked((e["a"], e["b"])) for e in tree]
    answers = []
    for e, col in zip(tree, threshold_cols):
        t = e["threshold"]
        assert max(x for x in col if x < t) == e["low_max"]
        assert min(x for x in col if x >= t) == e["high_min"]
        for w, x in enumerate(col):
            assert ((x >= t) ^ e["invert"]) == (((w >> e["i"]) ^ (w >> e["j"])) & 1)
    radius = min(
        min(e["threshold"] - e["low_max"] - 1, e["high_min"] - e["threshold"])
        for e in tree
    )
    for w, values in enumerate(zip(*threshold_cols)):
        for delta in (0, -radius, radius):
            bits = [int(x + delta >= e["threshold"]) for x, e in zip(values, tree)]
            assert decode(tree, bits) == w
            if delta == 0:
                answers.append("".join(map(str, bits)))
    assert len(set(answers)) == 128
    name = "circle" if n else "line"
    with (here / (name + "-codes.csv")).open("w", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(
            ["word", "first", "second", "bits"]
            + ["test" + str(i + 1) for i in range(7)]
        )
        writer.writerows(zip(range(128), *pair, answers, *threshold_cols))
    return dict(
        offsets=[[0, a, a + b] for a, b in patterns],
        distinct=[len(set(col)) for col in pair],
        ties=[collisions([col]) for col in pair],
        joint_ties=0,
        menu_size=len(menu),
        integer_error=radius,
        tree=tree,
    )


def spectral():
    data = []
    fft = []
    for w, s in enumerate(points):
        lo, hi = spectral_interval(w)
        data.append((w, lo, hi))
        v = np.zeros(3769)
        v[list(s)] = 1
        f = np.fft.fft(v)
        r = (f[98] ** 2 * f[196].conjugate()).real
        assert lo < 1000 * r < hi
        fft.append(r)
    with (here / "spectrum.csv").open("w", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(["word", "lower_milli", "upper_milli"])
        writer.writerows(data)
    order = sorted(data, key=lambda row: row[1])
    gap, u, v = min((b[1] - a[2], a[0], b[0]) for a, b in zip(order, order[1:]))
    assert gap > 44500 and min(np.diff(sorted(fft))) > 44.5
    return dict(
        j=98,
        min_gap_lower_milli=gap,
        closest_words=[u, v],
        min_lo_milli=order[0][1],
        max_hi_milli=order[-1][2],
    )


def four_control():
    columns = []
    for abc in [(682, 1590, 2673), (51, 2119, 2660)]:
        orbit = {
            tuple(sorted((sign * (i - x)) % 3769 for i in (0, *abc)))
            for x in range(3769)
            for sign in (-1, 1)
        }
        assert len(orbit) == 7538
        col = []
        a, b, c = abc
        for s in points:
            x, y = masks(s, 3769)
            ends = x & (y >> c)
            value = (ends & (y >> a) & (y >> b)).bit_count() + (
                ends & (y >> (c - a)) & (y >> (c - b))
            ).bit_count()
            support = set(s)
            assert value == sum(support.issuperset(pat) for pat in orbit)
            col.append(value)
        columns.append(col)
    assert not collisions(columns)
    return dict(offsets=[[0, 682, 1590, 2673], [0, 51, 2119, 2660]], joint_ties=0)


if __name__ == "__main__":
    info = dict(
        circle=panel(3769, [(903, 937), (109, 2190)]),
        line=panel(None, [(394, 1835), (764, 814)]),
        spectral=spectral(),
        circle_four=four_control(),
    )
    (here / "panels.json").write_text(json.dumps(info, indent=2) + "\n")
    for k, val in info.items():
        print(k, {f: v for f, v in val.items() if f != "tree"})

"""Exact verification, independent edge checks, and pair diagnostics."""

from pathlib import Path
import json
import runpy
import subprocess
import tempfile
from itertools import combinations
import numpy as np
from src.pell_transfer import certificate
from src.pell_local import LocalPanel
from src.pell_shadows import bounds
from src.pell_panels import PellPanels
from src.pell_shadows import support
from src.minimum_measurements import counts, masks

here = Path(__file__).resolve().parent
scaling = here.parent / "2026-12-12-scaling"
old = json.loads((scaling / "panels.json").read_text())
spec = runpy.run_path(str(scaling / "reproduce.py"))


def check_small():
    result = {}
    for d in range(2, 11):
        for circle in (False, True):
            panel = LocalPanel(d, circle)
            m = PellPanels(d)
            rows = [masks(support(d, w), panel.n) for w in range(1 << (d - 1))]
            values = []
            for j, g in enumerate(panel.queries):
                x = counts(rows, g, panel.n)
                assert np.array_equal(x, m.column(*g, panel.n))
                if j < d - 2:
                    groups = [set(), set()]
                    for w, v in enumerate(x):
                        groups[((w ^ (w >> 1)) >> j) & 1].add(v)
                    assert groups[0].isdisjoint(groups[1])
                values.append(x)
            assert all(values[-1][i] != values[-1][-1 - i] for i in range(len(rows)))
            assert len(set(zip(*values))) == len(rows)
            result[("S" if circle else "L") + str(d)] = dict(
                n=panel.n, queries=panel.queries, classes=len(rows)
            )
    return result


def distribution(x):
    """Count every tied unordered pair by its highest differing bit."""
    order = np.argsort(x, kind="stable")
    y = x[order]
    size = len(x).bit_length() - 1
    hist = np.zeros(size, dtype=np.int64)
    for step in range(1, len(x)):
        k = np.flatnonzero(y[:-step] == y[step:])
        if not len(k):
            break
        diff = order[k] ^ order[k + step]
        h = np.searchsorted(1 << np.arange(1, size + 1), diff, side="right")
        hist += np.bincount(h, minlength=size)
    _, freq = np.unique(x, return_counts=True)
    assert hist.sum() == freq.dot(freq - 1) // 2
    return hist.tolist()


def analyze(d, exe):
    # Preserve the December 12 swap experiment after adding the new S23 pair.
    names = [
        name
        for name in spec["panels"]
        if name.split("-")[0] == "S" + str(d) and name != "S23"
    ]
    columns = {}
    local = LocalPanel(d)
    report = {}
    for name in names:
        row = spec["check"](name, exe)
        if name in old:
            assert row == old[name]
        x, y = [
            np.frombuffer(
                subprocess.check_output(
                    [exe, str(d), str(row["n"]), "column", str(a), str(b - a)]
                ),
                np.int32,
            )
            for _, a, b in row["offsets"]
        ]
        columns[name + ".1"] = x
        columns[name + ".2"] = y
        hx, hy = distribution(x), distribution(y)
        joint = distribution((x.astype(np.int64) << 32) | y)
        assert sum(joint) == row["ties"]
        # At each height there are N * 2^h / 2 unordered pairs.
        expected = [2 * a * b / (len(x) << h) for h, (a, b) in enumerate(zip(hx, hy))]
        overlap = []
        for h in range(d - 1):
            ok = True
            for t in [x, y]:
                z = t.reshape(-1, 2, 1 << h)
                hit = z.min(2).max(1) <= z.max(2).min(1)
                ok = ok & hit
            overlap.append(int(ok.sum()))
        report[name] = dict(
            ties_by_height=[hx, hy],
            joint=joint,
            mean_if_uniform=expected,
            overlapping_boxes=overlap,
        )
        if d == 23:
            report[name]["verified"] = row
            assert row["span"] == bounds(d)["span"]
            for tie in row.get("exceptions", []):
                words = tie["words"]
                readings = [local.count(w, (3, 27), local.n) for w in words]
                idx = [((w >> 1) & 7) ^ (7 if w & 16 else 0) for w in words]
                edges = [local.local[1][1](v) for v in readings]
                assert edges == [i ^ (i >> 1) for i in idx]
                assert idx[0] != idx[1]
                report[name]["group"] = dict(indices=idx, readings=readings)
        print(
            name, sum(hx), sum(hy), sum(joint), sum(expected), overlap[-1], flush=True
        )
    swaps = {}
    tie_cache = {}
    for a, b in combinations(columns, 2):
        codes = (columns[a].astype(np.int64) << 32) | columns[b]
        _, count = np.unique(codes, return_counts=True)
        key = a + " / " + b
        swaps[key] = int(count.dot(count - 1) // 2)
        # Verify by direct comparisons on all ties of just the first reading.
        if a not in tie_cache:
            order = np.argsort(columns[a], kind="stable")
            y = columns[a][order]
            pairs = []
            for step in range(1, len(y)):
                k = np.flatnonzero(y[:-step] == y[step:])
                if not len(k):
                    break
                pairs.append((order[k], order[k + step]))
            tie_cache.clear()
            tie_cache[a] = pairs
        assert swaps[key] == sum(
            int(np.count_nonzero(columns[b][i] == columns[b][j]))
            for i, j in tie_cache[a]
        )
    return dict(panels=report, combinations=swaps)


if __name__ == "__main__":
    result = dict(line=certificate(), base=check_small())
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / "counts"
        subprocess.run(
            [
                "c++",
                "-std=c++17",
                "-O3",
                "-Wall",
                "-Wextra",
                "src/pell_panel_search.cpp",
                "-o",
                exe,
            ],
            check=True,
        )
        for d in range(20, 24):
            result[str(d)] = analyze(d, exe)
            (here / "checks.json").write_text(json.dumps(result, indent=2) + "\n")

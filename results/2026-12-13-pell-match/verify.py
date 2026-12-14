"""Replay the S23 result without the discovery search. Run from repo root."""

import json
from pathlib import Path
import runpy
import subprocess
import tempfile

import numpy as np

from src.pell_local import LocalPanel

here = Path(__file__).resolve().parent
previous = here.parent / "2026-12-12-scaling"
data = json.loads((previous / "panels.json").read_text())


def verify(exe):
    # Compare the full columns in both implementations and both sorts.
    row = runpy.run_path(str(previous / "reproduce.py"))["check"]("S23", exe)
    assert row == data["S23"]
    n = row["n"]
    m = LocalPanel(23)
    assert n == m.n
    xs = []
    for _, a, end in row["offsets"]:
        raw = subprocess.check_output(
            [exe, "23", str(n), "column", str(a), str(end - a)]
        )
        xs.append(np.frombuffer(raw, dtype=np.int32))
    x, y = xs
    # Directly test every pair tied on just the first reading against the second.
    order = np.argsort(x, kind="stable")
    v = x[order]
    pairs = 0
    for stride in range(1, len(x)):
        tied = np.flatnonzero(v[stride:] == v[:-stride])
        if not len(tied):
            break
        assert np.all(y[order[tied]] != y[order[tied + stride]])
        pairs += len(tied)
    _, freq = np.unique(x, return_counts=True)
    assert pairs == freq.dot(freq - 1) // 2
    # Use the scalar implementation on the former exceptions as well.
    for old in ("S23-a", "S23-b"):
        (case,) = data[old]["exceptions"]
        for w in case["words"]:
            for item, expected in [
                (data[old], case["counts"]),
                (row, [int(x[w]), int(y[w])]),
            ]:
                assert [
                    m.count(w, (a, end - a), n) for _, a, end in item["offsets"]
                ] == expected
            assert row["former_ties"][str(w)] == [x[w], y[w]]
    print(
        f"{len(x):,} candidates. Second count splits all {pairs:,} pairs tied on the first."
    )
    print(f"Distinct answer pairs: {row['answer_pairs']:,}. Joint ties: {row['ties']}.")
    print(row["sha256_le_u64"])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions to run this verifier")
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / "counts"
        subprocess.run(
            [
                "c++",
                "-O3",
                "-std=c++17",
                "-Wall",
                "-Wextra",
                "src/pell_panel_search.cpp",
                "-o",
                exe,
            ],
            check=True,
        )
        verify(exe)

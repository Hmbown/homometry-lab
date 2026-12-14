"""Rebuild RP2 and check both failed extrapolation rules by exact counts."""

from pathlib import Path
import json
from math import isqrt
from tempfile import TemporaryDirectory
import subprocess
import numpy as np
from src.pell_panels import PellPanels
from src.pell_gap_obstruction import lookup

here = Path(__file__).resolve().parent
rows = json.loads((here.parent / "2026-12-12-scaling" / "panels.json").read_text())


def prime_above(d):
    n = d + 1
    while any(n % i == 0 for i in range(2, isqrt(n) + 1)):
        n += 1
    return n


def tied(x, y):
    _, k = np.unique((x << 32) | y, return_counts=True)
    return int(k.dot(k - 1) // 2)


def check(exe):
    result = {}
    for d in range(2, 23):
        m = PellPanels(d)
        n = prime_above(m.span)
        assert rows[f"S{d}"]["n"] == n
        p, q, r = m.u[-1], m.u[-2], m.u[-3]
        delta = min(3 * p - m.span, n - m.span)
        if d >= 4:
            assert delta <= 2 * m.u[-4] - sum(m.u[1:-3])

        def col(a, b, circle):
            x = m.column(a, b, circle)
            y = np.frombuffer(
                subprocess.check_output(
                    [exe, str(d), str(circle or 0), "column", str(a), str(b)]
                ),
                np.int32,
            )
            assert np.array_equal(x, y)
            return x

        item = dict(n=n, delta=delta, offsets=[0, q - r, q + delta])
        for circle, label, gap in [
            (n, "circle", delta),
            (None, "line", 3 * p - m.span),
        ]:
            x = col(q - r, gap + r, circle)
            diffs = (x - x[::-1])[: len(x) // 2]
            assert (
                np.all((diffs == 1) | (diffs == 2)) if circle else np.all(diffs == -1)
            )
            item[label] = {str(a): int((diffs == a).sum()) for a in np.unique(diffs)}
        if d >= 20:
            pairs = []
            for _, a, b in rows["S20"]["offsets"]:
                pairs.append(
                    [round(t * m.span / rows["S20"]["span"]) for t in (a, b - a)]
                )
            item["rescaled_S20_gaps"] = pairs
            item["rescaled_S20_ties"] = tied(*(col(a, b, n) for a, b in pairs))
        if d == 20:
            old = [t for _, a, b in rows["S20-old"]["offsets"] for t in (a, b - a)]
            basis = [col(*old[:2], n), col(*old[2:], n)]
            local = []
            for i in range(4):
                for step in range(-8, 9):
                    if step == 0:
                        continue
                    gaps = old.copy()
                    gaps[i] += step
                    pos = i // 2
                    changed = col(*gaps[pos * 2 : pos * 2 + 2], n)
                    local.append(
                        dict(
                            index=i,
                            step=step,
                            old_tie_split=bool(changed[319688] != changed[319698]),
                            ties=tied(changed, basis[1 - pos]),
                        )
                    )
            item["local"] = local
        result[d] = item
        print(d, item["circle"], item.get("rescaled_S20_ties"), flush=True)
    return result


if __name__ == "__main__":
    (here / "obstruction.json").write_text(json.dumps(lookup(), indent=2) + "\n")
    with TemporaryDirectory() as tmp:
        exe = Path(tmp) / "counts"
        subprocess.run(
            ["c++", "-std=c++17", "-O3", "src/pell_panel_search.cpp", "-o", exe],
            check=True,
        )
        (here / "checks.json").write_text(json.dumps(check(exe), indent=2) + "\n")

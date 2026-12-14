"""Exact certificates for TA1–TA4. Run with PYTHONPATH=. from the root."""

import json
from collections import Counter, defaultdict
from math import gcd
from pathlib import Path
from src.homometry import dihedral_canon, icv
from src.third_arrangement import (
    COLUMNS,
    anchored_fibre,
    correlation,
    lifted_fibres,
    orbit,
    strides,
    triple,
)


def require(ok, where):
    if not ok:
        raise ArithmeticError(where)


def strip_counts():
    found = []
    for columns in COLUMNS:
        points = [(x, y) for x, col in enumerate(columns) for y in col]
        found.append(
            Counter((x - u, (y - v) % 3) for x, y in points for u, v in points)
        )
    require(found[0] == found[1] == found[2], "strip")
    return [[found[0][d, j] for j in range(3)] for d in range(8)]


def check(m):
    n = 3 * m
    by_icv = defaultdict(list)
    for u in range(n):
        if gcd(u, m) != 1:
            continue
        family = triple(m, u)
        expected = icv(family[0], n)
        require(len({dihedral_canon(s, n) for s in family}) == 3, (m, u, "distinct"))
        for s in family:
            require(len(set(s)) == 9 and icv(s, n) == expected, (m, u, "intervals"))
            require(orbit(s, n) == dihedral_canon(s, n), (m, u, "orbit"))
            directed = correlation(s, n)
            require(
                directed
                == tuple(
                    9
                    if j == 0
                    else expected[min(j, n - j) - 1] * (2 if 2 * j == n else 1)
                    for j in range(n)
                ),
                (m, u, "directed"),
            )
        by_icv[expected].append(u)
    require(
        all(len(pair) == 2 and sum(pair) % n == m for pair in by_icv.values()),
        (m, "pairing"),
    )
    require(
        sorted(pair[0] for pair in by_icv.values()) == list(strides(m)), (m, "index")
    )
    require(
        2 * len(by_icv) == 3 * sum(gcd(i, m) == 1 for i in range(m)), (m, "totient")
    )
    lifted, tested = lifted_fibres(m)
    require(len(lifted) == 3, (m, "different reductions"))
    counts = []
    for u in (1, m + 1, 2 * m + 1):
        family = triple(m, u)
        expected = {dihedral_canon(s, n) for s in family}
        hits, nodes = anchored_fibre(icv(family[0], n), n)
        require(hits == expected == lifted[correlation(family[0], n)], (m, u, "fibre"))
        counts.append(dict(stride=u, anchor_nodes=nodes, classes=len(hits)))
    if m == 14:
        rows = []
        for t, pair in sorted(by_icv.items(), key=lambda item: item[1][0]):
            hits, _ = anchored_fibre(t, n)
            reps = {dihedral_canon(s, n) for s in triple(m, pair[0])}
            require(hits == reps, (m, pair, "42"))
            rows.append(dict(strides=pair, icv=t, classes=sorted(hits)))
        Path(__file__).with_name("mod42.json").write_text(
            json.dumps(rows, indent=2) + "\n"
        )
    return dict(
        m=m, n=n, distinct_fibres=len(by_icv), lifted_candidates=tested, checks=counts
    )


if __name__ == "__main__":
    report = dict(
        strip_lags_0_to_7=strip_counts(), cases=[check(m) for m in range(8, 23)]
    )
    Path(__file__).with_name("certificate.json").write_text(
        json.dumps(report, indent=2) + "\n"
    )
    for c in report["cases"]:
        print(
            c["n"],
            c["distinct_fibres"],
            c["lifted_candidates"],
            [s["classes"] for s in c["checks"]],
        )

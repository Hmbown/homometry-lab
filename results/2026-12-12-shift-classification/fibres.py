"""Independent inverse checks for SC5, using distances alone after seeding."""

import json
from collections import Counter
from itertools import combinations
from pathlib import Path

from src.homometry import dihedral_canon, icv
from src.pell_shadows import history_support, support


def distances(points):
    return Counter(abs(x - y) for x, y in combinations(points, 2))


def line_solutions(target):
    """Normalized turnpike reconstruction from positive distances."""
    span = max(target)
    found = set()
    visited = set()

    def visit(placed, remaining):
        key = tuple(sorted(placed))
        if key in visited:
            return
        visited.add(key)
        if not remaining:
            found.add(key)
            return
        d = max(remaining)
        for x in {d, span - d} - placed:
            need = Counter(abs(x - y) for y in placed)
            if need <= remaining:
                visit(placed | {x}, remaining - need)

    visit({0, span}, target - Counter([span]))
    return found, len(visited)


def circle_solutions(target, n, k):
    """Try every possible completion after placing one pair at a known lag."""
    anchor = max(d for d, c in enumerate(target, 1) if c)
    choices = [
        x
        for x in range(1, n)
        if x != anchor
        and all(target[min(abs(x - y), n - abs(x - y)) - 1] for y in (0, anchor))
    ]
    found = set()
    tested = 0
    for extra in combinations(choices, k - 2):
        tested += 1
        a = (0, anchor) + extra
        if icv(a, n) == target:
            found.add(dihedral_canon(a, n))
    return found, tested


def verify():
    report = {"integer": [], "cyclic": []}
    for r, k in [(2, 7), (3, 17), (4, 41), (4, 65)]:
        outputs = {support(r, w, k) for w in range(1 << r)}
        found, count = line_solutions(distances(support(r, 0, k)))
        if found != outputs or len(found) != 1 << r:
            raise ArithmeticError((r, k, "line"))
        report["integer"].append(
            dict(
                depth=r,
                k=k,
                placed_states=count,
                normalized_sets=len(found),
                classes=len(found) // 2,
            )
        )
    for n in (17, 21, 22, 47, 48, 49):
        outputs = {dihedral_canon(support(2, w), n) for w in range(4)}
        found, count = circle_solutions(icv(support(2, 0), n), n, 7)
        if found != outputs:
            raise ArithmeticError((n, "cyclic"))
        report["cyclic"].append(
            dict(
                n=n,
                k=7,
                completions=count,
                classes=len(found),
                representatives=sorted(found),
            )
        )
    history = ((1, 2), (4, 5))
    example = (0, 1, 3, 4, 6, 7, 20, 32, 35)
    for n in (42, 59):
        represented = {dihedral_canon(history_support(history, w), n) for w in range(4)}
        target = icv(history_support(history, 0), n)
        found, count = circle_solutions(target, n, 9)
        extra = {dihedral_canon(example, n)} if n == 42 else set()
        if found != represented | extra or len(found) != 2 + len(extra):
            raise ArithmeticError((n, "extra classes"))
        report["cyclic"].append(
            dict(
                n=n,
                k=9,
                completions=count,
                classes=len(found),
                representatives=sorted(found),
            )
        )
    return report


if __name__ == "__main__":
    result = verify()
    print(result)
    Path(__file__).with_name("fibres.json").write_text(
        json.dumps(result, indent=2) + "\n"
    )

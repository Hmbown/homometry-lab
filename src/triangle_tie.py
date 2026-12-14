"""Two circles agree on every unordered triangle, including reflections."""

from collections import Counter
from itertools import combinations
from math import comb

N = 18
ROWS = ((0, 1, 2, 3, 4, 6, 8, 14, 15), (0, 1, 2, 3, 5, 6, 7, 9, 13))


def shape(group):
    """Smallest cyclic gap sequence across all rotations and both directions."""
    gaps = tuple((y - x) % N for x, y in zip(group, group[1:] + group[:1]))
    return min(g[i:] + g[:i] for g in (gaps, gaps[::-1]) for i in range(len(g)))


def counts(row, size):
    return Counter(shape(p) for p in combinations(row, size))


def runs(row):
    return [i for i in row if all((i + j) % N in row for j in range(1, 4))]


def verify():
    for size in (2, 3):
        a, b = (counts(s, size) for s in ROWS)
        if a != b or a.total() != comb(9, size):
            raise ArithmeticError(size)
    if shape(ROWS[0]) == shape(ROWS[1]) or [runs(s) for s in ROWS] != [[0, 1], [0]]:
        raise ArithmeticError("Four-site windows must separate the rows")
    if any(counts(s, 3)[(6, 6, 6)] != 1 for s in ROWS):
        raise ArithmeticError("Expected one equilateral triangle per row")


if __name__ == "__main__":
    verify()
    print("Both circles match on all 36 pairs and 84 triples, grouped by shape.")
    for s in ROWS:
        print(s, "four consecutive occupied sites starting at", runs(s))

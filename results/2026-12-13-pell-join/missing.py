"""PM1 and PM2. Direct finite checks from signed-product supports."""

from collections import Counter
from itertools import accumulate, combinations
from math import isqrt

from src.homometry import dihedral_canon
from src.pell_shadows import lengths, support


def check_depth(d):
    u = lengths(d)
    q, p = u[-2:]
    h = list(accumulate(u[1:]))
    diameter = p + h[-1] - 1
    n = diameter + 1
    while any(n % k == 0 for k in range(2, isqrt(n) + 1)):
        n += 1
    absent = [diameter + 1 - i for i in h] + list(range(diameter + 1, n))
    vectors = []
    for word in range(1 << d):
        blocks = support(d, word), support(d, word, p + q)
        for a in blocks:
            expected = {len(a) + h[-1] - i for i in h}
            for b in blocks:
                missing = set(range(1, max(a) + 1)).difference(
                    x - y for x in a for y in b
                )
                if missing != expected:
                    raise ArithmeticError((d, word, len(a), len(b), missing))
        if d > 4 or word >= 1 << (d - 1):
            continue
        triples = list(combinations(blocks[0], 3))
        circle = Counter(dihedral_canon(t, n) for t in triples)
        line = Counter(tuple(sorted((y - x, z - y))) for x, y, z in triples)
        short = []
        for g in absent:
            for a in range(1, (n - g) // 2 + 1):
                b = n - g - a
                count = circle[dihedral_canon((0, a, a + b), n)]
                if count != line[a, b]:
                    raise ArithmeticError((d, word, g, a, b, count))
                if g not in (p, 2 * p):
                    short.append(count)
        vectors.append(short)
    if vectors != vectors[::-1]:
        raise ArithmeticError(("complement", d))
    print(f"S{d}: checked PM1 on {1 << d} words, PM2 on {len(vectors)} words")


if __name__ == "__main__":
    for depth in range(2, 7):
        check_depth(depth)

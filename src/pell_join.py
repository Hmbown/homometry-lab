"""PM1–PM2. Exact verification of fixed triple counts immune to the join."""

from itertools import accumulate
from sympy import nextprime
from src.pell_panels import PellPanels
from src.pell_shadows import lengths

# Consecutive gaps. The omitted third gap is n-a-b.
PAIRS = {
    2: ((1, 2), (1, 9)),
    3: ((1, 5), (1, 29)),
    4: ((1, 9), (9, 59)),
    5: ((1, 12), (15, 155)),
    6: ((186, 222), (6, 64)),
    7: ((36, 954), (462, 528)),
    8: ((1142, 1234), (119, 287)),
    9: ((19, 2358), (1695, 4045)),
    10: ((118, 5621), (2681, 11177)),
    11: ((411, 13456), (5447, 28021)),
    12: ((35534, 45256), (39060, 41730)),
    13: ((96913, 98113), (26284, 168742)),
    14: ((33687, 437159), (61366, 409480)),
}


def absent(d, n):
    if d < 2:
        raise ValueError("PM1 needs depth >= 2")
    u = lengths(d)
    width = sum(u[1:]) + u[-1]
    if n < width:
        raise ValueError("circle too small")
    yield from (width - k for k in accumulate(u[1:]))
    yield from range(width, n)


def bits(u, w):
    """Evaluate the signed product at 2. Binary coefficients are proved by PS2."""
    x = (1 << u[-1]) - 1
    for i, (q, p) in enumerate(zip(u, u[1:])):
        shift = p - q if (w >> i) & 1 else q
        x += (x << p) - (x << shift)
    return x


def line(x, a, b):
    ends = x & (x >> (a + b))
    return sum((ends & (x >> gap)).bit_count() for gap in {a, b})


def verify(d, pair):
    panel = PellPanels(d)
    n = int(nextprime(panel.span))
    holes = set(absent(d, n))
    if len(pair) != 2 or any(min(a, b) < 1 or n - a - b not in holes for a, b in pair):
        raise ValueError("expected two patterns with an absent closing gap")
    columns = [panel.column(a, b, n) for a, b in pair]
    seen = {}
    ties = []
    for w, row in enumerate(zip(*columns, strict=True)):
        x = bits(panel.u, w)
        values = tuple(line(x, a, b) for a, b in pair)
        if values != row:
            raise ArithmeticError((d, w, values, row))
        if values in seen:
            ties.append((seen[values], w, values))
        else:
            seen[values] = w
    return n, len(seen), ties


if __name__ == "__main__":
    for d, pair in PAIRS.items():
        n, count, ties = verify(d, pair)
        print(d, n, pair, count, "distinct", len(ties), "excess", flush=True)
        if ties:
            raise ArithmeticError(ties[:3])

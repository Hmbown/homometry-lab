"""RP2. Enclose all possible three-block intersections at level five."""

from itertools import product
from src.pell_shadows import lengths, support

# At each bit, S and T split into these children (coefficients of p,q, type).
S, T = 0, 1
children = {
    (0, S): [(0, 0, S), (1, 1, T)],
    (0, T): [(0, 0, S), (1, 0, S), (1, 2, T)],
    (1, S): [(0, 0, T), (2, -1, S)],
    (1, T): [(0, 0, T), (1, 0, S), (2, 0, S)],
}


def possible(a, b, den):
    # |a + b*q/p| < 22/7 for den=1 or 2*(22/7 + 1) for den=2.
    bound = 66 if den == 1 else 174
    lo, hi = sorted([21 * a + 7 * b, 21 * a + 9 * b])
    return lo < bound and hi > -bound


def descend(states, den):
    result = set()
    for a, b, s, t in states:
        for f in (0, 1):
            for (i, j, u), (k, l_, v) in product(children[f, s], children[f, t]):
                y = a + den * (k - i)
                x = 2 * y + b + den * (l_ - j)
                if possible(x, y, den):
                    result.add((x, y, u, v))
    return result


def terminal(den):
    A, B, steps = (10, 11, 5) if den == 1 else (41, 61, 8)
    states = {
        (a, b, s, t)
        for a, b, s, t in product(
            range(-A, A + 1, den), range(-B, B + 1, den), [S, T], [S, T]
        )
        if possible(a, b, den)
    }
    sizes = [len(states)]
    for _ in range(steps):
        states = descend(states, den)
        sizes.append(len(states))
    return states, sizes


def lookup():
    u = lengths(5)
    p, q = u[-1], u[-2]
    words = [(set(support(5, w)), set(support(5, w, p + q))) for w in range(32)]
    integer, counts1 = terminal(1)
    odd, counts2 = terminal(2)
    # An edge joins two translated blocks. Omit pairs which are identical
    # or disjoint for every word. Reverse endpoints to orient lexicographically.
    edges = set()
    for a, b, s, t in integer:
        if (a, b, s) <= (0, 0, t):
            continue
        if any(any(i - a * p - b * q in row[t] for i in row[s]) for row in words):
            edges.add((a, b, s, t))
    assert not any(
        t == u_ and (a + c, b + d, s, v) in edges
        for a, b, s, t in edges
        for c, d, u_, v in edges
    )
    triples = sorted(
        (a, b, s, t, c, d, v)
        for a, b, s, t in edges
        for c, d, u_, v in odd
        if u_ == s and (c - 2 * a, d - 2 * b, t, v) in odd
    )
    table = []
    for w in words:
        entries = []
        for a, b, s, t, c, d, v in triples:
            pair = [x for x in w[s] if x - a * p - b * q in w[t]]
            h = (c * p + d * q) // 2
            entries.append(
                [sum(x - h - e in w[v] for x in pair) for e in range(-99, 100)]
            )
        table.append(entries)

    def signatures(e):
        return [tuple((col[99 + e], col[99 - e]) for col in row) for row in table]

    cert = []
    for e in range(100):
        sig = signatures(e)
        tie = next(
            ([i, j] for j in range(32) for i in range(j) if sig[i] == sig[j]), None
        )
        cert.append(dict(abs_e=e, distinct=len(set(sig)), tie=tie))
    return dict(
        integer_sizes=counts1,
        odd_sizes=counts2,
        edges=sorted(edges),
        triples=len(triples),
        rows=cert,
    )

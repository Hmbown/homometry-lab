"""Exact finite linear checks for Pell line counts. See notes/2026-12-12-pell-anatomy.md."""

from collections import Counter
from functools import cache
from itertools import product
from math import gcd
from src.pell_gap_obstruction import children

# A state is (i,j,k, A,B,C,D), 2nd and 3rd starts relative to first
START = (0, 0, 0, 0, 0, 0, 0)
F = (-1,)
G = (-2,)


@cache
def trans(state, bit):
    """Expand the three blocks, change scale, then discard impossible overlaps."""
    i, j, k, a, b, c, d = state
    out = Counter()
    for (left, m, r), (h, n, s), (o, t, v) in product(
        children[bit, i], children[bit, j], children[bit, k]
    ):
        B = a + h - left
        A = 2 * B + b + n - m
        D = c + o - left
        C = 2 * D + d + t - m
        if all(
            min(21 * x + 7 * y, 21 * x + 9 * y) < 80
            and max(21 * x + 7 * y, 21 * x + 9 * y) > -80
            for x, y in [(A, B), (C, D), (A - C, B - D)]
        ):
            out[r, s, v, A, B, C, D] += 1
    return out


def add(row, key, value):
    if value:
        row[key] = row.get(key, 0) + value
        if row[key] == 0:
            del row[key]


# Difference compared with all zeros. Label 1 = actual, 0 = reference.
def update(vec, f, low=False):
    row = {}
    for x, n in vec.items():
        if x == F or x == G:
            continue
        sign, *z = x
        for y, m in trans(tuple(z), f if sign else 0).items():
            add(row, (sign, *y), n * m)
    if low:  # Two successive predictions in the position index j.
        add(row, F, vec.get(G, 0))
        add(row, G, 2 * vec.get(G, 0) + vec.get(F, 0))
    else:
        add(row, F, vec.get(G, 0))
        add(row, G, vec.get(G, 0) + vec.get(F, 0))
    return row


def basis(vectors, step):
    """Smallest invariant rational span using fraction-free elimination."""
    pending = list(vectors)
    R = {}
    for v in pending:
        w = v.copy()
        while w:
            lead = max(w)
            if lead not in R:
                R[lead] = w
                pending.extend(step(w, f) for f in [0, 1])
                break
            r = R[lead]
            h, g = w[lead], r[lead]
            w = {x: m * g for x, m in w.items()}
            for x, m in r.items():
                add(w, x, -m * h)
            if w:
                b = gcd(*w.values())
                if b > 1:
                    w = {x: m // b for x, m in w.items()}
    return list(R.values())


def shift(v, pat):
    w = {}
    for x, n in v.items():
        if x in (F, G):
            continue
        s, i, j, k, a, b, c, d = x
        for A, B, C, D in pat:
            add(w, (s, i, j, k, a - A, b - B, c - C, d - D), n)
    return w


def highstep(v, f):
    return update(v, f)


def lowstep(v, f):
    return update(v, f, True)


def initial():
    return {(1, *START): 1, (0, *START): -1, G: 1}


@cache
def one(z, f):
    i, j, k, a, b, c, d = z
    A, B = [{0, 4, 5}, {0, 3, 5, 6}] if f == 0 else [{0, 1, 5}, {0, 1, 3, 6}]
    x, y, u = ((A, B)[t] for t in (i, j, k))
    return sum(r - (3 * a + b) in y and r - (3 * c + d) in u for r in x)


def finish(w, f):
    return sum(
        n * one(z[1:], f if z[0] else 0) for z, n in w.items() if z not in (F, G)
    ) - w.get(F, 0)


def to_upper(a, b, levels):
    """Write a*u[j]+b*u[j-1] in the basis u[j+levels],u[j+levels-1]."""
    for _ in range(levels):
        a, b = b, a - 2 * b
    return a, b


def prediction(index, p, q, prev, now):
    """Differences relative to index zero. prev,now = F(h−1),F(h)."""
    u = (p + q) // 2
    v = p - q
    a = p + 3 * q
    b = (3 * p + 7 * q) // 2
    at_zero = [a, 0, u, 2 * u, 2 * u, u, 0, a]
    at_one = [b, 0, v, 3 * u, 3 * u + v, 2 * u, v, b + v]
    return prev * (at_zero[index] - a) + now * (at_one[index] - b)


def middle(H, pack):
    if pack:
        levels = 4
        a, b, z = (1, 0), (8, 3), (9, 3)
    else:
        levels = 2
        a, b, z = (0, 1), (1, 1), (1, 2)
    pattern = [(*to_upper(*x, levels), *to_upper(*z, levels)) for x in (a, b)]
    V = []
    for h in H:
        for bits in product([0, 1], repeat=levels):
            w = shift(h, pattern)
            for bit in bits:
                w = lowstep(w, bit)
            idx = sum((f ^ bits[0]) << i for i, f in enumerate(bits[::-1]))
            for key, p, q in [(F, 3, 1), (G, 7, 3)]:
                now = h.get(F, 0)
                value = (
                    prediction(idx, p, q, h.get(G, 0) - now, now)
                    if pack
                    else idx * (p - q) * now
                )
                add(w, key, value)
            V.append(w)
    return V


def dot(w, v):
    return sum(n * v.get(k, 0) for k, n in w.items())


def check_low(V):
    """Check orthogonality against all terminal columns pulled back by either bit."""
    X = {k for w in V for k in w}
    while True:
        adj = {k: [lowstep({k: 1}, f) for f in [0, 1]] for k in X}
        xx = X | {q for vv in adj.values() for y in vv for q in y}
        if len(xx) == len(X):
            break
        X = xx

    def rev(col, f):
        return {k: m for k, r in adj.items() if (m := dot(r[f], col))}

    Z = [{k: r for k in X if (r := finish({k: 1}, f))} for f in (0, 1)]
    L = basis(Z, rev)
    for w in V:
        for v in L:
            if dot(w, v) != 0:
                raise ArithmeticError(("nonzero residual", dot(w, v)))
    return dict(
        states=len(X),
        middle_rows=len(V),
        backward_rank=len(L),
        products=len(V) * len(L),
    )


def verify_first(H):
    from src.pell_shadows import support

    blocks = [(set(support(4, w)), set(support(4, w, 58))) for w in range(16)]

    @cache
    def direct(key, word):
        sign, i, j, k, a, b, c, d = key
        A = blocks[word if sign else 1]
        return sum(
            r - 41 * a - 17 * b + offset in A[j] and r - 41 * c - 17 * d + 5 in A[k]
            for r in A[i]
            for offset in (2, 3)
        )

    for row in H:
        for word in range(16):
            actual = sum(n * direct(k, word) for k, n in row.items() if k not in (F, G))
            f, g = row.get(F, 0), row.get(G, 0)
            index = word & 7
            expected = (
                0 if index in (1, 2, 5, 6) else f if index in (3, 4) else f + 2 * g
            )
            if actual != expected:
                raise ArithmeticError(("first edge", word, actual, expected))
    return len(H) * 16


def certificate():
    H = basis([initial()], highstep)
    return dict(
        forward_rank=len(H),
        first_checks=verify_first(H),
        single=check_low(middle(H, False)),
        packed=check_low(middle(H, True)),
    )

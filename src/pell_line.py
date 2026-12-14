"""Two ordinary line triples for the standard S list. See notes/2026-12-13-pell-line.md."""

from functools import cache
from itertools import product

from src.pell_gap_obstruction import children, possible
from src.pell_shadows import lengths, support


def patterns(d):
    """Consecutive gaps. Empty at d=1 and one probe at d=2."""
    if d < 1:
        raise ValueError("positive depth required")
    if d == 1:
        return ()
    if d == 2:
        return ((2, 6),)
    q, p = lengths(d)[-2:]
    return tuple((k - 3, k + 3) for k in ((p - q) // 2, (p + q) // 2))


def expand(state, bit):
    """Expand one level. Edge 1 is integer, edges 2 and 3 have errors ±3."""
    a, b, s, t, c, d, v = state
    for (i, j, h), (k, shift, u), (o, z, r) in product(
        children[bit, s], children[bit, t], children[bit, v]
    ):
        y = a + k - i
        x = 2 * y + b + shift - j
        w = c + 2 * (o - i)
        q = 2 * w + d + 2 * (z - j)
        if (x, y, h) < (0, 0, u):
            x, y, h, u, q, w = -x, -y, u, h, q - 2 * x, w - 2 * y
        if (
            possible(x, y, 1)
            and possible(q, w, 2)
            and possible(q - 2 * x, w - 2 * y, 2)
        ):
            yield x, y, h, u, q, w, r


@cache
def system():
    states = [(0, 0, 1, 0, c, d, v) for c, d, v in [(-1, -1, 1), (1, 1, 0), (3, 1, 1)]]
    roots = [list(expand((1, r, 0, 0, 1, r, 0), 0)) for r in (-1, 1)]
    for row in roots:
        for key in row:
            if key not in states:
                states.append(key)
    # Appending to this work list closes it under both expansions.
    for state in states:
        for bit in (0, 1):
            for key in expand(state, bit):
                if key not in states:
                    states.append(key)
    matrices = [
        [tuple(states.index(key) for key in expand(state, bit)) for state in states]
        for bit in (0, 1)
    ]
    probes = [tuple(states.index(key) for key in row) for row in roots]
    base = []
    for word in range(32):
        blocks = [set(support(5, word, n)) for n in (99, 140)]
        base.append(
            tuple(
                sum(
                    x - 99 * a - 41 * b in blocks[t]
                    and x - (99 * c + 41 * d) // 2 - e in blocks[v]
                    for x in blocks[s]
                    for e in (-3, 3)
                )
                for a, b, s, t, c, d, v in states
            )
        )
    return matrices, probes, base


def apply(matrix, vec):
    return tuple(sum(vec[i] for i in row) for row in matrix)


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y, strict=True))


def add(x, y):
    return tuple(a + b for a, b in zip(x, y, strict=True))


def perm(bit, x):
    return (x[0], x[2], x[1]) if bit == 0 else (x[1], x[0], x[2])


def initial(base):
    return (base[0], tuple(map(min, zip(*base)))[:3], tuple(map(max, zip(*base)))[:3])


def step(matrices, state):
    """One linear update of the baseline vector and the two extreme vectors."""
    ref, lo, hi = state
    f, g = [apply(mat, ref) for mat in matrices]
    c = add(f[:3], perm(0, ref))
    d = add(g[:3], perm(1, ref))
    v, w = sub(c, perm(0, hi)), sub(c, perm(0, lo))
    x, y = sub(d, perm(1, hi)), sub(d, perm(1, lo))
    nxt = f, (v[0], v[1], x[2]), (y[0], w[1], w[2])
    return nxt, (c, d), (v, w, x, y), sub(g, f)


def small_readings(d, word):
    points = set(support(d, word))
    return tuple(
        sum(x + t in points and x + a + b in points for x in points for t in {a, b})
        for a, b in patterns(d)
    )


def require(cond, error):
    if not cond:
        raise ArithmeticError(error)


def certificate():
    """Exact finite checks for all depths. No floating point or rank heuristics."""
    for d in range(1, 6):
        n = 1 << (d - 1)
        require(len({small_readings(d, w) for w in range(n)}) == n, ("base", d))
    matrices, probes, base = system()
    u = sub(base[1], base[0])
    v = add(u, sub(base[3], base[0]))

    def check(vec):
        a, b = vec[:2]
        require(vec == tuple(a * i + b * j for i, j in zip(u, v)), "outside plane")

    for vec, coords in [(u, (1, 0, -1)), (v, (0, 1, -1))]:
        require(vec[:3] == coords, "basis")
        for bit, mat in enumerate(matrices):
            image = apply(mat, vec)
            check(image)
            require(image[:3] == tuple(-a for a in perm(bit, vec)), "permutation")
        require(apply(probes, vec) == (-vec[1], vec[2]), "readout")
    for vec in base:
        check(sub(vec, base[0]))

    require(len({vec[:3] for vec in base}) == 32, "base triples")
    state = initial(base)
    dim = len(base[0]) + 6
    gaps = []
    # Linear residuals vanish identically if they vanish through dim-1.
    for _ in range(dim + 6):
        state, _, (low, h, x, y), delta = step(matrices, state)
        check(delta)
        gap = x[0] - h[0]
        require((low[1], h[1], gap) == (x[1], y[1], low[2] - y[2]), "extrema")
        gaps.append(gap)
    residual = [c - 2 * b - a for a, b, c in zip(gaps, gaps[1:], gaps[2:])]
    e = [c + b + 2 * a for a, b, c in zip(residual, residual[1:], residual[2:])]
    require(gaps[:2] == [17, 34] and residual[:2] == [-4, 24], "initial values")
    require(e[:2] == [16, 20], "affine start")
    require(all(c - 2 * b + a == 0 for a, b, c in zip(e, e[1:], e[2:])), "recurrence")
    return dict(states=dim - 6, dimension=dim, gap_checks=len(e) - 2, gaps=gaps[:6])


def readings(d, word):
    if d < 1 or not 0 <= word < (1 << (d - 1)):
        raise ValueError("expected positive depth and a word with top bit zero")
    if d <= 5:
        return small_readings(d, word)
    matrices, probes, base = system()
    vec = base[word % 32]
    for j in range(5, d - 1):
        vec = apply(matrices[(word >> j) & 1], vec)
    return apply(probes, vec)


def decode(d, counts):
    """Recover the index from the two counts, or raise ValueError off the list."""
    counts = tuple(counts)
    if len(counts) != len(patterns(d)):
        raise ValueError("wrong count length")
    if d <= 5:
        for w in range(1 << (d - 1)):
            if small_readings(d, w) == counts:
                return w
        raise ValueError("unknown counts")
    matrices, probes, base = system()
    state = initial(base)
    history = []
    for j in range(5, d - 1):
        state, offsets, bounds, _ = step(matrices, state)
        history.append((offsets, bounds[1][0]))
    ref = state[0]
    a, b = sub(counts, apply(probes, ref))
    t = add(ref[:3], (a - b, -a, b))
    word = 0
    for offsets, upper in reversed(history):
        bit = int(t[0] > upper)
        word = word * 2 + bit
        t = perm(bit, sub(offsets[bit], t))
    for k, vec in enumerate(base):
        if t == vec[:3]:
            return word * 32 + k
    raise ValueError("unknown counts")

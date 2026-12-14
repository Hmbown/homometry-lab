"""Two line probes inserted at an interior scale. See the PL2 proof."""

from fractions import Fraction
from functools import cache
from src.pell_local import LocalPanel, group_reader
from src.pell_transfer import prediction
from itertools import product
from src.pell_line import (
    apply,
    expand,
    sub,
    add,
    perm,
    require,
    patterns,
    system,
    initial,
    step,
)
from src.pell_shadows import lengths, support
from src.pell_transfer import START, F, G, trans, basis, to_upper, add as accumulate


def high(row, bit):
    out = {}
    accumulate(out, F, row.get(G, 0))
    accumulate(out, G, row.get(F, 0) + row.get(G, 0))
    for z, n in row.items():
        if z not in (F, G):
            for key, v in trans(z, bit).items():
                accumulate(out, key, v * n)
    return out


@cache
def children(state, bit):
    return tuple(expand(state, bit))


def insert(row, r, bits):
    # Defer a displacement p+r*q on the second block and half that
    # displacement plus or minus three on the third to level k+3.
    a, b = to_upper(1, r, 3)
    u = {}
    for key, n in row.items():
        if key in (F, G):
            continue
        i, j, t, x, y, w, s = key
        accumulate(u, (x + a, y + b, i, j, 2 * w + a, 2 * s + b, t), n)
    for f in bits:
        w = {}
        for key, n in u.items():
            for nxt in children(key, f):
                accumulate(w, nxt, n)
        u = w
    return u


def factors(i, x, y):
    """Rows multiply the two PL1 coordinates for depth j+1."""
    a, b, c, d = 2 * x + 3 * y, 4 * x + 7 * y, x + 2 * y, 3 * x + 4 * y
    return [
        (0, c, a, 0),
        (b, 0, -b, -c),
        (0, -d, b, d),
        (a, d, -a, 0),
        (0, d, a, 0),
        (b, 0, -b, -d),
        (0, -c, b, c),
        (a, c, -a, 0),
    ][i]


def bottom(states, word):
    blocks = [set(support(5, word, n)) for n in (99, 140)]
    return tuple(
        sum(
            x - 99 * a - 41 * b in blocks[t]
            and x - (99 * c + 41 * d) // 2 - e in blocks[v]
            for x in blocks[s]
            for e in (-3, 3)
        )
        for a, b, s, t, c, d, v in states
    )


def certificate():
    H = basis([{START: 1, G: 1}], high)
    outputs = []
    states = [(0, 0, 1, 0, c, d, v) for c, d, v in [(-1, -1, 1), (1, 1, 0), (3, 1, 1)]]
    used = set(states)

    def include(row):
        for key in row:
            if key not in used:
                states.append(key)
                used.add(key)

    for r in (-1, 1):
        for bits in product((0, 1), repeat=5):
            i = bits[-1] + 2 * bits[-2] + 4 * bits[-3]
            for h in H:
                row = insert(h, r, bits)
                include(row)
                outputs.append((row, factors(i, h.get(F, 0), h.get(G, 0)), int(r == 1)))
    for z in states:
        for f in (0, 1):
            include(children(z, f))
    index = {key: i for i, key in enumerate(states)}
    matrices = [[[index[k] for k in children(z, f)] for z in states] for f in (0, 1)]
    ref = bottom(states, 0)
    u = sub(bottom(states, 1), ref)
    v = add(u, sub(bottom(states, 3), ref))

    def check(z):
        require(z == tuple(z[0] * a + z[1] * b for a, b in zip(u, v)), "plane")

    for w in range(32):
        check(sub(bottom(states, w), ref))
    for vec, triple in [(u, (1, 0, -1)), (v, (0, 1, -1))]:
        require(vec[:3] == triple, "basis")
        for bit, mat in enumerate(matrices):
            z = apply(mat, vec)
            check(z)
            require(z[:3] == tuple(-x for x in perm(bit, triple)), "action")
    for _ in states:
        x, y = [apply(m, ref) for m in matrices]
        check(sub(y, x))
        ref = x
    # u+(-v) has PL1 readings (1,0), -u has (0,1).
    for row, coeffs, col in outputs:
        for t, vec in enumerate([sub(u, v), sub((0,) * len(u), u)]):
            value = sum(n * vec[index[key]] for key, n in row.items())
            require(value == coeffs[2 * t + col], "transfer")
    return dict(
        high_rank=len(H),
        states=len(states),
        outputs=len(outputs),
        products=2 * len(outputs),
    )


def fibonacci(d):
    seq = [0, 1]
    while len(seq) <= d:
        seq.append(seq[-1] + seq[-2])
    return seq


def splits(d):
    """PL1 branch offsets, gap widths and zero-word references, indexed by bit."""
    matrices, _, base = system()
    state = initial(base)
    result = {}
    for i in range(5, d):
        ref = state[0][:3]
        state, offsets, limits, _ = step(matrices, state)
        upper, lower = limits[1][0], limits[2][0]
        result[i] = (ref, offsets, upper + lower, lower - upper)
    return result


def schedule(d):
    """List (j, stop) where a pair at depth j+2 reads bits j-1 down to stop."""
    if d < 28:
        return []
    u, fib, levels = lengths(d), fibonacci(d), splits(d)
    j = d - 23
    result = []
    while j >= 5:
        k = j + 2
        scale = fib[d - k]
        limit = 4 * (u[k] + u[k - 1])
        stop = j
        if scale > limit:
            stop = 0
        else:
            while stop > 5 and scale * levels[stop - 1][-1] > limit:
                stop -= 1
        require(stop < j, "no progress")
        result.append((j, stop))
        j = stop
    return result


def budget(d):
    if d < 28:
        return d - 1 - 2 * max(0, (d - 12) // 3)
    pairs = schedule(d)
    return 14 + 2 * len(pairs)


class MultiscalePanel(LocalPanel):
    """PL2. The fixed first-prime queries and exact recovery, assuming valid readings."""

    def __init__(self, d):
        if d < 28:
            super().__init__(d)
            return
        D = self._setup(d, True)
        self.levels = splits(d)
        self.fib = fibonacci(d)
        self.pairs = schedule(d)
        self.queries = []
        self.upper = []
        for j in range(d - 3, d - 12, -1):
            self.upper.append((j, self.single(j)))
        for j in range(d - 14, d - 24, -3):
            p, q = self.u[j], self.u[j - 1]
            gaps = (p, 8 * p + 3 * q)
            self.queries.append(gaps)
            h = d - j - 4
            base = self.count(0, gaps, None)
            starts = [
                base + prediction(i, p, q, self.fib[h - 1], self.fib[h])
                for i in range(8)
            ]
            self.upper.append((j, group_reader(starts, 2 * sum(gaps))))
        for j, _ in self.pairs:
            self.queries.extend(patterns(j + 2))
        r, q, p = self.u[-3:]
        self.queries.append((q - r, r + min(3 * p - D, self.n - D)))
        require(len(self.queries) == budget(d), "length")

    def single(self, j):
        p, q = self.u[j], self.u[j - 1]
        gaps = (q, p + q)
        self.queries.append(gaps)
        cut = self.count(0, gaps, None) + (p - q) * self.fib[self.d - j - 2]
        return lambda value: int(value >= cut)

    def decode(self, values):
        if self.d < 28:
            return super().decode(values)
        if len(values) != len(self.queries):
            raise ValueError("wrong number of readings")
        answers = iter(map(int, values))
        w = 0
        for j, reader in self.upper:
            edges = reader(next(answers))
            width = 1 if j >= self.d - 11 else 3
            for i in reversed(range(j, j + width)):
                w |= (((edges >> (i - j)) ^ (w >> (i + 1))) & 1) << i
        for j, stop in self.pairs:
            k = j + 2
            h = self.d - k
            L = self.u[k] + self.u[k - 1]
            r, s = [next(answers) - L - self.count(w, g, None) for g in patterns(k)]
            a, b, c, f = factors((w >> j) & 7, self.fib[h - 3], self.fib[h - 2])
            det = a * f - b * c
            A, B = Fraction(r * f - s * c, det), Fraction(s * a - r * b, det)
            t = add(self.levels[j][0], (A - B, -A, B))
            for i in range(j - 1, max(stop, 5) - 1, -1):
                _, offsets, mid, _ = self.levels[i]
                bit = int(2 * t[0] > mid)
                w |= bit << i
                t = perm(bit, sub(offsets[bit], t))
            if stop == 0:
                target = tuple(map(round, t))
                _, _, base = system()
                w |= next(i for i, x in enumerate(base) if x[:3] == target)
        answer = next(answers)
        for candidate in (w, w ^ ((1 << (self.d - 1)) - 1)):
            if self.count(candidate, self.queries[-1], self.n) == answer:
                return candidate
        raise ValueError("inconsistent final reading")

"""PA3. Fixed triple queries and recovery without listing the candidate family."""

from collections import defaultdict
from itertools import product
from sympy import nextprime
from src.pell_gap_obstruction import children
from src.pell_shadows import lengths
from src.pell_transfer import prediction


class LocalPanel:
    """The first prime circle by default. Gaps (a,b) stand for {0,a,a+b}."""

    def _setup(self, d, circle):
        self.d = d
        self.u = u = lengths(d)
        self.width = [(1, 2)]
        degree = 0
        for q, p in zip(u, u[1:]):
            degree += p
            self.width.append((p + degree, p + q + degree))
        D = self.width[d][0] - 1
        self.n = int(nextprime(D)) if circle else None
        return D

    def __init__(self, d, circle=True):
        D = self._setup(d, circle)
        u = self.u
        fib = [0, 1]
        for _ in u:
            fib.append(sum(fib[-2:]))
        self.local = []
        self.queries = []
        if d == 1:
            return
        j = 0
        while j <= d - 3:
            pack = j > 0 and j <= d - 14
            if j == 0:
                gaps = (1, 8) if d < 11 else (2, 3)
            else:
                p, q = u[j], u[j - 1]
                gaps = (p, 8 * p + 3 * q) if pack else (q, p + q)
            self.queries.append(gaps)
            if d < 11:
                # Finite base cases. No candidate enumeration at larger depths.
                from src.pell_panels import PellPanels

                edges = {}
                for w, x in enumerate(PellPanels(d).column(*gaps, self.n)):
                    bit = ((w ^ (w >> 1)) >> j) & 1
                    if edges.setdefault(int(x), bit) != bit:
                        raise ArithmeticError((d, j, x))
                self.local.append((j, edges.__getitem__))
            elif pack:
                h = d - j - 4
                base = self.count(0, gaps, None)
                starts = [
                    base + prediction(i, p, q, fib[h - 1], fib[h]) for i in range(8)
                ]
                self.local.append(
                    (j, group_reader(starts, 2 * sum(gaps) if circle else 0))
                )
            elif j == 0:
                cut = self.count(1, gaps, None) + fib[d - 4]
                self.local.append((j, lambda value, t=cut: int(value < t)))
            else:
                cut = self.count(0, gaps, None) + (p - q) * fib[d - j - 2]
                self.local.append((j, lambda value, t=cut: int(value >= t)))
            j += 3 if pack else 1
        r, q, p = u[-3:]
        delta = min(3 * p - D, self.n - D) if circle else 3 * p - D
        self.queries.append((q - r, r + delta))

    def count(self, word, gaps, n):
        """Scalar ST2 with integer coordinates for a single known word."""

        # Propagate multiplicities down one layer at a time. Identical
        # translated intersections share all remaining work, and the stack
        # depth is independent of d.
        def normalized(k, state):
            start = max(x for x, _ in state)
            if all(x + self.width[k][t] > start for x, t in state):
                return tuple(sorted({(x - start, t) for x, t in state}))

        a, b = gaps
        layer = defaultdict(int)
        for s in (a, b):
            for x, y in product((0, n) if n else (0,), repeat=2):
                key = normalized(self.d, ((0, 0), (x - s, 0), (y - a - b, 0)))
                if key is not None:
                    layer[key] += 1

        for k in range(self.d, 0, -1):
            p, q = self.u[k], self.u[k - 1]
            f = word >> (k - 1) & 1
            lower = defaultdict(int)
            for state, mult in layer.items():
                options = [
                    [(x + i * p + j * q, r) for i, j, r in children[f, t]]
                    for x, t in state
                ]
                for z in product(*options):
                    key = normalized(k - 1, z)
                    if key is not None:
                        lower[key] += mult
            layer = lower
        total = sum(
            mult * min(x + self.width[0][t] for x, t in state)
            for state, mult in layer.items()
        )
        return total // 2 if a == b or (n and n - a - b in (a, b)) else total

    def readings(self, word):
        if not 0 <= word < 1 << (self.d - 1):
            raise ValueError("expected high bit zero")
        return [self.count(word, g, self.n) for g in self.queries]

    def decode(self, values):
        """Recover a promised word, assuming exact counts in query order."""
        if len(values) != len(self.queries):
            raise ValueError("wrong number of readings")
        if self.d == 1:
            return 0
        w = 0
        for (j, read), value in reversed(list(zip(self.local, values))):
            edge_bits = read(int(value))
            w |= edge_bits << j
        # Invert adjacent XOR, first taking the next-to-top bit to be zero.
        shift = 1
        while shift < self.d:
            w ^= w >> shift
            shift *= 2
        for candidate in (w, w ^ ((1 << (self.d - 1)) - 1)):
            if self.count(candidate, self.queries[-1], self.n) == values[-1]:
                return candidate
        raise ValueError("inconsistent final reading")


def group_reader(starts, extra):
    def read(value):
        for i, x in enumerate(starts):
            if x <= value <= x + extra:
                return i ^ (i >> 1)
        raise ValueError("outside the eight possible intervals")

    return read

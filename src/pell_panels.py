"""Count one triple on all Pell words by intersecting translated blocks."""

from itertools import product
from functools import lru_cache
import numpy as np
from src.pell_shadows import lengths


class PellPanels:
    def __init__(self, d, top=0):
        if not 1 <= d <= 23 or top not in (0, 1):
            raise ValueError("expected depth 1..23 and top block 0 or 1")
        self.top = top
        self.d = d
        u = self.u = lengths(d)
        self.width = [(1, 2)]
        self.blocks = {}
        h = 0
        for j in range(1, d + 1):
            p, q = u[j], u[j - 1]
            h += p
            self.width.append((p + h, p + q + h))
            self.blocks[j, 0, 0] = ((0, 0), (p + q, 1))
            self.blocks[j, 0, 1] = ((0, 0), (p, 0), (p + 2 * q, 1))
            self.blocks[j, 1, 0] = ((2 * p - q, 0), (0, 1))
            self.blocks[j, 1, 1] = ((2 * p, 0), (p, 0), (0, 1))
        self.span = self.width[-1][top] - 1

    def column(self, a, b, n=None, stats=None):
        """Offsets 0,a,a+b. On circles assume n>span and n not divisible by 3."""
        if min(a, b) <= 0 or (
            n is not None and (n <= max(a + b, self.span) or n % 3 == 0)
        ):
            raise ValueError("invalid gaps or modulus")

        @lru_cache(None)
        def rec(j, state):
            if j == 0:
                return np.array(
                    [
                        min(x + self.width[0][t] for x, t in state)
                        - max(x for x, t in state)
                    ],
                    dtype=np.int64,
                )
            half = 1 << (j - 1)
            out = np.zeros(2 * half, dtype=np.int64)
            width = self.width[j - 1]
            for flip in [0, 1]:
                row = out[flip * half : (flip + 1) * half]
                branches = [
                    [(x + y, r) for y, r in self.blocks[j, flip, t]] for x, t in state
                ]
                for child in product(*branches):
                    hi = min(x + width[t] for x, t in child)
                    lo = max(x for x, t in child)
                    if lo >= hi:
                        continue
                    new = tuple(sorted(set((x - lo, t) for x, t in child)))
                    row += rec(j - 1, new)
            return out

        ans = np.zeros(1 << (self.d - 1), dtype=np.int64)
        for step in {a, b}:
            for y, z in product([0] if n is None else [0, n], repeat=2):
                state = ((0, self.top), (y - step, self.top), (z - a - b, self.top))
                if max(x for x, _ in state) - min(x for x, _ in state) > self.span:
                    continue
                ans += rec(self.d, state)[: len(ans)]
        if n is not None and n - a - b in (a, b):
            ans //= 2
        if stats is not None:
            stats.update(rec.cache_info()._asdict())
        rec.cache_clear()
        return ans

"""Counting and designing reflection-invariant three-point measurements.

A pattern (a,b) means offsets (0,a,a+b), with both orientations counted.
On the line use n=None. On the circle use an odd prime n>3.
"""

from collections import defaultdict
from itertools import combinations
from math import isqrt

from src.pell_shadows import support


def candidates():
    """Depth-eight supports, with the high flip fixed to zero."""
    return tuple(support(8, w) for w in range(128))


def mask(points):
    return sum(1 << i for i in points)


def masks(points, n):
    """Return support and a padded copy for shifts."""
    x = mask(points)
    return x, x if n is None else x | (x << n)


def raw_count(row, a, b):
    """Two orientations. Double the count if any two shape gaps are equal."""
    x, y = row
    ends = x & (y >> (a + b))
    return (ends & (y >> a)).bit_count() + (ends & (y >> b)).bit_count()


def gap_pairs(n, span):
    """All shape representatives. For circles use sorted cyclic gaps."""
    if n is None:
        for a in range(1, span // 2 + 1):
            yield a, range(a, span - a + 1)
    else:
        for a in range(1, n // 3 + 1):
            yield a, range(a, (n - a) // 2 + 1)


def validate_circle(n):
    if n is not None and (n <= 3 or any(n % i == 0 for i in range(2, isqrt(n) + 1))):
        raise ValueError("circle size must be a prime above 3")


def counts(rows, pattern, n=None):
    """Compute actual counts, handling the stabilizer of a symmetric shape."""
    a, b = pattern
    validate_circle(n)
    if a < 1 or b < 1 or (n is not None and a + b >= n):
        raise ValueError("need three distinct ordered offsets starting at zero")
    symmetric = a == b or (n is not None and n - a - b in (a, b))
    return tuple(raw_count(row, a, b) // (2 if symmetric else 1) for row in rows)


def direct_count(points, pattern, n=None):
    """Independent membership loop with deduplication of actual subsets."""
    a, b = pattern
    s = set(points)
    found = set()
    for i in s:
        for step in (a, b):
            j, k = i + step, i + a + b
            if n is not None:
                j, k = j % n, k % n
            if j in s and k in s:
                found.add(tuple(sorted((i, j, k))))
    return len(found)


def collisions(columns):
    """Number of unordered candidate pairs left indistinguishable."""
    groups = defaultdict(int)
    for code in zip(*columns, strict=True):
        groups[code] += 1
    return sum(k * (k - 1) // 2 for k in groups.values())


def lower_chunk(rows, n, span, lo, hi):
    """Scan [lo,hi) in the first gap. Stop each column at its first tie."""
    checked = 0
    evaluations = 0
    for a, seconds in gap_pairs(n, span):
        if lo <= a < hi:
            for b in seconds:
                checked += 1
                seen = set()
                for row in rows:
                    value = raw_count(row, a, b)
                    evaluations += 1
                    if value in seen:
                        break
                    seen.add(value)
                else:
                    raise ArithmeticError(("separating single", n, a, b))
    return dict(lo=lo, hi=hi, patterns=checked, evaluations=evaluations)


def threshold_edges(rows, patterns, n=None):
    """For each pair of factor bits keep the widest observed threshold gap.

    w is the row index. The last (implicit) bit is zero. Return a maximum
    bottleneck spanning tree in this menu, or fail if disconnected.
    """
    size = len(rows)
    if size < 2 or size & (size - 1):
        raise ValueError("need all words in order with one bit fixed")
    depth = size.bit_length()
    cuts = {
        sum(1 << w for w in range(size) if ((w >> i) ^ (w >> j)) & 1): (i, j)
        for i, j in combinations(range(depth), 2)
    }
    best = {}
    for a, b in patterns:
        col = counts(rows, (a, b), n)
        order = sorted(range(size), key=col.__getitem__)
        left, right = col[order[size // 2 - 1]], col[order[size // 2]]
        if left == right:
            continue
        flip = col[0] >= right
        cut = sum(1 << w for w, v in enumerate(col) if (v >= right) != flip)
        if cut in cuts:
            edge = cuts[cut]
            item = (right - left, -a - b, -a, left, right, flip)
            if edge not in best or best[edge] < item:
                best[edge] = item
    labels = list(range(depth))
    tree = []
    for (i, j), (gap, neg_span, neg_a, left, right, flip) in sorted(
        best.items(), key=lambda e: e[1], reverse=True
    ):
        if labels[i] != labels[j]:
            old = labels[i]
            labels = [labels[j] if v == old else v for v in labels]
            tree.append(
                dict(
                    i=i,
                    j=j,
                    a=-neg_a,
                    b=neg_a - neg_span,
                    threshold=(left + right + 1) // 2,
                    low_max=left,
                    high_min=right,
                    invert=flip,
                )
            )
    if len(tree) != depth - 1:
        raise ValueError("insufficient threshold edges")
    return tree


def decode(tree, answers):
    """Recover the word from binary answers before polarity correction."""
    known = {len(tree): 0}
    remaining = list(zip(tree, answers, strict=True))
    while remaining:
        for edge, answer in remaining:
            i, j = edge["i"], edge["j"]
            if (i in known) != (j in known):
                if j in known:
                    i, j = j, i
                known[j] = known[i] ^ int(answer) ^ int(edge["invert"])
                remaining.remove((edge, answer))
                break
        else:
            raise ValueError("not a spanning tree")
    return sum(bit << i for i, bit in known.items())


def spectral_interval(word, j=98):
    """Enclose the real cubic statistic in thousandths using interval arithmetic."""
    from mpmath import iv
    from src.pell_shadows import pell_history

    if not 0 <= word < 128 or j % 3769 == 0:
        raise ValueError("expected a depth-eight representative and nonzero frequency")
    old = iv.dps
    try:
        iv.dps = 35

        def transform(freq):
            def z(t):
                theta = 2 * iv.pi * ((freq * t) % 3769) / 3769
                return iv.mpc(iv.cos(theta), iv.sin(theta))

            f = (1 - z(1393)) / (1 - z(1))
            for i, (a, b) in enumerate(pell_history(8)):
                f *= 1 - z(b if word & (1 << i) else a) + z(a + b)
            return f

        f, g = transform(j), transform(2 * j)
        scaled = 1000 * (f * f * iv.mpc(g.real, -g.imag)).real
        k = round(float(scaled.mid))
        if not (scaled > k - 1 and scaled < k + 1):
            raise ArithmeticError("interval too wide")
        return k - 1, k + 1
    finally:
        iv.dps = old

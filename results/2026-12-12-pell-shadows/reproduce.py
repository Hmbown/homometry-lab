"""Rebuild the deterministic PS1–PS3 comparison from the repository root."""

import json
from pathlib import Path
from math import isqrt, log, sqrt
from itertools import pairwise

from src import homometry
from src.pell_shadows import bounds, support


def check(ok, context):
    if not ok:
        raise ArithmeticError(context)


def packed(r, word, k):
    """Independent integer evaluation at B>k, with no coefficient arrays."""
    base = 1 << k.bit_length()
    value = (base**k - 1) // (base - 1)
    a, b = 1, 2
    for j in range(r):
        value *= 1 - base ** (b if word & (1 << j) else a) + base ** (a + b)
        a, b = a + b, 2 * a + b
    return value


def line(r, k):
    words = []
    baseline = None
    for word in range(1 << r):
        points = support(r, word, k)
        d = points[-1]
        width = k.bit_length()
        forward = sum(1 << (width * t) for t in points)
        reverse = sum(1 << (width * (d - t)) for t in points)
        check(forward == packed(r, word, k), (r, k, word, "product"))
        # Every directed count is <= k, so there are no carries.
        corr = forward * reverse
        if baseline is None:
            baseline = corr
        check(corr == baseline, (r, k, word, "correlation"))
        words.append(points)
    check(len(set(words)) == 1 << r, (r, k, "distinct"))
    for points, partner in zip(words, reversed(words)):
        check(
            tuple(points[-1] - x for x in reversed(points)) == partner, (r, k, "flip")
        )
    return words


def cyclic_key(points, n):
    """Rotate to a largest gap in either orientation, allowing ties."""
    gaps = tuple(y - x for x, y in pairwise(points)) + (n - points[-1],)
    largest = max(gaps)
    return min(
        g[i:] + g[:i]
        for g in (gaps, gaps[::-1])
        for i, gap in enumerate(g)
        if gap == largest
    )


def mask_key(points, n):
    """Independent orbit check using every occupied origin and both signs."""
    mask = (1 << n) - 1
    return min(
        (doubled >> (sign * x % n)) & mask
        for sign in (1, -1)
        for value in [sum(1 << (sign * t % n) for t in points)]
        for doubled in [value | (value << n)]
        for x in points
    )


def cyclic(words, n, reference):
    count = len({cyclic_key(w, n) for w in words})
    if reference:
        expected = homometry.icv(words[0], n)
        check(all(homometry.icv(w, n) == expected for w in words), (n, "ICV"))
        check(
            len({homometry.dihedral_canon(w, n) for w in words}) == count,
            (n, "reference orbits"),
        )
    else:
        check(len({mask_key(w, n) for w in words}) == count, (n, "bit orbits"))
    return count


def verify(r):
    row = bounds(r)
    k, h, d = row["k"], row["all_k_from"], row["span"]
    other = sorted({k + bounds(r - 1)["k"], h, h + 1})
    for size in other:
        line(r, size)
    words = line(r, k)
    check(words[0][-1] == d, (r, "span"))
    row["sizes_checked"] = [k] + other
    row["words_per_size"] = len(words)
    prime = next(
        n for n in range(d + 1, 2 * d + 1) if all(n % i for i in range(2, isqrt(n) + 1))
    )
    # Independently count ordered differences by intersecting shifted masks.
    expected = homometry.icv(words[0], prime)
    mask = (1 << prime) - 1
    for points in words:
        value = sum(1 << t for t in points)
        doubled = value | (value << prime)
        actual = tuple(
            (value & ((doubled >> i) & mask)).bit_count()
            for i in range(1, prime // 2 + 1)
        )
        check(actual == expected, (prime, "shifted ICV"))
    cases = sorted({d + 1, prime, 3 * k - 1, 3 * k, 3 * k + 1, 2 * d + 1})
    row["first_prime_above_span"] = prime
    row["classes_by_modulus"] = {}
    row["reference_moduli"] = []
    for n in cases:
        ref = r <= 5 or (r == 6 and n in (prime, 3 * k))
        count = cyclic(words, n, ref)
        check(count == len(words) // (4 if n == 3 * k else 2), (r, n, "PS3"))
        row["classes_by_modulus"][n] = count
        if ref:
            row["reference_moduli"].append(n)
    return row


if __name__ == "__main__":
    report = {
        "alpha": log(2) / log(1 + sqrt(2)),
        "checks": [verify(r) for r in range(2, 9)],
    }
    Path(__file__).with_name("checks.json").write_text(
        json.dumps(report, indent=2) + "\n"
    )
    for row in report["checks"]:
        print(row["depth"], row["k"], row["classes_by_modulus"])

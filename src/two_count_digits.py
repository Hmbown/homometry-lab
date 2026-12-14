"""A product family needing exactly two ordinary triple counts (ST1)."""

from math import prod
from itertools import product
from sympy import primerange, prime


def design(r):
    """Return the digit primes, weights, point count and diameter."""
    if r < 1:
        raise ValueError("at least one prime digit is needed")
    primes = tuple(map(int, primerange(2, prime(r) + 1)))
    weights = []
    step = 1
    for diameter in (3, 3, *(7 * p + 3 for p in primes)):
        weights.append(step)
        step *= 2 * diameter + 1
    return (
        primes,
        tuple(weights),
        9 * prod(3 * (p + 1) for p in primes),
        (step - 1) // 2,
    )


def probes(r):
    _, m, _, _ = design(r)
    return tuple((0, s, 3 * s) for s in (m[0] + m[1], m[0] + sum(m[2:])))


def readouts(r, word):
    """No materialization. Bit zero flips the second anchor."""
    if not 0 <= word < 2 ** (r + 1):
        raise ValueError("word out of range")
    primes, _, size, _ = design(r)
    return (
        0 if word & 1 else size // 9,
        3 * prod(p for i, p in enumerate(primes, 1) if not (word >> i) & 1),
    )


def recover(r, x, y):
    primes, _, size, _ = design(r)
    if x not in (0, size // 9) or y <= 0 or y % 3:
        raise ValueError("invalid counts")
    word = int(x == 0)
    y //= 3
    for i, p in enumerate(primes, 1):
        if y % p:
            word |= 1 << i
        else:
            y //= p
    if y != 1:
        raise ValueError("invalid product")
    return word


def tiny_support(r, word):
    """Explicit coordinates for small direct controls."""
    if not 1 <= r <= 3 or not 0 <= word < 2 ** (r + 1):
        raise ValueError("small controls only")
    primes, m, _, _ = design(r)
    a = (0, 1, 3)
    digits = [a, a]
    for p in primes:
        digits.append(
            tuple(7 * j + x for j in range(p + 1) for x in (a if j < p else (0, 2, 3)))
        )
    for i in range(1, len(digits)):
        if (word >> (i - 1)) & 1:
            digit = digits[i]
            digits[i] = tuple(max(digit) - v for v in digit)
    return tuple(sorted(sum(w * x for w, x in zip(m, row)) for row in product(*digits)))

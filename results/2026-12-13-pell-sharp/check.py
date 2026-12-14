"""PSH1. Replay the circle cutoff and its four recurring counterexamples."""

from itertools import permutations

from src.pell_line import patterns, readings
from src.pell_shadows import lengths, support


CASES = {
    6: (815, 6, 7, (21, 50)),
    7: (1969, 10, 11, (48, 129)),
    8: (4755, 56, 59, (103, 308)),
    9: (11481, 22, 23, (295, 738)),
}


def require(condition, evidence):
    if not condition:
        raise ArithmeticError(evidence)


def coordinates(j, word):
    a, b = 1, 0
    for i in range(1, j):
        a, b = (1 - b if (word >> i) & 1 else 1 - a), a
    return a, b


def extra(j, word):
    a, _ = coordinates(j, word)
    _, b = coordinates(j, (1 << j) - 1 - word)
    return 1 - (a if word & 1 else b)


def modular(points, n, a, b):
    """Enumerate distinct translated and reflected subsets explicitly."""
    copies = set()
    for x in points:
        for sign in (-1, 1):
            y = (x + sign * a) % n
            z = (x + sign * (a + b)) % n
            if y in points and z in points:
                copies.add(tuple(sorted((x, y, z))))
    return len(copies)


def line(points, a, b):
    return sum(x + a in points and x + a + b in points for x in points)


def cuts(points, n, a, b):
    """Count the six possible increasing orders inside the support interval."""
    gaps = a, b, n - a - b
    require(len(set(gaps)) == 3, gaps)
    return sum(line(points, r, s) for r, s, _ in permutations(gaps))


def check_word(d, word):
    points = set(support(d, word))
    diameter = max(points)
    probes = patterns(d)
    cutoff = diameter + max(probes[1])
    direct = tuple(line(points, a, b) + line(points, b, a) for a, b in probes)
    require(direct == readings(d, word), (d, word, direct))
    h = sum(lengths(d)[1:-1])
    require(h - 1 not in points and diameter - h + 1 not in points, (d, word))
    for n in (cutoff + 1, cutoff, cutoff - 1):
        first = tuple(modular(points, n, *probe) for probe in probes)
        second = tuple(cuts(points, n, *probe) for probe in probes)
        change = extra(d - 1, word) if n < cutoff else 0
        expected = direct[0], direct[1] + change
        require(first == second == expected, (d, word, n, first, second, expected))
    return cutoff - 1, direct, first


def main():
    for d in range(3, 8):
        for word in range(1 << (d - 1)):
            check_word(d, word)
        print(f"S{d}: checked {1 << (d - 1)} words at three orders")
    for d, (n, i, j, shared) in CASES.items():
        for word, change in ((i, 0), (j, 1)):
            size, direct, answer = check_word(d, word)
            require(size == n and answer == shared, (d, word, size, answer))
            require(direct == (shared[0], shared[1] - change), (d, word, direct))
        print(f"S{d}: n={n}, words {i},{j} both give {shared}")
    for d in range(10, 30):
        _, i, j, _ = CASES[6 + (d - 6) % 4]
        x, y = readings(d, i)
        require(readings(d, j) == (x, y - 1), (d, i, j))
        require((extra(d - 1, i), extra(d - 1, j)) == (0, 1), (d, i, j))
    print("Forward line readings and prefix recurrence predict the collisions through S29")


if __name__ == "__main__":
    main()

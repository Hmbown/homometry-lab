"""Nine-point triples in Z/(3m) from a width-seven pattern in Z × Z/3."""

from itertools import combinations, product
from math import gcd

Points = tuple[int, ...]

# An entry lists the occupied rows in one column. A and B are translated
# by 1-m relative to the two integer representatives in the first example.
COLUMNS = (
    ((0,), (2,), (), (0,), (0, 2), (), (0, 2), (0, 2)),
    ((0,), (0, 2), (2,), (0,), (0, 2), (), (), (0, 2)),
    ((0,), (0,), (), (0,), (0, 2), (), (0, 1), (0, 2)),
)


def triple(m: int, stride: int = 1) -> tuple[Points, ...]:
    """One representative of every class in the selected fibre in Z/(3m)."""
    if m < 8 or gcd(m, stride) != 1:
        raise ValueError("need m >= 8 and stride coprime to m")
    return tuple(
        tuple(
            sorted(
                (stride * i + m * j) % (3 * m)
                for i, column in enumerate(pattern)
                for j in column
            )
        )
        for pattern in COLUMNS
    )


def strides(m: int) -> tuple[int, ...]:
    """Choose one stride from each pair u, m-u modulo 3m."""
    if m < 8:
        raise ValueError("need m >= 8")
    return tuple(u for u in range(1, 3 * m) if gcd(u, m) == 1 and u < (m - u) % (3 * m))


def orbit(points: Points, n: int) -> Points:
    """Least representative under translations and reflections."""
    return min(
        tuple(sorted(sign * (x - origin) % n for x in points))
        for sign in (-1, 1)
        for origin in points
    )


def anchored_fibre(target: tuple[int, ...], n: int) -> tuple[set[Points], int]:
    """Exhaust the nine-point fibre by subtracting used unordered distances."""
    if len(target) != n // 2 or sum(target) != 36 or min(target) < 0:
        raise ValueError("expected the interval counts for nine points")
    counts = [0, *target]
    d = max(i for i, v in enumerate(counts) if v)
    dist = [[min(abs(x - y), n - abs(x - y)) for y in range(n)] for x in range(n)]
    result = set()
    nodes = 0

    def visit(chosen, available):
        nonlocal nodes
        nodes += 1
        if len(chosen) == 9:
            result.add(orbit(chosen, n))
            return
        while len(chosen) + len(available) >= 9:
            z = available.pop()
            used = [dist[z][x] for x in chosen]
            for t in used:
                counts[t] -= 1
            if all(counts[t] >= 0 for t in used):
                extended = chosen + (z,)
                visit(
                    extended,
                    [y for y in available if all(counts[dist[y][x]] for x in extended)],
                )
            for t in used:
                counts[t] += 1

    counts[d] -= 1
    visit((0, d), [x for x in range(n) if counts[dist[x][0]] and counts[dist[x][d]]])
    return result, nodes


def correlation(points: Points, n: int) -> tuple[int, ...]:
    """All directed counts, including zero, by bit intersections."""
    mask = sum(1 << x for x in points)
    doubled = mask | (mask << n)
    return tuple((mask & (doubled >> d)).bit_count() for d in range(n))


def projections(m: int) -> tuple[tuple[tuple[int, int], ...], ...]:
    """Exhaust multiplicities mod m with a heaviest column placed at zero."""
    if m < 8:
        raise ValueError("need m >= 8")
    # Projected target at positive offsets 1,...,7 and their negatives.
    target = [0] * m
    target[0] = 15
    for i, c in enumerate((7, 5, 9, 4, 2, 4, 2), 1):
        target[i] += c
        target[-i] += c

    # Columns outside distance seven from zero have zero multiplicity.
    sites = [d for d in range(1, m) if target[d]]
    result = []
    for size, weight in ((7, 3), (6, 2)):
        for tail in combinations(sites, size - 1):
            columns = (0,) + tail
            pairs = [
                (i, j, (x - y) % m)
                for i, x in enumerate(columns)
                for j, y in enumerate(columns[:i])
            ]
            if any(target[d] == 0 for _, _, d in pairs):
                continue
            for heavy in combinations(range(1, size), 0 if weight == 3 else 2):
                w = [weight] + [1] * (size - 1)
                for i in heavy:
                    w[i] = 2
                actual = [0] * m
                actual[0] = sum(x * x for x in w)
                for i, j, d in pairs:
                    actual[d] += w[i] * w[j]
                    actual[-d] += w[i] * w[j]
                if actual == target:
                    result.append(tuple(zip(columns, w)))
    return tuple(result)


def lifted_fibres(m: int) -> tuple[dict[Points, set[Points]], int]:
    """Lift all projected solutions for the three strides 1+s*m at once."""
    n = 3 * m
    targets = {correlation(triple(m, 1 + s * m)[0], n): set() for s in range(3)}
    tested = 0
    for projection in projections(m):
        options = [tuple(combinations(range(3), w)) for _, w in projection]
        # Translation by m makes any two-element subset at zero {0,1}.
        options[0] = options[0][:1]
        for rows in product(*options):
            points = tuple(
                i + m * j for (i, _), subset in zip(projection, rows) for j in subset
            )
            tested += 1
            key = correlation(points, n)
            if key in targets:
                targets[key].add(orbit(points, n))
    return targets, tested

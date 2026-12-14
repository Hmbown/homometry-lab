"""An exact 12-site, equal-scatterer reconstruction problem. No measured data."""

from itertools import combinations
from math import sqrt
from cmath import exp, pi

SITES = 12
ROWS = ((0, 1, 4, 6), (0, 1, 3, 7))
# 2 cos(2 pi j / 12) = a + b sqrt(3)
COS = (
    (2, 0),
    (0, 1),
    (1, 0),
    (0, 0),
    (-1, 0),
    (0, -1),
    (-2, 0),
    (0, -1),
    (-1, 0),
    (0, 0),
    (1, 0),
    (0, 1),
)


def intensities(row):
    """Return exact integer coefficient pairs, including the zero order."""
    values = []
    for h in range(SITES):
        a, b = len(row), 0
        for x, y in combinations(row, 2):
            u, v = COS[(x - y) * h % SITES]
            a += u
            b += v
        values.append((a, b))
    return tuple(values)


def amplitudes(row):
    return tuple(sum(exp(2j * pi * h * x / SITES) for x in row) for h in range(SITES))


def triples(row):
    return [
        t
        for t in combinations(row, 3)
        if sorted(min(b - a, SITES - b + a) for a, b in combinations(t, 2)) == [3, 4, 5]
    ]


def orbit(row):
    return {
        tuple(sorted((x * sign + i) % SITES for x in row))
        for i in range(SITES)
        for sign in (-1, 1)
    }


def reconstruct():
    target = intensities(ROWS[0])
    all_rows = list(combinations(range(SITES), 4))
    fits = []
    for row in all_rows:
        exact = intensities(row)
        if any(
            abs(abs(z) ** 2 - (a + b * sqrt(3))) > 1e-9
            for z, (a, b) in zip(amplitudes(row), exact, strict=True)
        ):
            raise ArithmeticError(row)
        if exact == target:
            fits.append(row)
    classes = {min(orbit(row)) for row in fits}
    if classes != set(ROWS) or len(fits) != 48 or len(all_rows) != 495:
        raise ArithmeticError((len(all_rows), len(fits), classes))
    with_triangle = [row for row in fits if triples(row)]
    if set(with_triangle) != orbit(ROWS[1]) or any(
        len(triples(row)) != 1 for row in with_triangle
    ):
        raise ArithmeticError("triangle split failed")
    return len(all_rows), len(fits), sorted(classes), len(with_triangle)


if __name__ == "__main__":
    total, fits, classes, extra = reconstruct()
    print(
        f"{total} four-site rows. {fits} fit exactly. {len(classes)} up to shift and reflection."
    )
    for row in classes:
        print(
            row,
            "intensities",
            [a for a, b in intensities(row)],
            "3,4,5 triples",
            triples(row),
        )
    print(f"{extra} fit with a triangle, all equivalent to B.")

"""Finite checks for SC1–SC4. Run with PYTHONPATH=. from repository root."""

import json
from itertools import combinations
from pathlib import Path

from src.pell_shadows import allowed_sizes, history_support, pell_history, product_sizes


def require(value, context):
    if not value:
        raise ArithmeticError(context)


def multiply(h, middle, degree):
    # Compute coefficients from the three preimages of each exponent.
    return [
        sum(
            sign * h[i - j]
            for j, sign in ((0, 1), (middle, -1), (degree, 1))
            if 0 <= i - j < len(h)
        )
        for i in range(len(h) + degree)
    ]


def prefixes(h):
    total = 0
    f = []
    for v in h:
        total += v
        f.append(total)
    return f


def steps(f, cap):
    # Only t>=0 with t+d below the conductor can witness failure.
    return [d for d in range(1, cap + 1) if all(x <= y for x, y in zip(f, f[d:]))]


def difference_mask(x, y):
    mask = 0
    for t in x:
        mask |= y << t
    return mask


def audit_pairs(f, sizes):
    degree = len(f) - 1
    supports = {}
    for m in sizes:
        # Obtain A_m by taking the first occupied point in each residue.
        supports[m] = [
            next(i for i in range(r, degree + m, m) if i >= degree or f[i])
            for r in range(m)
        ]
    offset = degree + max(sizes)
    rev = {m: sum(1 << (offset - x) for x in s) for m, s in supports.items()}
    excluded = sum(1 << d for d in [0] + sizes if d < degree)
    full = (1 << degree) - 1
    for m, x in supports.items():
        for n, y in rev.items():
            dif = difference_mask(x, y)
            require(dif >> (offset + m) == full ^ excluded, ("outer", m, n))
            if m != n or m != sizes[0]:
                central = ((1 << (m + n - 1)) - 1) << (offset - n + 1)
                require(dif & central == central, ("central", m, n))
    return len(sizes) ** 2


def legal(limit):
    stats = dict(oriented_nodes_including_root=0, pairs=0, shift_checks=0)

    def visit(history, word, h):
        f = prefixes(h)
        require(set(f) <= {0, 1}, history)
        degree = len(h) - 1
        expected = allowed_sizes(history)
        actual = steps(f, limit + 4)
        require(
            actual == list(expected) + list(range(expected[-1] + 1, limit + 5)), history
        )
        require(
            history_support(history, word)
            == tuple(
                i
                for i in range(degree + actual[0])
                if sum(h[max(0, i - actual[0] + 1) : i + 1])
            ),
            history,
        )
        stats["oriented_nodes_including_root"] += 1
        stats["shift_checks"] += limit + 4
        stats["pairs"] += audit_pairs(f, [d for d in actual if d <= degree + 4])
        for a, b in combinations(actual, 2):
            if a + b + degree <= limit:
                for bit, shift in enumerate((a, b)):
                    visit(
                        history + ((a, b),),
                        word + (bit << len(history)),
                        multiply(h, shift, a + b),
                    )

    visit((), 0, [1])
    return stats


def arbitrary(limit, spaced):
    # Generate all ordered lists with optional spacing, even
    # after illegal prefixes. Compare one orientation with exact L_k H
    # multiplication via base evaluation for a second binary check.
    stats = dict(nonempty_lists=0, working=0, rejected=0, boundary=0)

    def visit(history, h, base_value):
        prev = len(h) - 1
        for p in range(3, limit - prev + 1):
            for a in range(1, (p + 1) // 2):
                b = p - a
                if spaced and prev > p + b:
                    continue
                pairs = history + ((a, b),)
                stats["nonempty_lists"] += 1
                stats["boundary"] += prev == p + b
                product = multiply(h, a, p)
                binary = set(prefixes(product)) <= {0, 1}
                if spaced:
                    try:
                        allowed_sizes(pairs)
                    except ValueError:
                        legal_list = False
                    else:
                        legal_list = True
                else:
                    predicted = product_sizes(pairs)
                    legal_list = bool(predicted)
                    if binary:
                        require(
                            tuple(steps(prefixes(product), prev + p)) == predicted,
                            pairs,
                        )
                # At k=deg H, all coefficients of L_k H have absolute
                # value at most 3^depth. Base B exceeds that bound by >1,
                # so base digits 0/1 are equivalent to binary coefficients.
                value = base_value * (1 - base**a + base**p)
                packed = value * ((base ** (prev + p) - 1) // (base - 1))
                mask = (base ** (2 * (prev + p)) - 1) // (base - 1)
                require(binary == legal_list == ((packed & ~mask) == 0), pairs)
                stats["working" if binary else "rejected"] += 1
                visit(pairs, product, value)

    base = 1 << (3 ** (limit // 3) + 1).bit_length()
    visit((), [1], 1)
    return stats


if __name__ == "__main__":
    result = dict(
        legal_total_at_most_35=legal(35),
        spacing_total_at_most_19=arbitrary(19, True),
        unrestricted_total_at_most_22=arbitrary(22, False),
        pell_sizes={r: allowed_sizes(pell_history(r)) for r in range(1, 9)},
    )
    print(json.dumps(result, indent=2))
    Path(__file__).with_name("checks.json").write_text(
        json.dumps(result, indent=2) + "\n"
    )

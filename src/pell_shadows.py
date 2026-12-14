"""Dense homometric sets and their exact size constraints (PS1–PS3, SC1–SC4)."""

from itertools import accumulate, pairwise

History = tuple[tuple[int, int], ...]


def lengths(depth: int) -> tuple[int, ...]:
    """Return u_0 through u_depth, including the initial shift 1."""
    if depth < 1:
        raise ValueError("depth must be positive")
    u = [1, 3]
    for _ in range(1, depth):
        u.append(2 * u[-1] + u[-2])
    return tuple(u)


def pell_history(depth: int) -> History:
    """Choose the smallest two available positive shifts each round."""
    return tuple((a, p - a) for a, p in pairwise(lengths(depth)))


def allowed_sizes(history: History) -> tuple[int, ...]:
    """Legal sizes up to the total degree. Every larger size also works.

    Input pairs are ordered smaller first. The empty product allows all
    positive sizes, represented here by (1,). An invalid history raises
    ValueError. Use product_sizes instead to allow reordering.
    """
    if not history:
        return (1,)
    degrees = []
    for a, b in history:
        if not 0 < a < b:
            raise ValueError("expected distinct positive shifts a < b")
        for shift in (a, b):
            remainder = shift
            for degree in reversed(degrees):
                if remainder == 0:
                    break
                remainder -= degree
                if remainder < 0:
                    raise ValueError(
                        f"{shift} is not a step after {len(degrees)} rounds"
                    )
        degrees.append(a + b)
    return tuple(accumulate(reversed(degrees)))


def product_sizes(factors: History) -> tuple[int, ...]:
    """Recognize an unordered product of 1-x^a+x^(a+b) or its reversal.

    Pairs must satisfy 0 < a < b. Return () if no positive k works.
    Otherwise return all working k up to the total degree, with all
    larger sizes implicit. The empty product returns (1,).
    """
    if any(not 0 < a < b for a, b in factors):
        raise ValueError("expected distinct positive shifts a < b")
    try:
        return allowed_sizes(tuple(sorted(factors)))
    except ValueError:
        return ()


def support(depth: int, word: int, k: int | None = None) -> tuple[int, ...]:
    """Bit j (low bit first) reverses factor j+1. Default k is u_depth."""
    return history_support(pell_history(depth), word, k)


def history_support(
    history: History, word: int, k: int | None = None
) -> tuple[int, ...]:
    """Construct one support for any history obeying the two-step rule."""
    sizes = allowed_sizes(history)
    if not 0 <= word < 1 << len(history):
        raise ValueError("word must fit in depth bits")
    if k is None:
        k = sizes[0]
    if k < sizes[-1] and k not in sizes:
        raise ValueError("k is not an allowed size for this history")
    # Multiply the signed factors first, then convolve with k ones.
    h = [1]
    for j, (a, b) in enumerate(history):
        p = a + b
        if word & (1 << j):
            a = p - a
        nxt = h + [0] * p
        for i, value in enumerate(h):
            nxt[i + a] -= value
            nxt[i + p] += value
        h = nxt
    points = []
    coefficient = 0
    for t in range(len(h) + k - 1):
        if t < len(h):
            coefficient += h[t]
        if k <= t:
            coefficient -= h[t - k]
        if coefficient == 1:
            points.append(t)
        elif coefficient != 0:
            raise ArithmeticError(f"nonbinary coefficient {coefficient} at {t}")
    if len(points) != k:
        raise ArithmeticError("wrong cardinality")
    return tuple(points)


def bounds(depth: int) -> dict[str, int]:
    """Sufficient thresholds, without enumerating the family."""
    u = lengths(depth)
    h = sum(u[1:])
    span = u[-1] + h - 1
    return dict(
        depth=depth,
        classes=1 << (depth - 1),
        k=u[-1],
        all_k_from=h,
        span=span,
        all_n_from=3 * u[-1] + 1,
        first_no_wrap=span + 1,
    )

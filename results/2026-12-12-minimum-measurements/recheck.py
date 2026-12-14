"""Independent lower bound. Integer evaluation at 2 and middle-point anchors."""

from pathlib import Path
import json

D = 3768
P = D + 1


def at_two(w):
    x = (1 << 1393) - 1
    for bit, (a, d) in enumerate(
        zip((1, 3, 7, 17, 41, 99, 239, 577), (3, 7, 17, 41, 99, 239, 577, 1393))
    ):
        t = d - a if w & (1 << bit) else a
        x *= 1 - (1 << t) + (1 << d)
    assert x.bit_length() == P and x.bit_count() == 1393
    return x


def verify(circle):
    # At centre x require one of (-a,+b) or (+a,-b).
    rows = [at_two(w) for w in reversed(range(128))]
    if circle:
        rows = [r | (r << P) | (r << (2 * P)) for r in rows]
    window = ((1 << P) - 1) << (P if circle else 0)
    total = 0
    longest = 0
    for span in range(2, (2 * P // 3 if circle else D) + 1):
        for a in range(max(1, 2 * span - P) if circle else 1, span // 2 + 1):
            b = span - a
            seen = set()
            for r in rows:
                centre = r & window
                k = (centre & (r << a) & (r >> b)).bit_count() + (
                    centre & (r >> a) & (r << b)
                ).bit_count()
                if k in seen:
                    break
                seen.add(k)
            else:
                raise ArithmeticError((circle, a, b))
            longest = max(longest, len(seen))
            total += 1
        if span % 500 == 0:
            print(circle, span, total, flush=True)
    assert total == ((P - 1) * (P + 1) // 12 if circle else D * D // 4)
    return dict(patterns=total, max_distinct_prefix=longest)


if __name__ == "__main__":
    result = {name: verify(name == "circle") for name in ("circle", "line")}
    print(result)
    Path(__file__).with_name("independent.json").write_text(
        json.dumps(result, indent=2) + "\n"
    )

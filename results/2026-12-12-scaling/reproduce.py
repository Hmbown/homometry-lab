"""Verify fixed witnesses. No heuristic search is needed for this replay."""

from pathlib import Path
import json
import hashlib
import subprocess
import tempfile
import numpy as np
from sympy import nextprime
from src.pell_panels import PellPanels

# Consecutive gaps. S means the standard depth. T uses the longer initial block.
panels = {
    "S2": (2, 8, 3, 6),
    "S3": (17, 21, 13, 18),
    "S4": (43, 54, 35, 51),
    "S5": (72, 92, 8, 30),
    "S6": (61, 267, 16, 292),
    "S7": (538, 620, 276, 511),
    "S20": (41527074, 48676767, 44807647, 47132137),
    "S20-b": (47845157, 55940198, 45430850, 51301058),
    "S20-c": (41262609, 53474289, 42771430, 53033581),
    "S20-d": (35454984, 51293253, 44798830, 55856551),
    "S21": (81465998, 96528618, 99779422, 120544104),
    "S21-b": (106331273, 136661244, 106324839, 136717491),
    "S22": (252825864, 334063913, 238464970, 314375822),
    "S23": (606441260, 808452170, 615742933, 798735852),
    "S23-a": (622542335, 714505535, 616154434, 798381285),
    "S23-b": (607207098, 799882551, 605721072, 800192235),
    "L9": (2293, 2370, 1293, 3023),
    "L10": (6393, 6616, 5597, 6020),
    "L11": (19, 5353, 13447, 13908),
    "L12": (31440, 34860, 4601, 6315),
    "S8": (903, 937, 109, 2190),
    "S9": (1354, 1425, 2159, 3517),
    "S10": (4395, 8826, 6456, 7280),
    "S11": (15374, 17520, 12735, 14638),
    "S12": (23009, 25242, 50625, 62835),
    "S13": (117310, 117518, 40840, 92359),
    "S14": (209618, 293127, 302725, 344929),
    "S15": (327132, 499528, 383226, 815446),
    "S16": (1160245, 1965415, 1447315, 1715421),
    "S17": (1755412, 4414828, 3004524, 3221116),
    "S18": (5829502, 6213436, 3853075, 9328141),
    "S19": (16659987, 20657066, 7448313, 22385525),
    "S20-old": (23813754, 25524690, 63230749, 63841130),
    "S21-old": (39456602, 171017167, 115777499, 143028623),
    "S22-old": (142985464, 346979743, 208119167, 331530589),
    "T20": (26986829, 48023264, 59532166, 78714126),
    "T21": (27760727, 130376309, 45919798, 124462022),
}
# A final yes/no question. None denotes a threshold conditional on the tied answers.
fallback = {
    "L12": (24, 34, 37750),
    "S20-old": (1, 8, 83964087),
    "S21-old": (59, 94, 190845000),
    "S22-old": (97393006, 128904335, None),
    "S23-a": (1, 8, 1265772399),
    "S23-b": (1, 8, 1265772399),
    "T20": (1, 8, 124003000),
    "T21": (1, 8, 305713953),
}


def check(name, exe):
    d = int(name.split("-")[0][1:])
    top = int(name.startswith("T"))
    m = PellPanels(d, top)
    n = None if name.startswith("L") else int(nextprime(m.span))

    def both(a, b):
        x = m.column(a, b, n)
        raw = subprocess.check_output(
            [exe, str(d), str(n or 0), "column", str(a), str(b)] + ["T"] * top
        )
        y = np.frombuffer(raw, dtype=np.int32)
        assert np.array_equal(x, y)
        return x

    a, b, c, e = panels[name]
    x, y = both(a, b), both(c, e)
    codes = (x << 32) | y
    idx = np.argsort(codes)
    loc = np.flatnonzero(np.diff(codes[idx]) == 0)
    # Independent lexicographic sort of the two answers, no packing.
    order = np.lexsort((x, y))
    same = (np.diff(x[order]) == 0) & (np.diff(y[order]) == 0)
    assert same.sum() == len(loc) and np.all(np.diff(loc) > 1)
    assert (name in fallback) == bool(len(loc))
    result = dict(
        points=m.u[-1] + top * m.u[-2],
        span=m.span,
        n=n,
        classes=len(x),
        offsets=[[0, a, a + b], [0, c, c + e]],
        distinct_counts=[len(np.unique(v)) for v in [x, y]],
        answer_pairs=len(x) - len(loc),
        ties=len(loc),
        sha256_le_u64=hashlib.sha256(codes.astype("<u8").tobytes()).hexdigest(),
    )
    if name == "S23":
        result["former_ties"] = {
            str(w): [int(x[w]), int(y[w])] for w in (2156116, 2156216, 1752804, 1753058)
        }
    if name == "S20":
        result["former_tie"] = {
            str(w): [int(x[w]), int(y[w])] for w in [319688, 319698]
        }
    if name == "S9":
        scaled = [
            (round(u * m.span / 3768), round(v * m.span / 3768))
            for u, v in [(903, 937), (109, 2190)]
        ]
        f, g = [both(u, v) for u, v in scaled]
        _, cnt = np.unique((f << 32) | g, return_counts=True)
        result["scaled_gaps"] = scaled
        result["scaled_tied_pairs"] = int(cnt.dot(cnt - 1) // 2)
    if name == "S22-old":
        assert len(np.unique(codes[::2])) == len(x) // 2
        assert not np.any((idx[loc] % 2 == 0) & (idx[loc + 1] % 2 == 0))
        result["all_even_words_separated"] = len(x) // 2
    if len(loc):
        u, v, t = fallback[name]
        z = both(u, v)
        extra = []
        for pos in loc:
            i, j = sorted(map(int, idx[pos : pos + 2]))
            cut = t if t is not None else int(max(z[i], z[j]))
            assert (z[i] >= cut) != (z[j] >= cut)
            extra.append(
                dict(
                    words=[i, j],
                    counts=[int(x[i]), int(y[i])],
                    third=[int(z[i]), int(z[j])],
                    threshold=cut,
                )
            )
        if t is not None:
            assert len(np.unique((codes << 1) | (z >= t))) == len(x)
        result.update(extra_offsets=[0, u, u + v], fixed_threshold=t, exceptions=extra)
    return result


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / "counts"
        subprocess.run(
            [
                "c++",
                "-std=c++17",
                "-O3",
                "-Wall",
                "-Wextra",
                "src/pell_panel_search.cpp",
                "-o",
                exe,
            ],
            check=True,
        )
        result = {}
        for name in panels:
            row = result[name] = check(name, exe)
            print(name, row["n"], row["classes"], row["ties"], flush=True)
        Path(__file__).with_name("panels.json").write_text(
            json.dumps(result, indent=2) + "\n"
        )

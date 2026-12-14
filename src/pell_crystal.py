"""The wrong crystal can fit every peak. Exact data for a 64-second lesson."""

import argparse
from math import tau, cos, sin
from pathlib import Path

from PIL import Image

from src.pell_diffraction import ROWS, amplitudes, intensities, reconstruct
from src.pell_film import (
    Frame,
    BG,
    INK,
    DIM,
    TRACK,
    SUN,
    MINT,
    CORAL,
    SIZE,
    render,
    ease,
    tint,
)
from src.pell_music import (
    COLORS,
    pairs,
    point,
    note,
    keys,
    events,
    scatter,
    score,
    MINOR,
)

CUTS = (0, 6, 12, 18, 24, 30, 36, 44, 50, 56, 64)
EDGE_COLORS = {3: SUN, 4: "#94B8FF", 5: "#F29AC4"}


def heading(f, i, s, title, subtitle):
    f.text(
        58,
        63,
        "X-RAY DIFFRACTION   /   1D MODEL"
        if i < 2
        else "THE SAME SITES AS NOTES"
        if i < 6
        else "RECONSTRUCTING THE ROW"
        if i < 8
        else "LARGER TEST   /   PELL FAMILY",
        24,
        DIM,
        2,
        "lm",
    )
    f.text(
        1022,
        63,
        f"0:{int(CUTS[i] + s):02d}"
        if CUTS[i] + s < 60
        else f"1:{int(CUTS[i] + s - 60):02d}",
        25,
        DIM,
        2,
        "rm",
    )
    f.path([(58, 104), (1022, 104)], TRACK, 2)
    f.path([(58, 104), (58 + 964 * (CUTS[i] + s) / CUTS[-1], 104)], MINT, 3)
    f.text(540, 193, title, 58, INK, 0)
    f.text(540, 277, subtitle, 36, DIM, 5)


def atom_row(f, w, y, show=True, highlight=False):
    row, col = ROWS[w], COLORS[w]
    f.text(88, y, "AB"[w], 42, col, 0)
    f.path([(161, y), (996, y)], TRACK, 2)
    for j in range(-1, 14):
        x = 230 + 57 * j
        if j in [0, 12]:
            f.path([(x - 28, y - 36), (x - 28, y + 36)], DIM, 1)
        occupied = j % 12 in row
        inside = 0 <= j < 12
        active = occupied and (not highlight or j in MINOR)
        c = col if inside else tint(col, BG, 0.64)
        f.dot(x, y, 17 if occupied else 5, c if active else TRACK)
        if occupied and highlight and inside:
            f.dot(x, y, 17, col, 2)
        if inside and show:
            f.text(x, y + 53, str(j), 23, DIM, 5)


def peaks(f, x, y, col, w, s):
    powers = intensities(ROWS[w])
    f.path([(x - 202, y), (x + 202, y)], TRACK, 2)
    for k, (a, b) in enumerate(powers[1:], 1):
        u = x + (k - 6) * 36
        v = y - 33 * a * ease((s - 0.045 * k) / 0.5)
        f.path([(u, y), (u, v)], col, 9)
        if s > 1.2:
            f.text(u, v - 26, str(a), 23, col, 2)
    f.text(x, y + 49, "Model " + "AB"[w], 29, col, 2)


def diagram(f, w, edges=(), highlight=(), chord=False):
    x = 284 + 512 * w
    y = 548
    r = 157
    col = COLORS[w]
    f.dot(x, y, r, TRACK, 2)
    selected = set(highlight)
    for k in edges:
        a, b = pairs(ROWS[w])[k]
        selected.update([a, b])
        f.path(
            [point(x, y, r, a), point(x, y, r, b)],
            EDGE_COLORS.get(k, col) if not chord else col,
            6,
        )
    for k in range(12):
        inside = k in ROWS[w]
        target = k in selected
        f.dot(
            *point(x, y, r, k),
            13 if inside else 5,
            col if target else INK if inside else TRACK,
        )
        if target:
            f.dot(*point(x, y, r, k), 20, col, 2)
        note(
            f, *point(x, y, 202, k), k, col if target else INK if inside else "#74909B"
        )


def motion(i, s, f):
    if i == 0:
        heading(
            f,
            i,
            s,
            "Which row made these peaks?",
            "Four identical atoms repeat every 12 sites.",
        )
        for w in range(2):
            atom_row(f, w, 380 + 123 * w)
            peaks(f, 282 + w * 516, 831, COLORS[w], w, s - 0.45 * w)
        f.text(540, 622, "Simulated X-ray intensities at orders 1 to 11", 28, DIM, 5)
        if s >= 2.15:
            f.text(540, 988, "Both fit every peak.", 54, SUN, -1)
    elif i == 1:
        heading(
            f,
            i,
            s,
            "The detector misses a sign.",
            "At peak 6, one wave rises as the other falls.",
        )
        for w in range(2):
            col = COLORS[w]
            y = 446 + 230 * w
            z = amplitudes(ROWS[w])[6]
            f.text(83, y, "AB"[w], 39, col, 0)
            f.path([(154, y), (760, y)], TRACK, 2)
            f.path(
                [
                    (
                        154 + 2 * j,
                        y
                        - 40
                        * (
                            z.real * cos(tau * (j / 103 - s * 0.51))
                            - z.imag * sin(tau * (j / 103 - s * 0.51))
                        ),
                    )
                    for j in range(304)
                ],
                col,
                5,
            )
            f.text(898, y - 22, "4", 62, col, 0)
            f.text(898, y + 35, "intensity", 27, DIM)
        f.text(540, 846, "Their amplitudes are +2 and −2.", 41, INK, 2)
        f.text(540, 945, "The detector sees the square. Both give 4.", 40, SUN, 2)
    elif i == 2:
        heading(
            f,
            i,
            s,
            "You can hear the difference.",
            "Assign each site a piano key, starting at C.",
        )
        for w in range(2):
            t = s - 3 * w
            active = (
                ()
                if not 0.1 <= t < 2.88
                else ROWS[w]
                if t >= 1.45
                else (ROWS[w][min(3, int((t - 0.1) / 0.32))],)
            )
            diagram(f, w, highlight=active)
            keys(f, 284 + 512 * w, 803, active, COLORS[w])
            f.text(284 + 512 * w, 1006, ("Chord A", "Chord B")[w], 36, COLORS[w], 0)
    elif i == 3:
        heading(
            f,
            i,
            s,
            "Why do all the peaks match?",
            "Each pair’s effect depends on its spacing.",
        )
        k = int(s) + 1
        for w, x in enumerate((284, 796)):
            diagram(f, w, [k], chord=True)
            a, b = pairs(ROWS[w])[k]
            if b - a > 6:
                a, b = b, a
            f.path([point(x, 548, 130, a + j * k / 48) for j in range(49)], SUN, 4)
            for j in range(1, 7):
                u = x + (j - 3.5) * 61
                f.dot(u, 828, 24, COLORS[w] if j <= k else TRACK)
                f.text(u, 828, str(j), 27, BG, 0)
        f.text(540, 927, "Count the shorter way around.", 36, INK)
        f.text(540, 993, "Each gap from 1 to 6 occurs once in both rows.", 34, SUN)
    elif i == 4:
        heading(
            f,
            i,
            s,
            "Follow the three colored lines.",
            "The gaps alone can’t tell us which notes go together.",
        )
        edges = (3, 4, 5)[: min(3, 1 + int(s / 0.97))]
        for w in range(2):
            diagram(f, w, edges)
        for k in (3, 4, 5):
            x = 540 + (k - 4) * 246
            f.path(
                [(x - 87, 833), (x - 26, 833)],
                EDGE_COLORS[k] if k in edges else TRACK,
                6,
            )
            f.text(x - 10, 833, str(k) + " steps", 30, INK, 2, "lm")
        if s > 2.15:
            f.text(284, 966, "A uses four notes.", 39, CORAL, 0)
            f.text(796, 966, "B uses just three.", 39, MINT, 0)
    elif i == 5:
        heading(
            f,
            i,
            s,
            "Those three notes are C minor.",
            "Play C, E-flat and G. Only chord B contains all three.",
        )
        for w in range(2):
            active = MINOR[: min(3, int(2 * s) + 1)] if w else ()
            diagram(f, w, (3, 4, 5) if w and s >= 1 else (), active)
            keys(f, 284 + 512 * w, 796, active, COLORS[w])
        f.text(
            540,
            1014,
            "Z-related chords   /   Adrian Childs, Music Theory Online (2006)",
            25,
            DIM,
            5,
        )
    elif i == 6:
        heading(
            f,
            i,
            s,
            "Back to the crystal.",
            "We checked all 495 ways to fill four of the 12 sites.",
        )
        labels = [
            ("495", "possible rows"),
            ("48", "fit the X-ray data"),
            ("2", "if we group shifts and mirror images"),
            ("1", "if another test confirms the triangle"),
        ]
        for j, (num, label) in enumerate(labels):
            if s < 1.32 * j:
                continue
            y = 417 + j * 130
            c = MINT if j == 3 else INK
            f.text(244, y, num, 66, c, 0, "rm")
            f.text(294, y, label, 35, c, 2, "lm")
        if s >= 4:
            atom_row(f, 1, 971, False, True)
    elif i == 7:
        heading(
            f,
            i,
            s,
            "Here’s how to test the software.",
            "Give a program just the peak intensities.",
        )
        atom_row(f, 0, 407)
        atom_row(f, 1, 550)
        if s > 0.65:
            f.text(540, 718, "If it says only A can fit,", 49, INK, 2)
            f.text(540, 790, "we already know it’s wrong.", 49, INK, 2)
        f.text(540, 959, "Even perfect peak heights fit both rows.", 40, SUN, 2)
    elif i == 8:
        heading(
            f,
            i,
            s,
            "Millions of rows can fit.",
            "For a larger example we picked two shapes to count.",
        )
        for i2, points in enumerate(
            ((0, 606441260, 1414893430), (0, 615742933, 1414478785))
        ):
            x = 284 + 512 * i2
            col = COLORS[i2]
            f.dot(x, 554, 169, TRACK, 3)
            pts = [point(x, 554, 169, j, 2080136521) for j in points]
            f.path(pts + [pts[0]], col, 4)
            for pt in pts:
                f.dot(*pt, 14, col)
            f.text(x, 785, "Shape " + str(i2 + 1), 37, col, 0)
        f.text(540, 895, "Count each matching group of three once.", 38, INK)
        f.text(540, 963, "Shifts and mirror images count too.", 36, DIM, 5)
    else:
        heading(
            f,
            i,
            s,
            "The first count left ties.",
            "1,120,985 pairs of rows still looked alike.",
        )
        im = scatter().resize(f.point(895, 287), Image.Resampling.LANCZOS)
        width = int(im.width * ease(s / 2.0))
        if width:
            f.im.paste(im.crop((0, 0, width, im.height)), f.point(92, 332))
        f.text(
            540,
            667,
            "One dot per pair of counts    /    8,192 examples shown",
            27,
            DIM,
            5,
        )
        f.text(540, 795, "4,194,304", 112, SUN, 0)
        f.text(540, 882, "arrangements with identical pair distances", 38, INK)
        if s > 1.8:
            f.text(540, 998, "The second count separated every pair.", 45, MINT, 0)


def draw(i, s, side=2160):
    f = Frame(side)
    motion(i, s, f)
    return f.im.resize((SIZE, SIZE), Image.Resampling.LANCZOS) if side != SIZE else f.im


def music():
    for i in range(6):
        yield 2 * i, (36, 36, 32, 36, 43, 43)[i], 1.7, 0.33
        for j, k in enumerate((60, 67, 75, 79)):
            yield 2 * i + 0.26 * j, k, 0.53, 0.16
    for t, key, gate, v in events():
        if t < 24:
            yield t + 12, key, gate, v
        elif t >= 32:
            yield t + 4, key, gate, v


def soundtrack():
    return score(events=music, drums=lambda: (), length=64, beat_start=36)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    folder = parser.parse_args().directory
    print(reconstruct(), flush=True)
    render(folder, draw=draw, score=soundtrack, cuts=CUTS, source=__file__)
    draw(0, 4).save(folder / "poster.png")

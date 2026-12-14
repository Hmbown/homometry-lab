"""Two chords to four million circles. Original sound and data animation."""

import argparse
from functools import cache
from itertools import combinations
from math import cos, sin, tau
from pathlib import Path

import numpy as np
from PIL import Image, ImageFont

from src.pell_film import (
    BG,
    INK,
    DIM,
    TRACK,
    MINT,
    SUN,
    CORAL,
    Frame,
    RATE,
    SIZE,
    SETS,
    N,
    cloud,
    ease,
    matches,
    render,
)

CUTS = (0, 6, 12, 18, 24, 32, 37, 42, 47, 52, 60)
CHORDS = ((0, 1, 4, 6), (0, 1, 3, 7))
MINOR = (0, 3, 7)
NAMES = "C D♭ D E♭ E F G♭ G A♭ A B♭ B".split()
# The two sounds are built in the same octave. Only the pitch sets differ.
COLORS = (CORAL, MINT)


def pairs(chord):
    return {min(b - a, 12 - b + a): (a, b) for a, b in combinations(chord, 2)}


def point(x, y, r, k, n=12):
    return x + r * sin(tau * k / n), y - r * cos(tau * k / n)


def keys(f, x, y, active, col):
    """An octave of correctly placed white and black piano keys."""
    left = x - 196
    for black, notes in [(False, (0, 2, 4, 5, 7, 9, 11)), (True, (1, 3, 6, 8, 10))]:
        for j, k in enumerate(notes):
            start = left + 56 * j if not black else left + 56 * (j + 1 + (j >= 2)) - 17
            w, h = (34, 91) if black else (53, 150)
            fill = col if k in active else BG if black else "#BBCAD0"
            f.pen.rounded_rectangle(
                (f.point(start, y), f.point(start + w, y + h)),
                radius=round(5 * f.scale),
                fill=fill,
                outline=BG,
                width=round(2 * f.scale),
            )
            if k in active:
                f.dot(start + w / 2, y + h - 17, 5, BG)


@cache
def flat(size):
    return ImageFont.truetype("/System/Library/Fonts/Apple Symbols.ttf", size)


def note(f, x, y, k, col):
    name = NAMES[k]
    shift = 8 if len(name) > 1 else 0
    f.text(x - shift, y, name[0], 32, col, 2)
    if shift:
        f.pen.text(
            f.point(x + 14, y - 2),
            "♭",
            fill=col,
            font=flat(round(39 * f.scale)),
            anchor="mm",
        )


def pitch_wheel(f, x, y, w, active=(), show_all=False, glow=0):
    col = COLORS[w]
    chord = CHORDS[w]
    r = 156
    f.dot(x, y, r, TRACK, 2)

    def xy(k):
        return point(x, y, r, k)

    for i, j in combinations(chord, 2):
        if (i in active and j in active) or show_all:
            f.path([xy(i), xy(j)], col, 4)
    for k in range(12):
        c = (
            col
            if k in active or show_all and k in chord
            else INK
            if k in chord
            else TRACK
        )
        f.dot(*xy(k), 12 if k in chord else 5, c)
        if k in active:
            f.dot(*xy(k), 18 + 7 * glow, col, 2)
        note(f, *point(x, y, r + 41, k), k, c if k in chord else "#74909B")


def header(f, i, t, kicker, title, sub):
    f.text(54, 62, "H O M O M E T R Y", 25, MINT, 0, "lm")
    f.text(1026, 62, kicker, 25, DIM, 2, "rm")
    f.path([(54, 101), (1026, 101)], TRACK, 2)
    f.path([(54, 101), (54 + 972 * (CUTS[i] + t) / CUTS[-1], 101)], MINT, 3)
    f.text(540, 176, title, 63, INK, 0)
    f.text(540, 250, sub, 36, DIM, 5)


def chord_frame(f, i, s):
    if i == 0:
        header(
            f,
            i,
            s,
            "01    /    SOUND ON",
            "One chord hides C minor.",
            "Listen to chord A, then chord B.",
        )
        for w, x in enumerate((284, 796)):
            elapsed = s - 3 * w
            sounded = 0.1 <= elapsed < 2.88
            chord = CHORDS[w]
            k = max(0, min(3, int((elapsed - 0.1) / 0.32)))
            active = (
                (chord[k],) if sounded and elapsed < 1.45 else chord if sounded else ()
            )
            pitch_wheel(f, x, 524, w, active, glow=1 - ease((elapsed - 1.45) / 0.7))
            keys(f, x, 796, active, COLORS[w])
            f.text(
                x,
                1008,
                ("A", "B")[w] + ("    •    Playing" if sounded else ""),
                34,
                COLORS[w],
                0,
            )
    elif i in (1, 2):
        if i == 1:
            header(
                f,
                i,
                s,
                "02    /    THE EAR",
                "Measure each pair.",
                "Count semitone steps the shorter way around.",
            )
        else:
            header(
                f,
                i,
                s,
                "03    /    THE MATCH",
                "All six distances match.",
                "Each chord has one pair at each distance.",
            )
        k = int(s) + 1
        for w, x in enumerate((284, 796)):
            pair = pairs(CHORDS[w])[k]
            if i == 2:
                pitch_wheel(f, x, 529, w, show_all=True)
                if int(s / 1.5) % 2 == w:
                    f.dot(x, 812, 39, COLORS[w], 3)
            else:
                pitch_wheel(f, x, 529, w, pair, glow=1 - s % 1)
            a, b = pair
            if (b - a) > 6:
                a, b = b, a
            if i == 1:
                f.path([point(x, 529, 132, a + j * k / 48) for j in range(49)], SUN, 5)
            f.text(x, 812, "AB"[w], 36, COLORS[w], 0)
            for j in range(1, 7):
                tx = x + 62 * (j - 3.5)
                c = COLORS[w] if j <= k or i == 2 else TRACK
                f.dot(tx, 894, 24, c)
                f.text(tx, 894, str(j), 28, BG, 0)
        if i == 1:
            f.text(
                540,
                992,
                f"{k} semitone" + ("s" if k != 1 else "") + " in both chords",
                39,
                SUN,
                2,
            )
        else:
            f.text(540, 978, "Musicians call these chords Z-related.", 38, SUN, 2)
            f.text(
                540,
                1032,
                "Classic example    /    Adrian Childs, Music Theory Online (2006)",
                22,
                DIM,
                5,
            )
    else:
        header(
            f,
            i,
            s,
            "04    /    THE REVEAL",
            "Only B has C minor.",
            "Three notes reveal what every pair missed.",
        )
        for w, x in enumerate((284, 796)):
            active = MINOR[: min(3, int(2 * s) + 1)] if w else ()
            pitch_wheel(f, x, 505, w, active, glow=(1 - s % 1) * 0.5)
            keys(f, x, 800, active, COLORS[w])
        f.text(284, 993, "A    /    No match", 33, CORAL, 2)
        f.text(796, 993, "B    /    C minor", 33, MINT, 0)
        f.text(284, 522, "A", 45, CORAL, 0)
        for j, k in enumerate(MINOR):
            note(f, 721 + 75 * j, 755, k, MINT)


def rhythm_frame(f, i, s):
    if i == 4:
        header(
            f,
            i,
            s,
            "05    /    RHYTHM",
            "Turn the clock into a beat.",
            "Each loop has 17 hits in 47 slots.",
        )
        for w, x in enumerate((284, 796)):
            phase = s - 4 * w
            on = 0 <= phase < 4
            col = COLORS[w]
            f.ring(x, 554, 205, w, col if on else DIM)
            if on:
                pos = N * phase / 4
                f.path([(x, 554), point(x, 554, 245, pos, N)], col, 3)
                f.dot(x, 554, 7, col)
                for j in SETS[w]:
                    u = pos - j
                    if 0 <= u < 1.8:
                        f.dot(*point(x, 554, 205, j, N), 14 + u * 8, col, 3)
            f.text(x, 854, "Loop " + "AB"[w], 43, col if on else DIM, 0)
        f.text(540, 974, "Different rhythms. Same pair distances.", 39, INK)
    elif i == 5:
        header(
            f,
            i,
            s,
            "06    /    THE PUZZLE",
            "Four loops. One fingerprint.",
            "Each loop has the same 136 pair distances.",
        )
        k = min(23, int(s * 5.6) + 1)
        for w in range(4):
            x = 168 + 248 * w
            f.ring(x, 478, 103, w, pair=k, feature=MINT)
            f.text(x, 649, "ABCD"[w], 40, MINT, 0)
        f.text(540, 806, "Pairs leave all four possible.", 46, INK, 0)
        f.text(540, 923, "Now count groups of three.", 50, SUN, -1)
    else:
        if i == 6:
            header(
                f,
                i,
                s,
                "07    /    FIRST COUNT",
                "Two steps. Two more.",
                "Count each matching group of three hits.",
            )
        elif i == 7:
            header(
                f,
                i,
                s,
                "08    /    SECOND COUNT",
                "Seven steps. Seven more.",
                "A match can wrap around the end of the loop.",
            )
        else:
            header(
                f,
                i,
                s,
                "09    /    THE ANSWER",
                "Four unique answers.",
                "The two counts together identify every loop.",
            )
        if i < 8:
            step = 2 if i == 6 else 7
            for w in range(4):
                x = 168 + 248 * w
                hits = matches(SETS[w], step)
                show = min(len(hits), int(s * 1.5))
                f.ring(
                    x, 479, 103, w, hits=hits[:show], feature=SUN if i == 7 else MINT
                )
                f.text(x, 645, "ABCD"[w], 40, INK, 0)
                f.text(
                    x,
                    763,
                    str(show) if s >= 0.67 else "·",
                    76,
                    SUN if i == 7 else MINT,
                    0,
                )
            for j in range(2 * step + 1):
                x = 540 + (j - step) * 42
                if j < 2 * step:
                    f.path([(x, 935), (x + 42, 935)], TRACK, 3)
                f.dot(
                    x,
                    935,
                    14 if j % step == 0 else 4,
                    (MINT if i == 6 else SUN) if j % step == 0 else DIM,
                )
            f.text(540, 1004, f"{step} steps    +    {step} steps", 31, DIM)
        else:
            f.text(637, 352, "2 steps", 32, MINT, 0)
            f.text(898, 352, "7 steps", 32, SUN, 0)
            for w, dots in enumerate(SETS):
                y = 450 + 153 * w
                f.ring(172, y, 53, w)
                f.text(316, y, "Loop " + "ABCD"[w], 36, INK)
                for x, step, color in [(637, 2, MINT), (898, 7, SUN)]:
                    f.text(x, y, str(len(matches(dots, step))), 58, color, 0)
                if w < 3:
                    f.path([(95, y + 76), (988, y + 76)], TRACK, 1)
                if w == min(3, int(s / 0.98)) and s < 4:
                    f.path([(60, y - 37), (60, y + 37)], MINT, 5)


@cache
def scatter():
    im = Image.new("RGB", (1790, 575), BG)
    f = Frame(2160)
    f.im = im
    from PIL import ImageDraw

    f.pen = ImageDraw.Draw(im)
    for x, y in cloud():
        f.dot(5 + 884 * x, 282 - 277 * y, 2.6, MINT)
    return im


def finale(f, s):
    header(
        f,
        9,
        s,
        "10    /    OUR COMPUTATION",
        "Then we scaled it up.",
        "We chose two new shapes for a larger Pell family.",
    )
    plot = scatter()
    w, h = f.point(895, 287)
    plot = plot.resize((w, h), Image.Resampling.LANCZOS)
    show = int(w * ease(s / 2.4))
    if show:
        f.im.paste(plot.crop((0, 0, show, h)), f.point(92, 321))
    f.text(540, 663, "One dot per arrangement    /    8,192 shown", 28, DIM, 5)
    f.text(540, 776, "4,194,304", 119, SUN, 0)
    f.text(540, 875, "arrangements with identical pair distances", 38, INK, 2)
    if s >= 2.5:
        f.text(540, 990, "Two counts. Zero ties.", 59, MINT, 0)


def draw(i, s, side=2160):
    f = Frame(side)
    if i <= 3:
        chord_frame(f, i, s)
    elif i < 9:
        rhythm_frame(f, i, s)
    else:
        finale(f, s)
    return f.im.resize((SIZE, SIZE), Image.Resampling.LANCZOS) if side != SIZE else f.im


def events():
    """Seconds, MIDI key, gate, strength. No backing notes under the chord lesson."""
    for w, notes in enumerate(CHORDS):
        for j, k in enumerate(notes):
            yield 3 * w + 0.10 + j * 0.32, 60 + k, 0.28, 0.40
            yield 3 * w + 1.45, 60 + k, 1.32, 0.28
    for ic in range(1, 7):
        for w, notes in enumerate(CHORDS):
            a, b = pairs(notes)[ic]
            if b - a > 6:
                a, b = b, a + 12
            for k in (a, b):
                yield 5 + ic + w * 0.5, 60 + k, 0.365, 0.28
    for i in range(4):
        for k in CHORDS[i % 2]:
            yield 12 + i * 1.5, 60 + k, 1.23, 0.28
    for i, k in enumerate(MINOR):
        yield 18 + i * 0.5, 60 + k, 1.9 - i * 0.5, 0.39
    for k in MINOR:
        yield 20, 60 + k, 1.6, 0.33
    for j, k in enumerate([7, 3, 0, 7]):
        yield 22 + j * 0.42, 60 + k, 0.34, 0.30
    # 24–32 seconds are left clear for the two isolated percussion patterns.
    for bar, voicing in enumerate(
        [
            (36, 55, 60, 63, 67),
            (32, 55, 60, 63, 70),
            (41, 53, 60, 63, 68),
            (43, 53, 59, 62, 67),
            (36, 55, 60, 63, 67),
            (32, 55, 60, 63, 70),
            (36, 55, 60, 63, 67),
        ]
    ):
        start = 32 + 4 * bar
        bass, *upper = voicing
        yield start, bass, 3.72, 0.45
        for i in range(6 if bar == 6 else 8):
            yield start + i * 0.5, upper[(0, 1, 2, 3, 1, 2, 3, 2)[i]], 0.65, 0.2
        if bar == 6:
            for k in (48, 55, 60, 63, 67, 72):
                yield 58, k, 1.4, 0.14
    for start, interval in [(37, 2), (42, 7)]:
        for a in [0, 2.45]:
            for j, key in enumerate((72, 75, 79)):
                yield start + a + j * interval * 4 / N, key, 0.16, 0.25
    for i in range(4):
        yield 47 + i * 0.98, (72, 75, 79, 82)[i], 0.78, 0.27
    for i, k in enumerate([72, 75, 79, 84]):
        yield 54.5 + i * 0.25, k, 0.9, 0.29


def drums():
    for w in (0, 1):
        for slot in SETS[w]:
            yield 24 + 4 * w + 4 * slot / N


def score(*, events=events, drums=drums, length=CUTS[-1], beat_start=32):
    """An original electric-piano sound with a short stereo room tail."""
    mix = np.zeros(RATE * length)
    for start, note_num, gate, velocity in events():
        f = 440 * 2 ** ((note_num - 69) / 12)
        offset = round(RATE * start)
        a = mix[offset : offset + round((gate + 0.37) * RATE)]
        t = np.arange(len(a)) / RATE
        phase = tau * t * f
        attack = 1 - np.exp(-780 * t)
        env = (
            attack
            * np.exp(-t * (1 if f > 190 else 0.62))
            * np.exp(-20 * np.maximum(t - gate, 0))
        )
        tine = np.exp(-10 * t)
        signal = np.sin(phase + (0.1 + 1.35 * tine) * np.sin(2.003 * phase))
        signal += 0.19 * np.sin(2 * phase + 0.08 * np.sin(phase)) + 0.07 * np.sin(
            3 * phase
        )
        signal += 0.14 * tine * np.sin(5.08 * phase) + 0.16 * np.sin(phase * 1.001)
        a += velocity * env * signal
    rng = np.random.default_rng(47)
    t = np.arange(round(0.17 * RATE)) / RATE
    knock = (
        np.sin(tau * 589 * t)
        + 0.43 * np.sin(tau * 951 * t)
        + 0.32 * rng.standard_normal(len(t))
    )
    knock *= np.exp(-45 * t) * (1 - np.exp(-3200 * t))
    for pos in drums():
        a = round(pos * RATE)
        mix[a : a + len(knock)] += 0.60 * knock
    for j in range(52):
        a = round((beat_start + j / 2) * RATE)
        if j % 2 == 0:
            mix[a : a + len(t)] += (
                0.29
                * np.sin(tau * (53 * t + 2.3 * (1 - np.exp(-58 * t))))
                * np.exp(-17 * t)
            )
        else:
            noise = np.diff(rng.standard_normal(len(t) + 1))
            mix[a : a + len(t)] += 0.062 * noise * np.exp(-39 * t)
    stereo = np.repeat(mix[:, None], 2, axis=1)
    for channel in (0, 1):
        for j in range(16):
            shift = round((0.012 + rng.uniform(0.002, 0.2)) * RATE)
            stereo[shift:, channel] += (
                rng.choice([-1, 1])
                * mix[:-shift]
                * 0.065
                * np.exp(-shift / (RATE * 0.17))
            )
    stereo = np.tanh(1.25 * stereo)
    stereo[-RATE:] *= np.linspace(1, 0, RATE)[:, None]
    return (stereo * (25700 / np.abs(stereo).max())).astype("<i2")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    directory = parser.parse_args().directory
    render(
        directory,
        score=score,
        draw=draw,
        cuts=CUTS,
        source=__file__,
    )
    draw(0, 1.65).save(directory / "poster.png")

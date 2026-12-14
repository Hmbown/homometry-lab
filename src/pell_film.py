"""Render an original, sound-optional film about the four-circle example."""

import argparse
from collections import Counter
from functools import cache
from hashlib import sha256
from itertools import combinations
from math import cos, sin, tau
from pathlib import Path
import subprocess
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from src.pell_shadows import support

FPS, SIZE, RATE = 30, 1080, 48000
CUTS = (0, 4, 10, 15, 20, 25, 30, 36, 42, 48, 53, 59, 66)
BG, INK, DIM, TRACK = "#091923", "#FFFAE8", "#A6BFCA", "#33515D"
MINT, CORAL, SUN = "#79F3D4", "#FF977D", "#FFDA76"
N = 47
SETS = [support(3, w) for w in range(4)]


def histogram(s):
    return Counter(min(y - x, N - y + x) for x, y in combinations(s, 2))


def matches(s, jump):
    return [
        (x, (x + jump) % N, (x + 2 * jump) % N)
        for x in s
        if (x + jump) % N in s and (x + 2 * jump) % N in s
    ]


def ease(t):
    t = min(1, max(0, t))
    return t * t * (3 - 2 * t)


def mix(a, b, f):
    return a + (b - a) * f


def tint(a, b, f):
    return tuple(
        round(mix(int(a[i : i + 2], 16), int(b[i : i + 2], 16), f)) for i in (1, 3, 5)
    )


@cache
def face(size, weight):
    if weight == -1:
        return ImageFont.truetype(
            "/System/Library/Fonts/Supplemental/Georgia Italic.ttf", size
        )
    return ImageFont.truetype(
        "/System/Library/Fonts/Avenir Next.ttc", size, index=weight
    )


class Frame:
    def __init__(self, side):
        self.scale = side / SIZE
        self.im = Image.new("RGB", (side, side), BG)
        self.pen = ImageDraw.Draw(self.im)

    def point(self, x, y):
        return round(x * self.scale), round(y * self.scale)

    def text(self, x, y, txt, size, color=INK, weight=2, anchor="mm"):
        font = face(round(size * self.scale), weight)
        pos = self.point(x, y)
        box = self.pen.textbbox(pos, txt, font=font, anchor=anchor)
        if box[0] < 0 or box[2] > self.im.width:
            raise ValueError((txt, box))
        self.pen.text(pos, txt, font=font, fill=color, anchor=anchor)

    def path(self, pts, color, width=2):
        self.pen.line(
            [self.point(*p) for p in pts],
            fill=color,
            width=max(1, round(width * self.scale)),
            joint="curve",
        )

    def dot(self, x, y, r, color, stroke=0):
        self.pen.ellipse(
            (self.point(x - r, y - r), self.point(x + r, y + r)),
            fill=None if stroke else color,
            outline=color,
            width=max(1, round(stroke * self.scale)),
        )

    def ring(
        self,
        x,
        y,
        radius,
        w,
        color=INK,
        angle=0,
        hits=(),
        label=None,
        feature=MINT,
        labelsize=52,
        pair=None,
    ):
        def p(k):
            a = tau * k / N + angle
            return x + radius * sin(a), y - radius * cos(a)

        self.dot(x, y, radius, TRACK, 2)
        selected = set()
        if pair:
            for k in SETS[w]:
                j = (k + pair) % N
                if j in SETS[w]:
                    self.path([p(k), p(j)], feature, 3)
                    selected.update([k, j])
        for hit in hits:
            self.path([p(k) for k in (*hit, hit[0])], feature, 4)
            selected.update(hit)
        r = radius * 0.052
        for i in range(N):
            if i in selected:
                self.dot(*p(i), r * 1.37, feature)
            elif i in SETS[w]:
                self.dot(*p(i), r, color)
            else:
                self.dot(*p(i), max(1.6, r * 0.33), TRACK)
        if label:
            self.text(x, y, label, labelsize, color, 0)

    def head(self, num, tag, title, sub, t):
        self.text(55, 63, "H O M O M E T R Y", 24, MINT, 0, "lm")
        self.text(1025, 63, f"{num:02}   /   {tag}", 24, DIM, 2, "rm")
        self.path([(55, 103), (1025, 103)], TRACK)
        self.path([(55, 103), (55 + 970 * t / CUTS[-1], 103)], MINT, 3)
        self.text(540, 181, title, 66, INK, 0)
        self.text(540, 260, sub, 36, DIM, 5)


@cache
def cloud():
    """Every 512th S23 word, mapped by its two exact counts."""
    from src.pell_panels import PellPanels
    import json

    path = (
        Path(__file__).resolve().parents[1] / "results/2026-12-12-scaling/panels.json"
    )
    data = json.loads(path.read_text())["S23"]
    panel = PellPanels(23)
    pts = np.array(
        [panel.column(a, b - a, data["n"])[::512].copy() for _, a, b in data["offsets"]]
    )
    return (
        (pts - pts.min(axis=1, keepdims=True)) / np.ptp(pts, axis=1, keepdims=True)
    ).T


def draw(scene, s, side=2160):
    f = Frame(side)
    t = CUTS[scene] + s
    titles = [
        (
            "THE PUZZLE",
            "I picked one of these.",
            "Each circle has 17 dots in 47 spots.",
        ),
        (
            "THE TRICK",
            "All 136 distances match.",
            "Same distance counts. We call this homometry.",
        ),
        (
            "THE TOOL",
            "Count three dots at a time.",
            "Slide a shape around the circle. Count every fit.",
        ),
        ("FIRST CLUE", "Two steps, then two more.", "My circle has exactly one match."),
        (
            "SECOND CLUE",
            "Seven steps, then seven.",
            "My circle has exactly three matches.",
        ),
        ("THE REVEAL", "Only C fits both clues.", "One short match. Three long ones."),
        (
            "THE SCALE",
            "How far does this go?",
            "We tested two new shapes on a larger Pell family.",
        ),
        (
            "THE PROOF",
            "On a line, two are enough.",
            "We proved it for every size of this Pell family.",
        ),
        (
            "THE JOIN",
            "What if the ends meet?",
            "C gains a match across the join for the first shape.",
        ),
        (
            "THE TIE",
            "The line clues now tie.",
            "C and D end up with the same two answers.",
        ),
        (
            "THE FIX",
            "Choose a missing distance.",
            "On these rows, no two dots are 41 steps apart.",
        ),
        (
            "THE OPEN QUESTION",
            "Two new shapes work.",
            "Their gaps are 1 then 5, and 1 then 29.",
        ),
    ]
    f.head(scene + 1, *titles[scene], t)
    if scene == 0:
        for w in range(4):
            x, y = 303 + 474 * (w % 2), 472 + 376 * (w // 2)
            f.ring(
                x,
                y,
                142,
                w,
                label="ABCD"[w],
                angle=-0.36 * (1 - ease((s - 0.12 * w) / 1.7)),
            )
    elif scene == 1:
        j = min(23, 1 + int(s * 4.8))
        for w in range(4):
            x = 171 + 246 * w
            f.ring(x, 470, 99, w, feature=MINT, pair=j)
            f.text(x, 620, "ABCD"[w], 34)
        hist = histogram(SETS[0])
        for i in range(1, 24):
            x = 540 + 39 * (i - 12)
            h = hist[i] * 21 * ease((s - 0.03 * i) / 0.55)
            f.path(
                [(x, 902), (x, 902 - h)],
                SUN if i == j else MINT if i < j else TRACK,
                22,
            )
        f.text(
            540, 989, f"Distance {j}    /    {hist[j]} pairs on every circle", 35, SUN
        )
    elif scene == 2:
        # The ABCD game uses the same three-hole template in both orientations.
        hit = matches(SETS[1], 2)[0]
        start = hit[0] - 24 + 24 * ease(s / 3.5)
        f.ring(540, 613, 249, 1)

        def p(a):
            return 540 + 249 * sin(a * tau / N), 613 - 249 * cos(a * tau / N)

        f.path([p(start + i) for i in (0, 2, 4)], SUN, 5)
        for i in (0, 2, 4):
            f.dot(*p(start + i), 23, SUN, 5)
        f.text(540, 615, "1 match" if s >= 3.5 else "3 holes", 48, SUN)
        f.text(540, 975, "Count each group of three once.", 37, INK, 5)
    elif scene in [3, 4]:
        second = scene == 4
        hue = SUN if second else MINT
        target = 3 if second else 1
        for w in range(4):
            x, y = 303 + 474 * (w % 2), 436 + 366 * (w // 2)
            hits = matches(SETS[w], 7 if second else 2)
            reveal = min(target, int(max(0, s - 0.25) * target / 2.3))
            tagged = hits[:reveal]
            valid = len(hits) == target
            active = not second or w in (1, 2)
            fade = 0 if active else 0.62
            if not valid:
                fade = max(fade, 0.75 * ease((s - 2.65) / 0.55))
            color = tint(INK, BG, fade)
            f.ring(
                x,
                y,
                115,
                w,
                color,
                hits=tagged,
                feature=tint(hue, BG, fade),
                label="ABCD"[w],
                labelsize=39,
            )
            val = str(len(tagged)) if reveal else "·"
            name = (
                val + (" match" if val == "1" else " matches")
                if reveal
                else "Counting…"
            )
            f.text(x, y + 162, name, 33, tint(hue, BG, fade))
        f.text(
            540,
            1016,
            ("Only C remains." if second else "B and C are still possible.")
            if s >= 3
            else ("B or C?" if second else "Which circles fit?"),
            34,
            hue,
        )
    elif scene == 5:
        group = matches(SETS[2], 2 if s < 1.55 else 7)
        idx = 0 if s < 1.55 else min(2, int((s - 1.55) / 1.04))
        f.ring(
            540,
            594,
            251,
            2,
            hits=[group[idx]],
            feature=MINT if s < 1.55 else SUN,
            label="C",
            labelsize=90,
        )
        f.text(310, 947, "2 steps   ×   1", 43, MINT)
        f.text(770, 947, "7 steps   ×   3", 43, SUN)
    elif scene == 6:
        q = ease(s / 2.85)
        xy = cloud()
        pts = xy[: max(1, int(len(xy) * q))]
        for x, y in pts:
            f.dot(130 + 820 * x, 630 - 311 * y, 2.3, MINT)
        f.text(540, 683, "Sample of 8,192 answer pairs", 26, DIM, 5)
        count = round(4_194_304**q)
        f.text(540, 778, f"{count:,}", 111, SUN, 0)
        f.text(540, 875, "arrangements with identical pair distances", 38)
        if s > 3:
            f.text(540, 980, "Every pair of answers was unique.", 41, MINT, 0)
    elif scene == 9:
        for w, x, col in [(2, 300, MINT), (3, 780, SUN)]:
            f.ring(
                x, 447, 131, w, col, label="CD"[w - 2], angle=0.22 * (1 - ease(s / 2))
            )
            f.text(x, 651, ["0  &  2", "1  &  3"][w - 2], 44, DIM, 2)
            f.text(x, 734, "1  &  5", 53, col, 0)
        f.text(540, 651, "LINE", 24, DIM, 0)
        f.text(540, 734, "CIRCLE", 24, DIM, 0)
        f.path([(75, 807), (1005, 807)], TRACK)
        f.text(540, 901, "Can we pick shapes that never", 44, INK, 0)
        f.text(540, 968, "gain an extra match?", 48, MINT, -1)
    elif scene == 10:
        # 0,5,6 in C. The long closing arc has to include the seam.
        x, y, r = 540, 564, 227

        def arc(k):
            return x + r * sin(k * tau / N), y - r * cos(k * tau / N)

        f.ring(x, y, r, 2, hits=[(0, 5, 6)], feature=SUN)
        stop = 6 + 41 * ease(s / 2.4)
        f.path([arc(mix(6, stop, j / 180)) for j in range(181)], MINT, 5)
        f.text(x, y - 13, "41", 85, MINT, 0)
        f.text(x, y + 58, "steps", 32, INK)
        f.text(540, 888, "So the 41-step gap must cross the join.", 40, INK, 2)
        f.text(540, 965, "The other two gaps stay on the line.", 38, MINT, 2)
    elif scene == 11:
        from src.pell_join import PAIRS, bits, line
        from src.pell_shadows import lengths

        for w in range(4):
            x = 171 + 246 * w
            f.ring(x, 445, 100, w, label="ABCD"[w], labelsize=41)
            a, b = [line(bits(lengths(3), w), *g) for g in PAIRS[3]]
            if s > 0.22 * w:
                f.text(x, 620, f"{a}  &  {b}", 47, SUN, 0)
        f.path([(55, 706), (1025, 706)], TRACK)
        f.text(
            540, 792, "Different pairs passed this test through layer 14.", 36, DIM, 5
        )
        f.text(540, 906, "Will two counts always work", 50, INK, 0)
        f.text(540, 985, "on these circles?", 55, MINT, -1)
    else:
        # Bend a uniformly spaced segment of a 47-position circle.
        bend = ease(s / 2.25) if scene == 8 else 0
        angle = tau * bend
        step = mix(20, 33, bend)

        def p(k):
            z = (k - 23) * angle / N
            if not angle:
                return 540 + (k - 23) * step, 573
            r = N * step / angle
            return 540 + sin(z) * r, 573 + (cos(z) - 1) * r + 102 * bend

        # Keep the final orbit centered vertically.
        offset = (
            0
            if not angle
            else N * step / angle * (1 - cos(23 * angle / N)) * 0.5 - 102 * bend
        )
        pts = [(p(i)[0], p(i)[1] + offset) for i in range(N)]
        f.path(pts + ([pts[0]] if bend == 1 else []), TRACK, 3)
        if scene == 7:
            for row, (g1, g2) in enumerate([(2, 8), (9, 15)]):
                y = 382 + row * 368
                x = 540 - 10 * (g1 + g2) + 65 * sin(0.85 * s + row)
                f.path([(x, y), (x + 20 * (g1 + g2), y)], MINT, 4)
                for j in [0, g1, g1 + g2]:
                    f.dot(x + 20 * j, y, 12, MINT)
            f.text(540, 914, "Here are the two line shapes for C and D.", 37)
            f.text(540, 986, "The gaps are 2 then 8, and 9 then 15.", 31, DIM, 5)
        if scene == 8 and s > 2.25:
            hit = (42, 3, 5)
            f.path([pts[i] for i in (*hit, hit[0])], SUN, 5)
            for i in hit:
                f.dot(*pts[i], 19, SUN, 4)
        for i, pt in enumerate(pts):
            f.dot(
                *pt, 9 + 3 * bend if i in SETS[2] else 3, INK if i in SETS[2] else TRACK
            )
        if scene == 8:
            f.text(540, 929, "Across the join", 41, SUN, 0)
            f.text(540, 997, "8 steps, then 2. The flipped shape counts.", 35)
    return f.im.resize((SIZE, SIZE), Image.Resampling.LANCZOS) if side != SIZE else f.im


def score():
    """Original plucked tones, with one note for each occupied position."""
    audio = np.zeros(RATE * CUTS[-1])

    def hit(time, note, level, length):
        start = round(RATE * time)
        data = audio[start : start + round(RATE * length)]
        t = np.arange(len(data)) / RATE
        phase = 440 * 2 ** ((note - 69) / 12) * tau * t
        env = (1 - np.exp(-t * 240)) * np.exp(-5 * t / length)
        env *= np.minimum(1, (len(data) / RATE - t) * 80)
        data += (
            level
            * env
            * (
                np.sin(phase)
                + 0.28 * np.sin(2.003 * phase)
                + 0.1 * np.sin(3.98 * phase)
            )
        )

    for i in range(33):
        bass = (38, 34, 41, 36)[i % 4] if i < 32 else 38
        hit(i * 2, bass, 0.29, 2.7)
        for j, note in enumerate((bass + 12, bass + 19, bass + 26)):
            hit(i * 2 + 0.07 * j, note, 0.12, 2.9)
    for j, bar in enumerate(range(0, 64, 4)):
        dots = SETS[j % 4] if bar < 16 else SETS[2]
        for i in dots:
            hit(bar + i * 4 / N, (62, 65, 67, 69, 72, 74)[(i + j) % 6], 0.07, 1.15)
    for t in (4, 10, 15, 20, 25, 30, 33, 36, 42, 44.25, 48, 53, 55.4, 59, 64):
        for j in range(3):
            hit(t + j * 0.14, (74, 81, 86)[j], 0.17, 1.6)
    stereo = np.stack([audio.copy(), audio.copy()], axis=1)
    for j, delay in enumerate((0.23, 0.36)):
        k = round(RATE * delay)
        stereo[k:, j] += 0.18 * audio[:-k]
    stereo[-RATE:] *= np.linspace(1, 0, RATE)[:, None]
    return (stereo * (26000 / np.abs(stereo).max())).astype("<i2")


def render(folder, *, draw=draw, score=score, cuts=CUTS, source=__file__):
    folder.mkdir(parents=True, exist_ok=True)
    stamp = sha256(Path(__file__).read_bytes() + Path(source).read_bytes()).hexdigest()[
        :12
    ]
    base = ["ffmpeg", "-loglevel", "error", "-y"]
    with wave.open(str(folder / "score.wav"), "wb") as out:
        out.setparams((2, 2, RATE, 0, "NONE", "NONE"))
        out.writeframes(score().tobytes())
    clips = []
    for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
        path = folder / f"scene-{stamp}-{i}.mp4"
        clips.append(f"file '{path.name}'")
        if path.exists():
            continue
        print(f"Rendering {i + 1}/{len(cuts) - 1}", flush=True)
        tmp = path.with_suffix(".part.mp4")
        with subprocess.Popen(
            base
            + [
                "-f",
                "rawvideo",
                "-pixel_format",
                "rgb24",
                "-s",
                f"{SIZE}x{SIZE}",
                "-r",
                str(FPS),
                "-i",
                "-",
                "-pix_fmt",
                "yuv420p",
                "-c:v",
                "libx264",
                "-preset",
                "fast",
                "-crf",
                "16",
                "-threads",
                "4",
                str(tmp),
            ],
            stdin=subprocess.PIPE,
        ) as proc:
            for j in range((b - a) * FPS):
                proc.stdin.write(draw(i, j / FPS).tobytes())
            proc.stdin.close()
            if proc.wait():
                raise RuntimeError(f"Encoding scene {i}")
        tmp.replace(path)
    (folder / "clips.txt").write_text("\n".join(clips) + "\n")
    subprocess.run(
        base
        + [
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            "clips.txt",
            "-i",
            "score.wav",
            "-c:v",
            "copy",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-movflags",
            "+faststart",
            "homometry.mp4",
        ],
        cwd=folder,
        check=True,
    )
    draw(0, 3).save(folder / "poster.png")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    render(parser.parse_args().directory)

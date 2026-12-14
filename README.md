# Homometry Lab

[简体中文](README.zh.md) · [Watch the film · 4m 46s](films/homometry-en-1080.mp4) · [Watch the 22-second example](films/switch-en.mp4) · [Reproduce the results](REPRODUCE.md)

**Can you rebuild a shape from its distances?** Imagine seven dots on a ruler. I measure the distance between every pair and hand you all 21 numbers. Can you tell which of these two rows I measured?

![Two rows of seven dots. Gold arcs mark two pairs a unit apart in each row.](assets/rows.svg)

Either row works. In the top row, the gold arcs connect 4 to 5 and 15 to 16. In the bottom row, they connect 0 to 1 and 10 to 11. Both have two pairs one step apart. The same agreement holds for **every** distance, including repeats.

That's *homometry*. The list tells you how often a distance occurs. It forgets which pairs share a point.

## Try it

[Download the ZIP](https://github.com/Hmbown/homometry-lab/archive/refs/heads/main.zip), unzip it and open **[index.html](index.html)** in a browser. Everything runs locally. For just the first experiment, download that one HTML file. The language button switches between English and Simplified Chinese.

| Experiment | What to try |
| --- | --- |
| [Flip a switch](index.html) | Select a gap of 11. Watch which pair changes. Increase the row to 17 dots and try both switches. |
| [Play the chords](results/2026-12-13-pell-crystal/index.html) | Play A and B. The simulated diffraction peaks match. Listen for the C minor triad hidden inside B. |
| [Four circles](results/2026-12-13-pell-match/circles.html) | Pick a mystery circle. Count one triangle shape, then a second. Which circle survives both clues? |
| [The third arrangement](results/2026-12-12-third-arrangement/explore.html) | On a 42-position circle, find three arrangements of nine dots that share every pair distance. |
| [One of 128](results/2026-12-12-minimum-measurements/explore.html) | Start at example 42. The first answer leaves three candidates. See what the second answer changes. |

## What the experiments tell us

**Music.** Treat the twelve notes of an octave as positions on a clock. Count semitones the shorter way around. Both chords contain every interval class from one to six once. Only the second contains C, E♭ and G together. This is a [classic example in music theory](https://www.mtosmt.org/issues/mto.06.12.4/mto.06.12.4.childs.html).

**Crystal models.** Take the same positions as a repeating row of identical scatterers. At the sixth diffraction peak the waves add to +2 in one arrangement and −2 in the other. The squared magnitude is 4 either way. All the other peaks agree too. A reconstruction program can use [this exact example](src/pell_diffraction.py) as a test. Of 495 possible rows, 48 fit the simulated intensities, leaving two answers after shifts and reflections. An extra fact about three sites singles out one answer. See [Grimm and Baake on diffraction](https://arxiv.org/abs/0808.0094) and [a three-dimensional example in Figure 1b](https://doi.org/10.1039/D4FD00106K).

**Numbers.** We build larger examples by giving each layer of a pattern two orientations. A switch reverses one layer. At any fixed size, all the settings have the same distance list. The [construction](notes/2026-12-12-pell-shadows.md) explains why the layers can be reversed independently without piling two dots on one site.

With 22 switches there are **4,194,304 arrangements**. Suppose you secretly pick one. I hand you two templates, each with three holes. For each template, count the different triples of dots it fits, allowing turns and flips. Can I identify your choice from just those two integers?

| Arrangement from the film | First template | Second template |
| --- | ---: | ---: |
| 693794 | 195,814,476 | 197,793,413 |
| 1373423 | 195,814,476 | 206,671,722 |

The first template ties these two. The second separates them. Our [full computation](results/2026-12-13-pell-match/README.md) finds 1,120,985 unordered pairs tied on the first count. **The second count separates every one.**

## How far does that go?

- **Computed on a circle.** The two fixed templates identify any member of this particular 4,194,304-member family. The counts are exact integers computed from positions. Getting them from experimental data would be a separate problem.
- **Proved for the line, with in-house review.** A [computer-assisted argument](notes/2026-12-13-pell-line.md) gives a two-template rule at every depth of the standard Pell family on a line. A [size condition](notes/2026-12-13-pell-sharp.md) extends it to sufficiently large circles. [Read the review](notes/2026-12-13-pell-review.md).
- **How many counts do we need?** Two suffice for the large example. The [128-candidate experiment](results/2026-12-12-minimum-measurements/README.md) also establishes minimality within its specified measurement model.

## What if every triangle ties?

At 4:27 in the film, each circle has nine dots on an 18-step clock. Start at 0 and mark these positions.

- A has dots at `0, 1, 2, 3, 4, 6, 8, 14, 15`.
- B has dots at `0, 1, 2, 3, 5, 6, 7, 9, 13`.

![Two overlapping groups of four consecutive dots in A, one in B.](assets/fours.png)

The 36 pair distances match. So do all 84 triangles, grouped by shape and counted with repeats. You can turn a triangle over when matching it. Even knowing all 27 shape counts leaves two possible answers.

Now slide a four-site window around the clock. In A, all four sites are occupied when you start at 0 or 1. In B, only 0 works. The overlap matters. [Check the counts](src/triangle_tie.py) or [see the independent test](tests/test_triangle_tie.py).

[Verification guide](REPRODUCE.md) · [Research notes](notes/) · [Prior work](notes/2026-12-13-pell-music.md) · [Films and credits](films/README.md)

AI tools assisted with the mathematics, code, checks and presentation. The written reviews are internal. We make no claim of priority or external peer review.

# Can two counts identify the hidden arrangement?

Imagine someone picks a row of dots from our list. They tell you how
many pairs of dots are one step apart, two steps apart, and so on.
Every arrangement on the list gives exactly the same answers.

Now you can pick a shape made of **three** dots and ask how many times
it occurs, including mirror images. Each answer is an exact whole number.
You choose the shapes before seeing any answers. The shapes can change
with the size of the puzzle.

**[PROVED] On a straight line, two counts always suffice for the standard
Pell list.** Each layer adds a left-or-right choice. For the two shapes
in [the proof](../../notes/2026-12-13-pell-line.md), a calculation with
the answers puts the last unknown choice in one of two ranges. The
ranges never overlap. Undo that choice and repeat with the same answers
transformed to the smaller puzzle. Once only five choices remain,
a table of 32 entries finishes the job.

**[OPEN] On the original circle, can we always do it in two?**
The circle joins the ends of the row, so some extra triples can appear.
Here is a tiny case where the rule for the line breaks.

**[COMPUTED]** At depth 3 the two shapes have consecutive gaps (2,8)
and (9,15). The first prime above the row's span of 43 is 47.

| Arrangement | On the line | Extra copies across the join | On the circle |
|---|---|---|---|
| 2 | (0, 2) | (1, 3) | (1, 5) |
| 3 | (1, 3) | (0, 2) | (1, 5) |

The join erases the distinction. A [different pair works in this puzzle](../2026-12-13-pell-match/circles.html).
Two counts are verified on the first prime circle through depth 23.
A counterexample to the general conjecture would have to rule out
**every** pair of shapes at some depth.

**[PROVED]** With enough empty space between the ends, the line rule
works on a circle too. [The cutoff proof](../../notes/2026-12-13-pell-sharp.md)
gives the exact point above which it is guaranteed, including equality.
For every depth from 6 on, shortening that circle by one position
creates a tie for these shapes.

**[PROVED]** Even on the original circle we can reuse the shapes at
several sizes. At a small enough scale, repeated copies inside the row
outweigh any extra copies across the join. Each new pair lets us read
a longer stretch of choices. [The proof](../../notes/2026-12-13-pell-multiscale.md)
bounds the number of counts by 14 + 2 ceil(log base 1.25 of the depth).
The actual schedule usually uses fewer. Both columns below give
sufficient counts, with no claim that either is minimal.

| Depth | Previous rule PA3 | New rule PL2 |
|---:|---:|---:|
| 60 | 27 | 24 |
| 100 | 41 | 26 |
| 200 | 75 | 30 |
| 500 | 175 | 34 |
| 1,000 | 341 | 38 |

**[COMPUTED]** At depth 1,000, we picked word floor(57(2^999−1)/97)
among 2^999 possibilities. The decoder recovered it from two line
counts and separately from 38 circle counts. Some readings have 384
decimal digits. The number of questions and the number of bits are
different measures. This run checks one example. The general guarantee
comes from the argument and its finite certificates.

## Replay

From the repository root with the project Python environment active, run

    export PYTHONPATH=.
    python results/2026-12-13-pell-sharp/check.py
    python -u results/2026-12-13-pell-proof/replay.py 1000 --cache /tmp/pellproof/readings
    uv run --with cypari2 --no-build python results/2026-12-13-pell-proof/order.py

Omit the optional cache for fresh counts. The depth-1,000 run took
about 138 seconds locally. [The sample](sample1000.json) records each
query as [first gap, second gap, count] in decoder order. The independent
[order check](order.py) verifies the saved [prime certificate](order1000.json)
for the 384-digit modulus D+1081 and excludes every intervening integer
by parity or a base-2 compositeness witness. The general decoder uses
SymPy nextprime. Other large sample orders have no such certificate here.

[Adversarial review](../../notes/2026-12-13-pell-review.md) ·
[Line decoder](../../src/pell_line.py) · [Circle decoder](../../src/pell_multiscale.py)

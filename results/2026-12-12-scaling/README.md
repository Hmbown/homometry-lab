# Scaling two pattern counts

**[COMPUTED]** The [repair search](../2026-12-12-pell-repair/README.md)
replaced S20–S22. The old panels remain available by appending -old.

[Mathematics](../../notes/2026-12-12-scaling.md) · [Adversarial review](../../notes/2026-12-12-scaling-review.md) · [Exact patterns, exceptions and hashes](panels.json) · [Decoder](decode.py)

**[COMPUTED]** S denotes the standard Pell construction at the smallest
prime above its diameter. L uses those supports on the integer line.
T uses a longer starting interval of size u_d+u_(d−1) at its own first
prime above the span. At depth d, bit d−1 is fixed to zero to quotient
out reflection. Each pattern counts three-element subsets up to
translation and reflection. All measurements use exact integer counts.

| Panel | Candidates | Pairs tied after two counts | Resolving extra answer |
|---|---:|---:|---|
| S2–[S23](../2026-12-13-pell-match/README.md), every depth | 2 to 4,194,304 | 0 | None |
| [S23-a, S23-b](../2026-12-12-pell-anatomy/README.md) | 4,194,304 | 1 each | Fixed yes/no |
| S20-old | 524,288 | 1 | Fixed yes/no |
| S21-old | 1,048,576 | 2 | Fixed yes/no |
| S22-old, even words only | 1,048,576 | 0 | None |
| S22-old, all words | 2,097,152 | 12 | Conditional yes/no |
| T20 | 524,288 | 2 | Fixed yes/no |
| T21 | 1,048,576 | 1 | Fixed yes/no |
| L9–L11 | 256 to 1,024 | 0 | None |
| L12 | 2,048 | 1 | Fixed yes/no |

The even-word control additionally fixes bit zero before searching.
The S22-old pair was designed for this control. The same pair leaves 12
doubletons and no larger ties on all words. A single third shape
{0,97393006,226297341} works with thresholds chosen from the first
two readings. For a unique answer skip the third measurement.

For S19 use {0,16659987,37317053} and {0,7448313,29833838} on the
61,233,509-circle. Each candidate has 22,619,537 points. The counts
have 182,227 and 174,409 distinct values respectively. Together they
give all 262,144 different pairs.

For S21-old use {0,39456602,210473769} and {0,115777499,258806122}.
Exactly four candidates need the extra answer. Ask whether {0,59,153}
occurs at least 190,845,000 times. The threshold works for both ties.

**[OPEN]** These are witness bounds for the named candidate lists.
We have not excluded other partners on the prime circles, or a better
pair at the larger depths. The [earlier two-count minimum](../2026-12-12-minimum-measurements/README.md)
was exhaustively verified at depth eight. No claim of minimality for
higher Pell depths. Scaling the two S8 gap pairs by D₉/D₈ and rounding
to nearest leaves eight tied pairs at S9. The successful pairs were
redesigned at each depth.

**[PROVED]** ST3 gives an exact obstruction. At S21, q=54,608,393
and the wrap gap is 46. All shapes of span below 54,608,439 leave
each complementary lower-word pair tied. At that width every such
pair has some distinguishing triple. The triple may depend on the pair.
ST1 gives a different family needing exactly two counts at every
size 2^(r+1) for r≥1. It trades off point count and readout range.
For 2^20 classes with the first 19 primes, a support has more than
10^35 points. The formula is evaluated without constructing those sets.

## Replay

From the repository root with C++17, NumPy and SymPy available, run

```sh
source .venv/bin/activate
export PYTHONPATH=.
R=results/2026-12-12-scaling
python "$R/reproduce.py"
python "$R/decode.py" S21-old 35777784 35279706
python "$R/decode.py" S21-old 35777784 35279706 --extra 1
python tests/test_scaling.py
python tests/test_minimum_measurements.py
python tests/run_tests.py
lean notes/2026-12-12-scaling.lean
ruff check tests/test_scaling.py src/{pell_panels,two_count_digits}.py "$R"/*.py
```

The first lookup gives 281098 and 281109. A yes answer selects
281109. Use --even only when the S22 even-word promise is known.
The replay compiles the second implementation in a temporary directory,
compares both columns entry by entry, checks all collision groups and
regenerates panels.json. The hash uses little-endian unsigned 64-bit
values with the first count in the high 32 bits, in word order.
The computation is exponential in word length. No array proportional
to the number of points times the number of words is required.

## Search provenance

**[COMPUTED]** The C++ discovery runs screened random gap pairs. They
retained earlier columns with few ties, weighting pairs of words whose
XOR is small more heavily. A second column must split every pair tied
in the first. The ranking and sample filters are heuristics. Direct
replay above uses the fixed witnesses, independent of the heuristic.
Search examples from the root follow. The final two numbers of each
gap pair in the search output are consecutive gaps, so (a,b) means
{0,a,a+b}. Earlier pilot runs varied filters and the best-score sentinel.

```sh
c++ -O3 -std=c++17 src/pell_panel_search.cpp -o /tmp/pell-panel
/tmp/pell-panel 19 61233509 642 3000 800
/tmp/pell-panel 21 356895047 1234 1200 380
/tmp/pell-panel 22 861620777 742 460 180 even
```

Here the trailing arguments are seed, trial cap, retained-column cap
and optional mode. Additional runs used 101/1500/500 for S9–S20,
642/3000/800 for S18–S20, 33/1000/450 for T20, 888/1200/390 for
T21, 211/900/320 for L9–L15 and 838/6500/2000 for L9–L12.
The first line screen found no perfect pair through L15. The larger
line screen resolved L9–L11. The earlier L13–L15 misses give no lower
bound and those panels are omitted from the verified table. Search
progress is logged every 25 trials. Each depth runs independently.

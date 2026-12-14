# Which ambiguities survive a pair of triple counts?

[Proof](../../notes/2026-12-12-pell-anatomy.md) · [Review](../../notes/2026-12-12-pell-anatomy-review.md) · [Exact checks](checks.json) · [Earlier patterns](../2026-12-12-scaling/panels.json)

The promised support is one of the standard S words. Fix its high bit
to zero to quotient by reflection. On the circle take the first prime
above its diameter. A count includes both translations and reflections
of an ordinary three-point subset, each copy once.

## What makes the finite pairs work?

**[COMPUTED]** For each pattern keep the list of unordered pairs of
different words returning the same count. A successful second pattern
separates every pair on the first list. There is little freedom to
substitute a similarly good individual pattern from another solution.

| Primary panel | Word pairs tied by first | Tied by second | Tied by both | Overlapping boxes |
|---|---:|---:|---:|---:|
| S20 | 223,899 | 208,229 | 0 | 104,001 |
| S21 | 331,701 | 272,082 | 0 | 264,347 |
| S22 | 618,772 | 486,593 | 0 | 540,149 |
| S23-a | 785,609 | 1,310,207 | 1 | 1,141,740 |
| S23-b | 934,186 | 1,200,563 | 1 | 1,310,223 |

Take the eight patterns in the four winning S20 panels. Among their
28 possible pairs exactly the four original pairings work. All 24
mixed pairings leave 5 to 21 ties. At S21 the four mixed pairs from
the two winning solutions leave 8, 10, 16 and 17 ties. These are
selected examples. The sample cannot estimate the probability that
two arbitrary patterns work.

An induction that reads the next highest bit by thresholds on the
two coordinates separately runs into a specific problem. For each
high-bit prefix, split its descendants by their next bit and enclose
each child's answer set by its smallest axis-aligned rectangle.
The last column counts prefixes where those rectangles intersect.
At S20 both coordinate ranges overlap even at the root. At S22
the second coordinate alone separates the root, but this simple
test already fails in both children. Disjoint **sets** of answers
can still have overlapping bounding boxes.

### Where the risk concentrates

**[COMPUTED]** Assign a height h to a tied pair by its highest differing
bit, counting from zero. With N words, exactly N·2^h/2 unordered pairs
have that height. If the two tie lists at each height were independent
uniform subsets of sizes A_h and B_h, their expected intersection would be

    Σ_h 2 A_h B_h / (N 2^h).

This follows by summing the inclusion probabilities over all pairs.
The model ignores dependence. It measures which levels to prioritize
in search and does not establish existence. At S20 the two lists have
only 36,325 and 35,741 pairs respectively below height 10, yet those
heights contribute 92.8% of this estimate. A pair differing in only
the last few positions has far fewer possible partners. The S20-old
tie was at height 4, the two S21-old ties at heights 3 and 4, and the
two S23 near misses at heights 7 and 8. Higher levels still matter.
S22-old includes a height-12 tie.

The replay verifies every column with both the Python and C++ block
engines. It checks joint ties via integer keys and lexicographic sorting,
and all swaps by both key frequencies and direct comparison on the
first pattern's ties. In checks.json, suffixes .1 and .2 select the two
columns, and histogram index zero means the lowest bit.

## S23 and the local repair

**[COMPUTED]** S23 has 768,398,401 points per candidate, D=2,080,136,519,
n=2,080,136,521 and 4,194,304 candidates. Each panel below has
4,194,303 distinct answer pairs. Coordinates are offsets, not gaps.

| Panel | First triple | Second triple | Only indistinguishable words |
|---|---|---|---|
| S23-a | 0, 622542335, 1337047870 | 0, 616154434, 1414535719 | 2156116, 2156216 |
| S23-b | 0, 607207098, 1407089649 | 0, 605721072, 1405913307 | 1752804, 1753058 |

**[PROVED]** PA3 predicts that the triple {0,3,30} distinguishes
both listed pairs. This is the group j=1. The indices of the tied
words are 5 versus 3 and 2 versus 1. In each case the intervals are
disjoint, independently of any other bits. **[COMPUTED]** Its respective
counts are 1255799354 versus 1255807718, and 1255794186 versus
1255785826. At d=23, j=1 the Fibonacci coefficients are F₁₇=1597
and F₁₈=2584. The line count at word zero is 1255816074.
The eight possible line counts differ by at least 3194, while going
to the circle adds at most 60. For instance index 5 forces an answer
between 1255799350 and 1255799410, and index 3 puts it between
1255807712 and 1255807772. This is the margin that lets us read
the local choices without knowing any of the others.

An alternative simple repair common to both panels asks if
the count of {0,1,9} is at least 1265772399. Thus either panel needs
only one more binary answer on the exceptional branch, or a third
preselected ordinary count for nonadaptive recovery. All four mixed
pairs leave between 7 and 13 ties.

## A construction at every depth

**[PROVED]** For the line and first prime circle, PA1–PA3 give
d−1−2 max(0, floor((d−12)/3)) preselected ordinary readings. A group
of four consecutive bits, taken up to simultaneous complement, has
eight possibilities. One triple has eight separated answer intervals
for them. This reads three adjacent differences in one go. Shorter
groups near the ends and the RP1 final comparison complete recovery.
The proof uses no assumption of random ties. **[OPEN]** It does not
produce a pair of patterns at every depth or establish a minimum.

The following example uses the exact scalar decoder. Use circle=False
for the line. The generated readings simulate the unknown and can be
replaced with measured counts in query order. The decoder assumes valid
readings from the promised list. The code uses recursion, finite machine
resources and SymPy's nextprime for the circle. The mathematical theorem
takes the actual next prime.

```python
from src.pell_local import LocalPanel
m = LocalPanel(60)
print(len(m.queries))   # 27 gap pairs (a,b) for {0,a,a+b}
answers = m.readings(123456789)
print(m.decode(answers))  # 123456789
```

## Reproduce

From the repository root with assertions enabled, run

```sh
source .venv/bin/activate
export PYTHONPATH=.
python results/2026-12-12-pell-anatomy/reproduce.py
python results/2026-12-12-scaling/decode.py S23-a 199129034 199104249
python results/2026-12-12-scaling/decode.py S23-a 199129034 199104249 --extra 1
python -m unittest tests.test_pell_anatomy
lean notes/2026-12-12-pell-anatomy.lean
```

The replay needs no random search. Optional bounded discovery runs
use the commands below. Search ordering can depend on the C++ standard
library. The seed and trial limit restart each batch. Large banks use
several GB of RAM. The first two runs found the one-tie panels at
zero-based trials 528 and 627. The last run starts from those columns
and low-cost neighbors and finished with one tie remaining.
These are heuristic searches, with early
rejection and no exhaustive negative claim.

```sh
c++ -std=c++17 -O3 -Wall -Wextra src/pell_panel_search.cpp -o /tmp/pell-search
/tmp/pell-search 23 2080136521 124 1875 412 repair
/tmp/pell-search 23 2080136521 333 900 365 repair
/tmp/pell-search 23 2080136521 919 1450 485 local
```

# PQ4 · Adversarial review of ST1–ST3

**[PROVED]** The final statements in [the note](2026-12-12-scaling.md)
passed separate fresh-context attacks. In-house review only.

* ST1. The first reviewer checked negative signed differences, repeated
  coordinates, the anchor lower bound for arbitrary offsets and the
  unique-gap transfer. Fixing the other digits leaves four inequivalent
  choices because there is at least one prime digit. Direct enumeration
  for p=2 gave 81 points, the four signatures {0,9} × {3,6}, and
  at most three answers to any one of 44,844 occurring triple shapes.
  The p=2,3 control gave eight signatures on 972 points.
* ST2. The same reviewer checked the reflected shifts, complement index
  reversal, gap symmetry and integer widths. The count recursion is
  unchanged. The note now specifies 3∤n for the circular algorithm.
  The search now initializes its best score with a large sentinel.
  No inference is drawn from missing or filtered candidates.
* ST3. A second reviewer attacked the original bound on short spans
  and observed that the reflection argument works at **either** gap.
  The improved bound is q plus the smaller gap. The reviewer compared
  occupied windows through the threshold in 397 cases through depth 5.
  All 382 inequivalent pairs in that check differed at equality.
* A third reviewer attacked the subsequent proof of equality and found
  a false intermediate equality at d=5, lower word 0000. The reversed
  ten-position tail has mass 3, whereas summing partial sums of the
  shorter product alone gives 4. Its last factor's negative term at
  offset 7 already contributes. The corrected proof uses the actual
  coefficient F(i)−F(i−t) and the PS2 nonnegativity of F to retain
  4 as an upper bound. On rereading the corrected proof this reviewer
  found no residual gap. Their independent controls covered 255
  complementary pairs through depth 9 and 548 full histogram comparisons
  through depth 4. The correction has a checked-in regression.

**[COMPUTED]** For the finite measurements the two implementations share
the mathematical block identity. Python directly expands both digits
and lifts offsets, C++ reflects states and sums over circular cuts.
The replay compares every answer and checks ties with packed keys and
a lexicographic sort. Small cases use direct support generation and the
reference dihedral canonicalization. See [tests](../tests/test_scaling.py)
and [reproduction](../results/2026-12-12-scaling/README.md). The Lean
file checks four auxiliary steps only, including the two-anchor pigeonhole
argument, the short-arc inequality and the telescoping bound.

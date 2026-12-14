# PQ4 · Adversarial review of the two-count construction

Separate reviewers read the written arguments before promotion. These
are computer-assisted proofs for the promised standard S list. No claim
of novelty, optimality, or recovery among arbitrary sets is intended.

## [PROVED] PL1 · Two counts on the line

A fresh reader attacked the state pruning, linear extension from finitely
many rows, and the induction on the extrema in [PL1](2026-12-13-pell-line.md).
At the child level the T diameter is (5P+3Q−6)/2 ≤ 22P/7−3.
The extra ±3 is within the allowed error. The linear update is defined
even before verifying which branches are extremal. Thus there is no
circular use of separation in the Cayley–Hamilton argument.

**[COMPUTED]** As an independent control the reviewer evaluated signed
polynomial products at 2. Start with the low P or P+Q bits set and, for
each factor, add a shift by its positive degree and subtract the shift by
its negative term's exponent, both from the old value. Binary coefficients
at the end give the support bitset. Intersect shifted bitsets and count
set bits. This agreed at every entry of the 32 by 136 base table and on
transfer checks at levels 5 through 8. Every top-fixed word at depths
2 through 11 had distinct line answers and agreed on the smallest circle
above the strict bound. At d=3 the line gaps (6,9) alone already distinguish
the four words. PL1 gives sufficiency only.

## [PROVED] PSH1 · Exactly where the guarantee ends

A separate read of [PSH1](2026-12-13-pell-sharp.md) checked the inward
indices at the two ends. Only the B+3 cut can contribute at one below
the threshold. The h_j−1 positions are absent. At h_j the four-bit lift
preserves the correction and the difference of the line counts. PS3
applies at these orders. This is a cutoff for this specific pair over
integer orders. Smaller orders can still work.

**[COMPUTED]** The reviewer used cyclic rotations of the bitsets for every
top-fixed word at depths 3 through 11, then the recurring pairs through
16. The endpoint and correction identities and all four collisions
agreed. The [replay](../results/2026-12-13-pell-sharp/check.py) checks
translated subsets and six possible gap orders independently. Its last
loop checks the forward readings and prefix prediction only.

## [PROVED] PL2 · A logarithmic number on the first prime circle

A second independent reviewer challenged the last step of the schedule
in [PL2](2026-12-13-pell-multiscale.md). The first draft left open
whether a partial step could require another pair at j=5 without
making the promised progress. The amended proof shows h≥4j−1 when
r>j−5 and checks the integral stopping criterion directly. The reader
confirmed the repair and the simplified 14-query overhead. They checked
the signed coordinates, matrix orientation, midpoint test and temporary
complement by reflection. They replayed the finite certificate after
the simplification.

**[COMPUTED]** The reviewer reported 1,576 independent comparisons by
bitsets over depths 10 through 16, including all 1,024 top-fixed depth-10
words. The eight transfer cases, complementary invariance and 2L error
bound agreed. Round trips and opposite extreme errors on the two counts
passed for samples at depths 28, 30, 38, 49, 64, 83 and 119. The project
tests also check full columns at selected small scales and the scalar
gap recurrence independently of the schedule matrices.

The original recursive counter hit Python's stack limit at depth 512.
The replacement accumulates multiplicities one level at a time. Checks
include direct canonical triple counts at depths 2–4, comparisons against
the full column engine, and comparison to the line recurrence at 1,000.
The [Lean file](2026-12-13-pell-bounds.lean) checks the stated elementary
inequalities and four-step action only. The complete proofs depend on
the mathematical arguments and exact Python certificates.

**[OPEN]** No argument shows two queries suffice at every first prime.
At depth 3, first prime 47, words 2 and 3 give (0,2) and (1,3) on the
line, but both give (1,5) with these shapes on the circle. Direct
enumeration of 680 triples per word and scalar block intersections agree.
Other shapes work at this depth.

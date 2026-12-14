# Adversarial review of TA1–TA4

A separate reader attacked the written proof and both searches in a
fresh context. The following is a summary of that review.

* **TA1.** The two affine identities at 42 hold on the actual sets.
  The involution uses all three rows. In particular it need not
  descend to an automorphism of every circle. The proof now says
  “three-row” where it previously said “two-row”.
* **TA2.** The inverse unit may negate the row coordinate, which is
  handled by R=KJ. The endpoint collision 14 versus −7 is excluded
  precisely by the strict inequality m>21. Reconstructing a complete
  signed translate at 22 requires a common occupied anchor. Independent
  choices of lifts for each difference would not suffice. A double at
  column zero may need translation by 2m, now explicit in the proof.
* **TA3.** The review checked all 396 eligible strides for m=8 through
  22, including the nine pairs at 42. The lag-one row counts distinguish
  shifts by m, while negating a stride alone is not the equivalence.
* **TA4.** The largest gaps separate all line lifts already at the
  first value m=8, and 3m>2(m+6) precisely for m>12.

The reader replayed the two searches and checked classification with
cyclic gap words up to reversal. They also wrote an independent third
enumeration using only the explicit nine-point coordinates. It anchored
zero, enumerated compatible residues in increasing order, and subtracted
both directed counts including coincident antipodes. All 45 reduced
cases gave the same triples. The first two methods are archived in the
[reproduction package](../results/2026-12-12-third-arrangement/README.md).

**[PROVED]** TA1–TA4 in-house, computer-assisted. The two minor wording
issues were corrected. No mathematical defect remained. Four supporting
arithmetic lemmas check in Lean. The group-ring argument and the finite
search are not fully formalized. No claim of priority, external review,
or classification of every nine-point fibre.

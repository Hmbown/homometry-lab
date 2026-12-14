# PQ4 · Independent attack on the absent-gap argument

**[PROVED]** [PM1 and PM2](2026-12-13-pell-missing.md) passed a
fresh-context adversarial read after the proof was written. The reader
checked mixed products for the same word, both base supports, the
d=3 boundary s=p−1, possible overlaps from later pieces at k, and the
two low-difference contradictions. They found no missing case. For
PM2 they checked repeated gaps and the strict span inequality needed
for ST3. The proof now spells out the comparison to RP1 and names
the block references.

**[COMPUTED]** The reviewer also generated blocks by disjoint shifts and
computed difference supports by unions of shifted bitsets. All four
ordered block pairs on all words at depths 2–9 agreed with PM1. A
separate line and duplicated-bitset circle count agreed on every absent
closing gap and every split a≤b for all top-zero words through depth 7.
The [short replay](../results/2026-12-13-pell-join/missing.py) checks
PM1 by direct differences through depth 6 and PM2 by canonical subsets
through depth 4. The [Lean file](2026-12-13-pell-missing.lean) verifies
three arithmetic implications only.

**[OPEN]** PM1 and PM2 do not show two such probes exist at every
depth. They do not exclude other ways to prevent or correct a crossing.
The [finite list](../results/2026-12-13-pell-join/README.md) is separate.

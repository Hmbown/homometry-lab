# Independent attacks on RP1 and RP2

**[PROVED]** In-house review only. Both statements are in the
[proof note](2026-12-12-pell-repair.md). Neither supplies a universally
separating pair.

## RP1

A separate reader checked the ST3 cancellation, short arcs, prefix
indices and ordering of shifted pieces. In the tight d=5 case the
second index equals the initial piece's width, hence falls after its
last position. At d=2 the two orientations coincide. At d=3 the
second position contributes the same bordering point. The reader
checked Dusart's Proposition 6.8 and its proof. Our application starts
at D=4,351,728, above the threshold of 3.8 million in the proof.
Independent evaluation of the signed products at 2 and bit intersections
agreed for 2,047 complementary pairs through depth 12 per geometry.
On the line every signed difference was −1. On the first primes 1,029
differences were +1 and 1,018 were +2. The reader found no gap.

## RP2

The first draft combined two independent upper bounds at d=13,
incorrectly claiming 66.5 < 61. The second reviewer identified the
mistake. We now handle d=13 without any descent and use p≥275807
thereafter. The corrected bound is below 60 for d≥14. The reviewer
rechecked the split and found no remaining gap. Both signs of the
offset error are required. An early exploration using just one sign
did not detect the six exceptions and was discarded.

The reviewer independently recovered both state-size sequences, the
four possible integral edges, the absence of integral triangles,
30 mixed triples and the six exceptional errors. Replacing relaxed
pruning by exact level widths gave 23 triples and the same exceptions.
The sparser argument is unnecessary. The checked-in calculation uses
the conservative 30. For S20 and S21, direct trial division and the
two-sign lookup confirmed the indistinguishable suffixes 0 and 1
under the gap restriction. The reviewer checked the generating code
before the JSON was saved. The parent regenerated the file and included
an equality test.

**[COMPUTED]** The [Lean checks](2026-12-12-pell-repair.lean) cover
the prefix window, sign bounds, parity propagation and numeric
inequalities. They do not formalize the entire proofs or the scans.
The two panel replays share ST2 but implement different recursions.
The repair tests also compare small cases with the reference orbit
canonicalizer and with explicit supports.

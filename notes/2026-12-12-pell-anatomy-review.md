# PA1–PA3 · Adversarial review, December 12

[Argument](2026-12-12-pell-anatomy.md) · [Replay](../results/2026-12-12-pell-anatomy/README.md)

**[PROVED]** In-house, computer-assisted. PA1 uses integer linear
algebra. PA2 and PA3 use the reviewed PS2, ST2 and RP1 results. Small
depths in PA3 use finite enumeration. The all-depth two-count problem
is **[OPEN]**.

## Independent attack on PA1

A fresh reader checked the child lists and level-one sets against the
block formulas, the sign of both translations, deferred offsets in
the pruning bound, the orientation multiplicities and the order of bits.
In particular h=0 requires F_{−1}=1, and j=1 has no lower expansion
before terminal evaluation. Checking only a finite prefix of the Fibonacci
sequence would be insufficient. Both transition images of every new
basis pivot are enqueued, and the terminal span is closed in the reverse
direction. Its orthogonality tests cover every lower word. The reviewer
reran the certificate, obtaining ranks 23, 4 and 2, and reported no
nonzero residual. A separate check used binary support polynomials
evaluated at 2 and shifts for both orientations on full words through
depth ten, including reflected words. The project tests also compare
all three formulas to the direct support implementation through depth nine.

## Independent attack on PA2 and PA3

A second fresh reader caught a missing case. Fixing bits j and j+1
to 00 does force initial blocks S_j and T_j at opposite ends. It
does **not** fix their decomposition, which depends on bit j−1.
The original argument treated only bit j−1 equal to zero. The corrected
proof splits on that bit. For bit one, a crossing q-pair on the S_j
side requires two T entries separated by twice its size. A crossing
(p+q)-pair there reduces to an r-pair in the initial piece below q.
The two additional contributions are each bounded by (r+s)/2.
They replace the old r+s term. The reviewer reread that correction
and found no remaining gap. They also checked the endpoint windows
for both cases through j=11 and the small-depth partitions and final
probe through d=11. The committed window regression uses j=3 through 8.

The review checked the ordered eight answers, the smallest allowed
h=10, the number of groups for each depth residue and the final
reflection ambiguity. The group with increment Vy uses V≥4p/7 and
y≥55. Using V≥2p/3 would be false. The [Lean file](2026-12-12-pell-anatomy.lean)
checks the pruning inequality, final seam inequality and numerical
lower bounds for the grouped gaps. It does not formalize the transfer
code, the combinatorial decomposition or the complete theorem.

## Scope

The theorem prescribes several exact ordinary counts and a decoder.
It neither derives the two long patterns from these short patterns nor
bounds the performance of arbitrary pairs. A collision for a specified
pair at S23 cannot refute the existence of a different pair there.

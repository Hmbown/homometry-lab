# Adversarial review of PS1–PS3 · December 12

Two independent read-only reviews used fresh contexts. This log summarizes
their attacks and the checks retained with the project. No external peer
review or priority search is implied.

## First pass · integer construction and conservative cyclic bound

The first reader checked the two difference identities by substituting
b=p−a and attacked monotonicity at the tails. The update has no
coprimality requirement. The reader checked 5,442 finite binary examples
with steps between 1 and 12, padded with constant tails. For the sign
problem after reversal, equality of the coefficient sum and squared norm
forces each integer coefficient separately into {0,1}. Cancellation in
PS2 is in Z[x], before any cyclic reduction. The first strict inequality
is 3>2 and reversal has no fixed word.

The first proof used only n>2D. The reader checked 1,008 word and size
cases through depth seven (including repeated sizes), by integer
evaluation and direct or packed comparisons, and suggested bounding
internal gaps by D−k+2. No mathematical errors reported. This led to a
separate investigation of the *actual* largest gap. That pass did not
review the sharper PS3.

## Second pass · full revised proof including the exceptional tie

A different reader challenged orientation, overlapping spans in T,
the prefix argument at n=D+1, and the number of orbits when the two
gaps agree. The S and T blocks both extend through degree q before
another block can start. Their low coefficients determine the shorter
word, and the coefficient at q distinguishes their lengths. At the tie
the map x ↦ q−1+h_{r−1}−x mod 3p reverses each block in place. Indeed
3p+q−1+h_{r−1}−D=p+q. Once the two gap images and orientation are
specified the isometry is unique. There is no third identification.

The reader independently multiplied signed coefficient maps and
minimized integer masks over every occupied origin and both signs.
All 72 depth/modulus cases agreed (17–24, 44–54, 109–126, 266–300).
No mathematical defects reported. The checked-in test verifies the
explicit reflection for depths 2–7 and the reference orbits across the
boundary for depths 2–4. The reproduction script checks selected
moduli through depth eight, including ties and their neighbors.

## Disposition

**[PROVED]** PS1–PS3 in-house, with the stated bounds on represented
classes only. The local Lean proof checks the infinite PS1 update and
its iteration from the initial step function. PS2–PS3 and the polynomial
interpretation are written mathematics. The finite tests do not prove
maximality. See [proof](2026-12-12-pell-shadows.md) and
[reproduction](../results/2026-12-12-pell-shadows/README.md).

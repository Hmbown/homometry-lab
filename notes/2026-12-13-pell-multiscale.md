# PQ4 · Reading longer and longer sections with pairs of ordinary counts

**[PROVED]** PL2. On the standard S list on its first prime
circle, at most 14 + 2 ceil(log base 1.25 of d) fixed ordinary triple
counts suffice at every depth d≥1. This is O(log d), or O(log log N)
for N=2^(d−1). No optimality claim. The question of just two in this
geometry remains open.

Use [PL1](2026-12-13-pell-line.md) and [PA1–PA3](2026-12-12-pell-anatomy.md).
Bits are low first. Let t_j be the three PL1 coordinates of an
arbitrary word of length j≥5, with **no** restriction on its top bit.
Write F for the Fibonacci sequence starting at 0,1.

[Adversarial review and scope](2026-12-13-pell-review.md)

## A pair at an intermediate scale

Choose k≥7, h=d−k≥3, j=k−2. Take the two PL1 templates for depth k
and measure them on the **line** at depth d. Their spans are
u_k ± u_(k−1). Compare two words with the same bits from j upwards.
Denote the difference of their two line readings by (R,S) and the
difference of their t_j by (t₁,t₂,t₃). Put A=−t₂ and B=t₃. Thus
t₁=A−B. With x=F_(h−3), y=F_(h−2), let

    a=2x+3y, b=4x+7y, c=x+2y, f=3x+4y.

The following table gives the exact transfer. Row i is the integer
formed by the common bits j,j+1,j+2 in increasing order of significance.

| i | R | S |
|---:|---|---|
|0|aB|cA|
|1|b(A−B)|−cB|
|2|bB|−f(A−B)|
|3|a(A−B)|fA|
|4|aB|fA|
|5|b(A−B)|−fB|
|6|bB|−c(A−B)|
|7|a(A−B)|cA|

In particular we see two different coordinates of the triple of
differences, with signs and known scale factors all at least c=F_h.

### Exact verification of the table

Run the following from the project root.

    python -c 'from src.pell_multiscale import certificate; print(certificate())'

[The checker](../src/pell_multiscale.py) combines the PL1 and PA1
finite linear verifications. For the first h−3 high bits, keep the
three blocks in order with pending offsets, exactly as in PA1. Start
with three coincident S blocks and auxiliary coordinates (0,1), sending
them to (y,x+y) at each bit. PA1 pruning applies because the largest
pending shift u_k+u_(k−1) is less than 2u_(k+3)/3. Close the rational
row span under both bit actions by exact elimination. This gives 23
basis rows spanning all possible high words including the empty one.

At k+3 insert the full span on the second block and half the span
plus or minus three on the third block, summing both signs. The
common point is the right endpoint. The positive shifts use exactly
the PL1 convention. The change of scale on an integer form is
(a,b) ↦ (b,a−2b) three times. Now process all five bits down to
level j using PL1 expansion and its safe tests. This gives
2 × 32 × 23 = 1472 output rows. The low three of the five bits
give i. The other two have no effect on the claimed coefficients.

Include the three distinguished PL1 states first, then the support
of these rows and close under the two PL1 transitions. There are 156
states. Recheck the plane argument on this enlarged system using the
32 direct evaluations at level five. In detail, the two basis vectors
U,V defined as in PL1 have the same first three entries as there,
every base difference belongs to their plane, and the bit actions
on the plane are the same negative permutations. For 156 consecutive
baseline vectors check that the two branch images differ within the
plane. Cayley–Hamilton gives this for every level as in PL1. Thus
differences are in the plane throughout. Test each output row on U−V
and −U, which have (A,B) equal to (1,0) and (0,1). All 2944 integer
tests agree with the table. The identities are linear both in the
high row and in the low difference. This proves the table without
bounding either word length.

## Decoding through the circular cut

Write L=u_k+u_(k−1). For h≥3 the template spans are below D/2
by the Pell recurrence. Each line count gains between 0 and 2L
extra copies on the circle by PA2. Thus equal pairs of circular
answers force the two observed t-coordinate differences to be
at most 2L/F_h in absolute value. Their sum determines the remaining
one, since the three coordinates have constant sum at each level.
Consequently every coordinate difference is at most 4L/F_h.

If the highest differing bit below j is i≥5, the PL1 gap at that
split is Z_(i−5). Higher common bits only apply signed permutations
to differences. Thus a pair at this scale determines the consecutive
high bits of the unknown j-bit suffix down through every split
satisfying

    F_h Z_(i−5) > 4L.

If F_h > 4L it determines the whole suffix by integrality and PL1
injectivity. These criteria need no search once the higher bits are
known. One can subtract the line readings for a known reference with
zero suffix. Center each observed difference by subtracting L.
Divide by the indicated signed scale factors and restore the reference
coordinates. Each of the two estimated coordinates is within L/F_h
of its true value. The third is within 2L/F_h. Inverting each known
PL1 branch preserves this error. Compare the estimated first coordinate
with the midpoint of the PL1 separating interval to decide a bit.
The strict inequality above guarantees the right side. If F_h > 4L
all coordinates can instead be rounded to integers.

## Schedule and bound

For d<28 use PA3, which meets the stated bound. Otherwise take
j=d−23. First read the adjacent differences with indices j through
d−3. Use the four PA3 groups starting at d−23,d−20,d−17,d−14
and nine singles at d−11 through d−3. Each group works separately
by PA1 and PA2 regardless of alignment. Normalize bit d−2 to zero
temporarily. This specifies all bits j through d−2. Bit d−1 is
already fixed to zero. If the normalization complemented the lower
d−1 bits, the intermediate line measurements are unchanged. Indeed
their spans are smaller than the internal gap g_d by h≥21, so they
count only within the two blocks of S_d, each separately reflected.
The actual circular readings still lie in the same error intervals.

While j≥5, take the intermediate pair with k=j+2 and use the
criteria above. Decrease j by the number of recovered bits and
repeat. A partial step keeps at least five unknown bits. At j=5
the integral criterion always holds, since F₂₁>4(u₇+u₆). Finally
use the one fixed RP1 comparison to choose between the two complementary
lower words as in PA3. This uses 13+1=14 queries outside the pairs. All decisions about which
patterns to measure depend on d alone.

For completeness, Z_(i−5)≥u_i/16 for every i≥5. For k=0,1,2
check the first three PL1 values directly. At k=3,4 the stronger
bound Z_k−u_(k+5)/16 ≥ (53/4)·2^k holds by substitution. It persists
by the two recurrences and the PL1 bound on |W_k|. Thus if h≥19
and r=1+floor((h−19)/4), at least min(r,j−5) bits can be read above
the final five. Indeed for j−r≤i<j with i≥5 one has
L < (3/2)·3^(2+r) u_i since consecutive lengths have ratio at
most 3. And F_h≥4181·5^(r−1)>96·3^(2+r) by F₁₉=4181 and
F_(h+4)≥5F_h. This proves the strict split inequality.

If r>j−5 then h≥4j−1 and the integral criterion already holds.
Indeed F₁₉=4181>4(u₇+u₆)=3264 at j=5, and each increment of j
multiplies the Fibonacci side by at least five and the Pell side by
at most three. Otherwise at least r bits are read. Consequently every
nonterminal pair increases h by at least r, so h−19 grows by a
factor at least 1.25 starting from 2. Before any pair h−19<d, hence
there are at most ceil(log base 1.25 of d) pairs. This proves the
stated bound with room to spare. The [implementation](../src/pell_multiscale.py)
takes all consecutive splits meeting the strict test, using the
integral criterion whenever possible.

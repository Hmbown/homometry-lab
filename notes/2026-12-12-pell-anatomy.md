# PQ4 · Reading a Pell word in groups of three

**[PROVED]** PA1–PA3 in-house after [independent review](2026-12-12-pell-anatomy-review.md).
[Decoder](../src/pell_local.py) · [Evidence and small cases](../results/2026-12-12-pell-anatomy/README.md)

This is a construction for the standard
S list on the line and on its first prime circle. The conjecture of two
fixed counts on every such circle remains separate. No priority claim.

Use [PS1–2](2026-12-12-pell-shadows.md), [ST2](2026-12-12-scaling.md)
and [RP1](2026-12-12-pell-repair.md). Set u₀=1, u₁=3 and
u_{k+1}=2u_k+u_{k−1}. Bit w_i reverses factor i+1. Reflection complements
all bits, so choose w_{d−1}=0. At level k put P=u_k, Q=u_{k−1},
H=Σ_{i=1}^k u_i=(3P+Q)/2−2. The two blocks S_k,T_k are the common
flipped product times the geometric sums of lengths P,P+Q, respectively.
Widths are P+H,P+Q+H, with S₀={0}, T₀={0,1}. The diameter D of S_d
is its width minus one. Each query (a,b) counts distinct copies of
{0,a,a+b} up to translation and reflection. Fibonacci numbers start at
F₀=0,F₁=1. Write e_j=w_j XOR w_{j+1}.

## PA1 · Three line identities (computer-assisted)

Use the **line** reading at the all-zero word as baseline unless specified.
For j≥1 write p=u_j, q=u_{j−1}.

* At d≥4 query (2,3), taking **word 1** as baseline (only bit zero set).
  Put h=d−4. The difference is zero for e₀=1. Otherwise it is F_h for
  w mod 8 in {3,4} and F_{h+3} for {0,7}.
* At d≥j+2 query (q,p+q). The difference is
  (p−q) F_{d−j−2} e_j.
* At d≥j+4 query (p,8p+3q). Put h=d−j−4, and form i by reading
  w_j,w_{j+1},w_{j+2} low bit first, each XOR w_{j+3}.
  The difference is F_{h−1}(A_i−A₀)+F_h(B_i−B₀), with F_{−1}=1.

        U=(p+q)/2, V=p−q, a=p+3q, b=(3p+7q)/2
        A=(a,0,U,2U,2U,U,0,a)
        B=(b,0,V,3U,3U+V,2U,V,b+V)

### Finite linear verification

Run from the repository root with Python 3.11 or newer.

    python -c 'from src.pell_transfer import certificate; print(certificate())'

Here is why this finite calculation proves the identities at unbounded
depth. [The checker](../src/pell_transfer.py) uses exact integers.
A state represents an intersection of three blocks with types S or T
and starts 0, AP+BQ, CP+DQ. All three have the same remaining word.
Take the disjoint child expansions of ST2. For each triple of children
subtract the first start and rewrite each relative displacement
xP+yQ as (2x+y)Q+x u_{k−2}. Multiplicities add. For clarity the
child starts at parent scale, with lower-level types, are

    0 S   S(0) T(P+Q)           1 S   T(0) S(2P−Q)
    0 T   S(0) S(P) T(P+2Q)    1 T   T(0) S(P) S(2P).

Defer translating the second and third blocks by minus the two probe
offsets until level 4, j+2 or j+4 respectively. A translation commutes
with expansion. Before this insertion, even at that level the largest
pending relative shift is ≤2P/3 (compare 5 to 41, p+2q to 5p+2q,
and 9p+3q to 29p+12q). After insertion there is no pending shift.
At every retained scale k≥1, Q/P is in [1/3,3/7] by the recurrence.
Every width is <22P/7. Thus a pair with relative displacement of
absolute value ≥80P/21 throughout this interval cannot contribute.
Testing the two endpoints for the same sign beyond this bound safely
discards such states. Remaining impossible states give zero at evaluation.

Start with +1 on three coincident S blocks for the actual word and −1
on a separate copy for the baseline. Each high bit acts by expansion,
using zero instead for the baseline. Carry two further coordinates
(0,1) updated by (x,y) ↦ (y,x+y), hence (F_h,F_{h+1}) at insertion.
Compute a rational basis for the span closed under both transitions.
The function 'basis' reduces by distinct leading entries with integer
cross multiplication and exact common-factor cancellation. It adds both
images of each new pivot to the queue. When exhausted, the span contains
the start and is invariant. In particular this handles **any** high word.
Pruning depends only on formal coordinates, never on k or the bits
still to come. No global finiteness assumption about automata is needed.

For the first identity evaluate each basis vector for all 16 low words
using the actual level-four sets (reference word 1). Sum the intersections
with offsets (2,5) and (3,5). Check the claimed linear combinations
0, x or x+2y. For each other identity, insert both orientations,
converting forms up one scale by (a,b) ↦ (b,a−2b) as often as needed.
Process all two or four marked bits, high to low, with zero reference.
Replace the two auxiliary coordinates by the proposed difference for
j=1 and j=2, computed from the saved x,y and F_{h−1}=y−x. This is
linear for each marked word. Each further lower bit acts by expansion
and (x,y) ↦ (y,x+2y) on these new coordinates, since the predictions
are linear in p,q. After j−1 steps the first coordinate is the required
difference. At level one sum the signed intersections from the explicit
S₁,T₁ sets for the last bit and subtract this coordinate.

For each of the last two checks close the set of coordinates reachable
from the marked rows under both lower transitions. Pull the two terminal
linear functionals backwards by both maps and close their rational span
by the same elimination algorithm. Test every marked row against every
basis functional. Zero products suffice by linearity for **every** suffix,
including length zero. This checks the residual of the proposed formula,
without extrapolating from short words. The output is

| high rank | first checks | case | marked rows | coordinates | backward rank | zero products |
|---:|---:|---|---:|---:|---:|---:|
|23|368|single|92|1402|4|368|
|23|368|group of three|368|950|2|736|

## PA2 · Controlling copies across the cut

All local probes used below have span L<D/2, by the recurrence and
the indicated lower bounds on d−j. Their gaps are unequal, and the
third circular gap is uniquely largest. Hence every line copy survives
once. Extra copies cross the cut between D and 0. There are at most
2L of them since each orientation has at most L starting positions.

For a single edge at j≥3, d≥j+3, **when e_j=0**, we need a sharper
bound. Put r=u_{j−2}, s=u_{j−3}, so p=2q+r, q=2r+s.
The extra count is at most

    r+s+(q+r)/2 < p−q.

Here are details. S_m and T_m each represent every residue once modulo
their respective sizes, by reducing the geometric sum product modulo
X^size−1 (the other factor has value one at 1). Also all mixed overlaps
of S_m with shifted T_m are independent of flips, since the Laurent
product contains the same factor times its reciprocal. For any lower
word the partial sums C of the signed product are binary by PS2 applied
with arbitrarily large geometric sum length. Thus the two indicators
are C(t)−C(t−size) with their respective sizes.

First, |S_m ∩ T_m|=(P+Q)/2 for m≥1, with value 1 at m=0.
At m=1 inspect the sets. For m≥2 use bit 1 in the displayed expansions.
The common T_{m−1} contributes P−Q. The remaining S_{m−1} meets its
translate at distance Q in zero, by transversality. At distance
P−Q=Q+R, R=u_{m−2}, the number of pairs within S_{m−1} is
|S_{m−2} ∩ T_{m−2}|. Indeed its autocorrelation is flip independent,
so use bit 0 and observe that each child has width <Q+R (directly at
level zero, otherwise H_{m−2}<2R where H_k denotes the degree sum).
This gives the formula by induction. In particular S_{j−1} has
(r+s)/2 pairs at distance q+r=p−q.

Next the number of pairs at distance q in T_{j−1} is (q+r)/2.
Use bit 1 to write it as U, q+V, 2q+V with U=T_{j−2}, V=S_{j−2}.
The two V copies contribute r between them and have no internal
q-pair by disjointness in the bit 0 expansion of T_{j−1}.
U has width <q+r. An internal q-pair would start below r where U and V
agree, contradicting disjointness of U and q+V. A pair from U to
2q+V would contradict the same disjointness. No reverse crossing is
possible since both widths are <2q. The remaining contribution is
|U ∩ V|=(r+s)/2, as required. The same formula for distance r in
T_{j−2} gives (r+s)/2, inspecting the two sets T₁ directly if j=3.

By reflection take bits j,j+1 to be 00. The two inward windows of
length L=p+2q at the endpoints are prefixes of the word and its
complement. Higher factors beyond j+2 do not affect either window,
since their first possible nonconstant exponent is ≥u_{j+2}>L.
On the 00 side the window begins with S_j, on the 11 side with T_j,
by the expansions (both widths exceed L and subsequent starts lie
outside it). Write S,T for S_{j−1},T_{j−1} on each respective side.
The bit w_{j−1} on the 00 side has yet to be specified. First take
it to be zero, so the corresponding bit on the 11 side is one.

* On the 00 side we see S and p+q+T, truncated at L. There are no
  q-pairs. S is transversal, the visible T has length at most q,
  and a crossing would require S[p+y] and T[y]=S[y] for y<q,
  impossible by disjointness of S and p+S in T_j with bit 0.
  A pair spaced p+q starts below q. At most r+s points are there,
  since the first piece of S is S_{j−2} or T_{j−2} and the next
  starts beyond q.
* On the 11 side we see T and p+S. There are no (p+q)-pairs by
  transversality of T_j. S has no q-pairs. A crossing q-pair
  requires T[p−q+y] and S[y], impossible since S[y]=1 implies
  C(y)=1, forcing T[p−q+y]=0 as the size of T is p−q.
  Reverse crossings are impossible since T has width <p+q. Thus
  at most (q+r)/2 pairs contribute.

Now suppose w_{j−1}=1 on the 00 side.

* On that side S_j starts T, 2p−q+S. An internal q-pair in S
  is impossible. A crossing q-pair would require T[2p−2q+y]
  and S[y]=T[y] since y<L−(2p−q)=r+s<q. This contradicts
  transversality modulo p−q. Thus there are at most (q+r)/2
  q-pairs, all within T. A (p+q)-pair must cross since both
  widths are <p+q. It needs S[y] and T[r+y] with r+y<q.
  These positions lie in the common initial window below q,
  occupied only by S_{j−2} or T_{j−2}, respectively according
  to the next bit. The former has no r-pairs and the latter has
  (r+s)/2. Reverse crossings are excluded by the widths.
* On the 11 side T_j starts S, p+S with the next piece at L.
  Again there are no (p+q)-pairs. The only possible q-pairs
  come from S-pairs at distance p−q, at most (r+s)/2.

Each extra copy has a pair on one side of the cut with gap q or p+q.
The side and this pair determine the third point by the other gap.
In this second case the two (r+s)/2 terms sum to r+s.
The displayed bound follows in both cases since r>s.

## PA3 · Constructive recovery

For d≥11 ask (2,3) to read e₀. The baseline plus [0,10] is disjoint
from either other possible range by F_{d−4}≥13. For 1≤j≤d−3
use (q,p+q) unless covered by a group below. The all-zero baseline
plus (p−q) F_{d−j−2} is a threshold for e_j=1, by PA2 for j≥3.
For j=1,2 the step already exceeds 2(p+2q) at d=11 and grows.

At j=1,4,7,… up to d−14 replace the three queries for e_j through
e_{j+2} by (p,8p+3q). In increasing order the eight indices in PA1
are 1,6,2,5,3,4,0,7. Writing x=F_{h−1}, y=F_h, consecutive gaps are

    Vy, Ux, Ux+(2U−V)y, Uy, Vy, 2qx+(3q−p)y, Vy.

Each is at least (2p/3) F₉ for h≥10 as q/p is in [1/3,3/7]
and F₉=34 (for Vy use V≥4p/7 and y≥55). This exceeds 2L=18p+6q. Thus even with the extra copies,
the intervals are disjoint. The index gives three adjacent XORs by
taking differences of its bits with a fourth bit zero.

This recovers all relative bits among the lower d−1 bits, leaving just
two complementary lower words. Include the single preselected RP1
query (Q−R,R+δ) with P=u_d,Q=u_{d−1},R=u_{d−2} and δ=3P−D
on the line or min(3P−D,n−D) on the first prime circle. RP1 separates
those two words. Computing baselines and the two predicted final answers
requires only known candidates. Every query is fixed before observing
the unknown.

For 3≤d≤10 use (1,8) for e₀ and the same single-edge probes for
1≤j≤d−3. The finite check in the accompanying replay partitions the
readings for each edge by its two possible values and checks disjointness
on both domains. Finish with RP1. For d=2 only RP1 is needed, and d=1
has one class. Hence at every d≥1 the upper bound is

    d−1−2 max(0, floor((d−12)/3)).

This concerns the promised list. It gives no lower bound for arbitrary
queries and does not assert that the much longer two-query witnesses
use the local formulas.

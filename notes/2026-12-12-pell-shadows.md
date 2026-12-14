# PQ2 · Dense integer homometry and cyclic shadows

**[PROVED] PS1–PS3 in-house after [review](2026-12-12-pell-shadows-review.md).** This is a lower bound on
one fibre, with no assertion of maximality or priority. No external results
on factorization, prime ideals or complexity are needed.

### PS1. Two shifts suffice

For a function F on the integers, call d a step if F(t) ≥ F(t−d) for
every t. Suppose F takes values in {0,1} and has positive steps a,b.
Set p=a+b and

    G(t) = F(t) − F(t−a) + F(t−p).

Then G is binary with steps p and p+a. Indeed F(t) ≥ F(t−a) ≥ F(t−p),
so 0 ≤ G(t) ≤ F(t) ≤ 1. Write Δd F(t)=F(t)−F(t−d). Expansion gives

    Δp G(t)     = Δa F(t) + Δb F(t−p−a),
    Δ(p+a) G(t) = Δa F(t) + Δa F(t−p) + Δb F(t−p−2a).

All summands are nonnegative. In particular no disjointness assumption
about overlapping translates is needed.

Start with F₀(t)=1 for t≥0 and 0 otherwise, with steps (1,2).
Write u₀=1, u₁=3, u_{j+1}=2u_j+u_{j−1} for j≥1. Applying the
update r times gives steps (u_r, u_r+u_{r−1}) for r≥1, since at
step j the old a is u_{j−1} and the new p is u_j. Equivalently F_r(t)
is the sum through degree t of the coefficients of

    H_r(x) = ∏_{j=1}^r (1 − x^{u_{j−1}} + x^{u_j}).

This follows by shifting the partial sums under each multiplication,
starting with H₀=1. Put h_r = deg H_r = Σ_{j=1}^r u_j. Since H_r(1)=1,
F_r(t)=1 for t≥h_r and F_r(t)=0 for t<0. Hence every d≥h_r
is also a step (for t<d the subtracted value vanishes, otherwise
the first value is 1).

### PS2. Independent flips and exact number of represented classes

Fix r≥1. Choose k=u_r, k=u_r+u_{r−1}, or any integer k≥h_r.
Multiply H_r by L_k=1+x+⋯+x^{k−1}. The coefficient at t is
Δk F_r(t), which is binary by PS1. Its support has k elements by
evaluation at 1. Independently at each j permit either the original
trinomial or its reversal, replacing the middle exponent by
u_j−u_{j−1}. Write A_w for the resulting product including L_k,
indexed by a binary word w of length r. All have endpoints 0 and
D=k−1+h_r with coefficient one.

Every A_w(x)A_w(x⁻¹) is the same Laurent polynomial because reversing a
factor leaves its contribution unchanged. Its constant term is k from
the unflipped case. The coefficients c_t of any product are integers,
with Σ c_t² = k = Σ c_t. Since c(c−1)≥0 on the integers, each is 0
or 1. Thus all supports are k-point sets with identical directed
difference counts. This also gives identical cyclic ICVs on injective
reduction, by folding differences (including the usual halving for
antipodal pairs).

No two words agree as polynomials. Cancel L_k and the identical
initial factors in the integral domain Z[x]. At the first differing
position j only the unflipped side has coefficient −1 at u_{j−1}.
Indeed u_j>2u_{j−1}, and every later nonconstant exponent is larger
than u_{j−1}. Reversal complements all r bits since L_k is symmetric.
All minima are zero and all maxima are D, so the only possible line
isometries between supports are identity and reflection about D/2.
Hence exactly 2^{r−1} integer classes are represented.

### PS3. Exact separation throughout the no-wrap range for k=u_r

For general k as in PS2 and n>2D, the gap from D to 0 is uniquely
largest. Translations must fix its ordered endpoints and reflections
must exchange them, so all 2^{r−1} classes survive.

For k=u_r, r≥2, the sharper result is that for every n>D the
represented class count is 2^{r−1} except at n=3u_r, where it is
2^{r−2}. This is a count within the construction only.

For each word of length j put S_j=L_{u_j} H_j and
T_j=L_{u_j+u_{j−1}} H_j using the word's flips in H_j. At j=0
use S₀=1 and T₀=1+x. Let p=u_j, q=u_{j−1}, and write S,T for
the shorter word's products. If the last factor is unflipped,
the PS1 expansion (or direct multiplication) gives

    S_j = S + x^{p+q} T,
    T_j = S + x^p S + x^{p+2q} T.

These are disjoint unions of supports by PS2. For a flipped last
factor reflect the whole set, which complements the shorter word as
well, so bounds on gaps for the unflipped case suffice.

We claim S_j has a unique largest internal gap g_j=p+1−h_{j−1},
and T_j has no larger internal gap. For j=1 the supports in the
unflipped case are {0,4,5} and {0,3,5,6}, with g₁=4.
For j≥2 the bound increases strictly since
g_j−g_{j−1}=p−2q=u_{j−2}>0. The S block spans
[0,q−1+h_{j−1}], so the gap to the T block in S_j is exactly g_j.
The two blocks have smaller internal gaps by induction. In T_j the
first and second S blocks have initial points separated by p, and
the second S and final T by 2q<p. The possible gaps between their
spanning intervals are therefore at most p−(q−1+h_{j−1})<g_j.
Overlapping intervals cannot increase that bound on the union's
gaps beyond the largest gap inside either block, since all interval
endpoints are occupied. This proves the induction.

Choose the representative of each line class with unflipped last
factor. In the circle its distinguished internal gap is always
from q−1+h_{r−1} to p+q (now j=r), with p−q points in the
second block and q points in the first. The wrap gap equals g_r
exactly when n=D+g_r=3p. For n>3p the wrap gap is uniquely largest,
giving the general endpoint argument. For D<n<3p the internal gap is uniquely largest, so a
translation between representatives must be zero. A reflection
would identify the point lists read forwards and backwards after
cutting at that gap, each starting at zero. The forward list begins
with T and the backward list with the reversal of another S.
This is impossible by the following prefix test.

After either cut (internal or wrap), the first block in either
direction starts at zero and covers a span at least q, since
h_{r−1}≥1. The second block starts strictly after q. Thus through
degree q we see L_m B for m=q (S) or m=p−q (T), where B is some
shorter word product H_{r−1}, allowing reversal. Prefixes of different
types cannot match. Indeed through degree q−1 they determine B modulo
x^q by multiplication by 1−x. This determines its entire word by the
first-difference argument of PS2 (all distinguishing exponents are
at most u_{r−2}<q). With the same B, the T prefix exceeds the S
prefix by one at degree q, since p−q>q and B(0)=1.

For n=3p there are exactly two largest gaps. A translation interchanging
them would match opposite prefix types, as would a reflection preserving
both gaps individually. The only additional possibility is reflection
interchanging the gaps. Indeed the forward list from the internal cut
is T + x^{2p−q} S, precisely the reversal of the unflipped-last
representative with complemented shorter word, since
D−deg T=p+q and D−deg S=2p−q. Explicitly the reflection is
x ↦ q−1+h_{r−1}−x modulo 3p. It is determined by the two gap images
and pairs off the representatives without fixed points because r≥2. This proves the exceptional count.

Let λ=1+√2 and α=log(2)/log(λ) ≈ 0.78643970. The recurrence gives
u_r=(λ^{r+1}+(1−√2)^{r+1})/2 by checking the initial terms and
characteristic equation. Consequently u_r and h_r are both Θ(λ^r)
(the latter by geometric summation). For every k≥h₂=10 choose the
largest r with h_r≤k. Then k<h_{r+1}=O(λ^r), so
M_k(Z) ≥ 2^{r−1} = Ω(k^α), where M_k counts classes modulo line
isometries. For every n≥22 take k=u_r and the largest r with
3u_r<n. Now n≤3u_{r+1}=O(λ^r), so
M(n) ≥ 2^{r−1} = Ω(n^α) for all such moduli, including every prime.
The bounds improve the exponents of the December 7 CD2b construction
(about 0.7737 on a cardinality subsequence and 0.5579 for cyclic
moduli). The asymptotic comparison need not hold pointwise at small
sizes. Neither an upper bound nor the optimal exponent follows.

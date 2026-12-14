# PQ2 · Exact allowed sizes and sharp growth for the two-step construction

**[PROVED]** SC1–SC5 in-house after [independent review](2026-12-12-shift-classification-review.md).
The domain here is the following
explicit rule from [PS1](2026-12-12-pell-shadows.md). Start with H=1.
Let F(t) be the coefficient sum of H through degree t, zero at negative
t. Let E contain zero and all positive integers d such that
F(t) ≤ F(t+d) for every integer t. At each round choose **any two
distinct positive** a<b in E, put p=a+b, and multiply H by either
1−x^a+x^p or 1−x^b+x^p. Recompute E. There is no coprimality
assumption. SC4 shows that every successful product of these trinomials
and an interval polynomial has such a history after sorting.

## SC1. Exact recursion

The new set of steps is exactly

    E' = {0} ∪ (p + E).

Thus after r rounds of degrees p₁,…,pᵣ the allowed positive sizes
are the nonempty suffix sums of the degrees and every integer above
their total. These are exactly the k for which L_k H is binary, where
L_k=1+x+⋯+x^{k−1}. The answer does not depend on any flips.

### Setup and orientation

Every H here has constant and leading coefficient one and H(1)=1.
Its prefix F is binary by the two inequalities in PS1, interchanging
a,b if the other orientation is used. Consequently L_d H, whose
coefficient at t is F(t)−F(t−d), is binary exactly for positive d in E.
For such d write A_d for its support and set A₀ empty. A_d has size d
and contains 0. Flipping any factors preserves the Laurent product
H(x)H(x⁻¹), hence the sum of squares of the integer coefficients of
L_d H. Their sum is d, so they are binary iff the sum of squares is d,
by c(c−1)≥0. Thus E is orientation independent for a fixed sequence.
Also A_m−A_n, the set of differences of one point from each support,
is orientation independent since the cross product
L_m(x)L_n(x⁻¹)H(x)H(x⁻¹) is unchanged. Its support is invariant under
d ↦ m−n−d, by reversing both interval polynomials. We can therefore
use the orientation with middle exponent a throughout.

### Induction invariant on differences

Simultaneously with the step recursion prove these facts for all
positive m,n in the current E.

1. For d≥m, the difference d occurs in A_m−A_n iff d−m is **not** in E.
2. If m≠n, every integer strictly between −n and m occurs. If m=n
   is not the least positive step, every integer strictly between
   −m and m occurs. For m=n the least positive step we require only
   that 0 occurs.

By swapping m,n the first assertion also controls the negative end.
The base H=1 consists of ordinary intervals and E is all nonnegative
integers. One direction of assertion 1 always holds. If d=m+e with
e in E and y in A_n, then F(y)=1 implies F(y+e)=1. Thus y+d
cannot be in A_m, since membership would require F(y+d−m)=0.

### Update and outer differences

Call the old supports X=A_a and Y=A_b. For the new prefix G,

    G(t) = F(t) − F(t−a) + F(t−p),
    F(t−p) ≤ G(t) ≤ F(t).

Hence every p+s with s in E is a step of G, since G(t) ≤ F(t) ≤
F(t+s) ≤ G(t+p+s). Denote the new support at m=p+s by B_m.
Expanding G(t)−G(t−m) gives the disjoint union

    B_m = X ∪ (p + A_s) ∪ (m+a + Y).

Indeed the last summand contributes F(t−m−a)−F(t−m−p).
All contributions are binary and their sum is binary. The formula
also works for s=0.

For m=p+s, n=p+t with s,t in E, take d=m+z with z≥0. The last
block of B_m minus the first of B_n realizes d whenever z−a belongs
to Y−X. For 0<z<p this holds by assertion 2 since −a<z−a<b
and a≠b. For z≥p it holds whenever z−p is outside E by assertion 1.
Each such realization excludes z from the new step set by the general
necessary condition above (even m=n=p suffices). The remaining z
are 0 and p+E, already known steps. This proves the exact recursion
and assertion 1 for every new pair.

### Central differences

It remains to establish assertion 2. By swapping the two sizes and
negating differences we can take s≥t. By symmetry about (s−t)/2
it suffices to realize integers d with (s−t)/2 ≤ d < m. In particular
d≥0. We use Y−Y throughout its central interval since b>a makes b
nonminimal.

* Suppose s=t>0. Equal last blocks cover 0≤d<b via Y−Y. At d=b
  use the last block minus the middle block, giving
  s+a+(Y−A_s). The required b−s−a is strictly between −s and b,
  and assertion 2 applies even if s=b since b is nonminimal.
  For b<d<m use the middle minus the first, p+(A_s−X), since
  −a<d−p<s. The only possible exception to this reasoning is
  s=a minimal. In that case use s+a+(Y−A_s) again, which covers
  all a<d<m. When s=t=0 the new size p is minimal and 0 is automatic.

* Suppose s>t and write e=s−t. For d≤b we have −b<d−e<b unless
  d=b and e=2b, because 1≤e≤2d. Thus the last blocks suffice via
  e+(Y−Y). In the exceptional case s=t+2b. Use the middle of B_m
  minus the last of B_n, namely −t−a+(A_s−Y). The required
  b+t+a is positive and strictly less than s because a<b, and s>b.
* For s>t and b<d<m, p+(A_s−X) again suffices unless s=a minimal.
  In that case t=0, e=a. For b<d<p the last blocks suffice since
  −b<d−a<b. For d=p use 0 in X−X with the middle and first blocks.
  Finally for p<d<m, use the last minus the first, m+a+(Y−X).
  We need −a−(m−d) in Y−X. This follows by assertion 1 for X−Y
  since 0<m−d<a is smaller than the least positive old step.

This completes the simultaneous induction. The suffix description
follows by iterating E' with the stated initial E.

## SC2. What is optimal

Let p₀=1 for indexing. The least possible first degree is 3.
After j≥1 rounds the two smallest positive steps are p_j and
p_j+p_{j−1}, by SC1. Hence p_{j+1}≥2p_j+p_{j−1}. In particular
p_j≥u_j where u₀=1, u₁=3 and u_{j+1}=2u_j+u_{j−1}. Equality
at depth r forces the two smallest steps at every round, by the
strict increase of the recurrence in each argument. The Pell choices
attain equality. Both the minimum possible size k and the minimum
span k−1+Σp_j at fixed depth are thus attained by these choices.

For any fixed history of r≥1 pairs, each legal k gives 2^r distinct
supports sharing one integer difference multiset. In fact the first
differing factor after polynomial cancellation distinguishes words at
its smaller exponent a. Later smaller exponents are at least this
factor's degree p>a by SC1 and subsequent growth. Reversal complements
the word and all endpoints are fixed, so exactly 2^{r−1} line classes
occur. At size budget K≥3 the maximum **from a single such history**
over k≤K is therefore 2^{r−1} for the largest r with u_r≤K.
The same optimization for embedding without wrap in modulus n has
the necessary span constraint u_r−1+Σ_{j=1}^r u_j<n. On primes and r≥2
the extremal Pell choice realizes all these classes by PS3, since
3u_r is composite. The cyclic size budget here requires distinct
integer points in [0,n−1] before reduction.

Thus log(2)/log(1+√2) is the sharp growth exponent for this construction
under those budgets, using the growth calculation of PS3. It does not
bound other constructions, the number of additional classes in a fibre,
or combinations of different histories. In particular, it is not a
global upper bound for M(n) or M_k(Z).

## SC3. Recognition from a final product alone

Consider an ordered list of arbitrary trinomials with exponent pairs
0<a<b and degree p=a+b, allowing either orientation. Assume at each
position only the degree condition

    h ≤ p+b,     h = sum of all earlier degrees.

In particular it suffices that each degree be at least two thirds
of the earlier total. For such lists, **some** positive k yields a
binary final interval product iff the entire list obeys the two-step
rule. All working k are then given by SC1. In fact a successful list
has p>h at every round. We make no exclusion when the displayed
condition fails. No sorting is required by this statement.

First, for any integer polynomial J of degree D with J(1)=1, its
prefix sums R are binary iff some L_k J is binary. In the forward
direction use any k≥max(1,D). In the reverse direction the coefficient
differences R(t)−R(t−k) are nonnegative, so R is nondecreasing along
each residue class, from 0 to 1. Also, by the squared-norm argument
in SC1, if one orientation of the full list works then every orientation
works for that k.

Induct on list length. The empty list is immediate. Suppose the final
product works. Let H be the product before the last factor, F its
prefix sums. The last update with middle exponent a has binary prefix
G, and the variant with middle exponent b does too. For t<p,

    G(t) = F(t) − F(t−a) ≥ 0,

so induction from negative indices gives F(t)≥0 for t<p.
For t<b the variant equals F(t), whence F(t)≤1 for t<b.
The same two conclusions hold for the reversed H, since reversing
every earlier factor is permitted. Its prefix equals 1−F(h−1−t).
Thus F(t)≤1 for t≥h−p and F(t)≥0 for t≥h−b. As h≤p+b,
the ranges cover all indices for both inequalities. Hence F is binary.

By induction the earlier factors form a legal history. In addition a
is a step of F. Indeed F(t)≥F(t−a) holds for t<p as shown above.
For t≥p the variant with middle exponent b evaluated at t+b gives

    F(t+b) − F(t) + F(t−a) ≤ 1.

Here F(t+b)=1 since t+b≥p+b≥h. This proves the claimed step.
Every nonempty legal history has total degree strictly less than twice
its last degree, since successive degrees more than double by SC2.
That last degree is the smallest positive step by SC1, so h<2a.
The same inequality holds when h=0. Now p=a+b>2a>h.
The variant with middle exponent b gives F(t)≥F(t−b) for t<p,
and at t≥p this holds since F(t)=1. Both shifts are therefore legal,
completing the induction. Conversely the rule gives a binary prefix
by PS1 and hence a working interval product. This proves SC3.


**[COMPUTED]** Dropping the spacing condition and retaining the given
order fails. Take ((3,4),(1,2)). At the second round h=7>3+2,
so the order is outside SC3. The same polynomial is obtained by
commuting the factors into the legal order ((1,2),(3,4)), which works
at k=7. The given order would require positive steps 1 and 2 after
a degree-seven first update, contradicting SC1. SC4 below permits reordering.

[Reproduction](../results/2026-12-12-shift-classification/README.md)
and [Lean lemmas](2026-12-12-shift-classification.lean).

## SC4. Removing the spacing hypothesis by sorting

For an arbitrary finite multiset
of the trinomials of SC3, sort by the smaller middle exponent a of
each reciprocal pair (break ties arbitrarily). Some positive k makes
L_k times the product binary **iff the sorted list is a legal history**.
Every working k is given by SC1. The same holds for sorting by degree,
since the degrees in a legal history are strictly increasing. Thus SC2
is sharp for the classes represented by flips of a single product of
an interval polynomial and these signed trinomials, with no growth
assumption on their degrees.

### A short witness for mixed differences

Take a legal history and two positive steps x<y. For any integer
0≤d<y there is an orientation of the history and a point v in A_x
such that v+d is in A_y and v<x+d. For the empty history take v=0.
Otherwise let c<e be the last pair, q=c+e. Denote the supports
before that pair by C_i, and the degree sum before it by H.
We have H<2c by SC2 (also for H=0). Write x=q+t and y=q+s by SC1,
with s>t≥0 steps before that pair. Orient the last trinomial with
middle exponent e. Swapping the roles in the three-block identity gives

    A_x = C_e ∪ (q+C_t) ∪ (x+e+C_c),
    A_y = C_e ∪ (q+C_s) ∪ (y+e+C_c).

If d<e, use C_e−C_e. The central interval is covered because e is
nonminimal. Its witnessing pair v,v+d may be reflected by reversing
all earlier factors, which reflects C_e within [0,H+e−1]. Hence we
can take 2v≤H+e−1−d<2q and in particular v<x+d.
If e≤d<y, then −c≤d−q<s. Use C_s−C_e by its central interval,
since −c>−e and e is nonminimal even if s=e. This yields v in C_e
with v+d in q+C_s. Now v≤H+e−1<q+e≤x+d. This proves the witness.

### Necessity of the sorted order

Suppose some k works. By the first argument of SC3 the final prefix
is binary in every orientation. Process factors in the sorted order.
Inductively assume the processed prefix is legal. Let a<b be the next
pair. At any nonnegative index i<2a, the product of the remaining
factors contributes only its constant term and the individual negative
monomials. Indeed every remaining middle exponent is at least a and
every remaining degree is greater than 2a. Thus if the processed
prefix sums are G, the final prefix sum at i is

    G(i) − Σ_j G(i−m_j),

where m_j are the oriented middle exponents of the remaining factors,
including the next one. All summands subtracted are nonnegative.

If the processed prefix is nonempty, let its last pair be x<y and
p=x+y. Sorting gives a≥x. Suppose a<p. Apply the witness to the
history *before* that last pair with d=a−x, which lies in [0,y).
Use the resulting orientation and write F for its prefix sums. Apply
the pair x,y with middle exponent x, so G(i)=F(i)−F(i−x)+F(i−p).
Since v belongs to A_x, G(v)=1 (the first difference is one and G
is binary). Since v+d belongs to A_y, F(v+d)=1 and F(v+d−y)=0.
Consequently G(a+v)=F(a+v)−1=0 by binarity. But a+v<2a.
Orienting the next factor with middle exponent a now subtracts G(v)=1
from zero at a+v, impossible. Thus a≥p.

The processed degree sum h is now less than 2a by SC2, or is zero
for the empty prefix. At every 0≤i<h the displayed formula, with
the next factor oriented each way, forces both G(i)≥G(i−a) and
G(i)≥G(i−b). These also hold below zero and at or above h by the
constant tails. Hence both a,b are steps. This completes the induction,
excluding ties in the smaller exponents as well. Sufficiency follows
from SC1 and commutativity. All successful multisets have a unique
legal order since a legal history has strictly increasing smaller
exponents.

## SC5. Completeness of each constructed fibre

Fix a successful product A=L_k H
with r≥1 factors as above and D=k−1+deg H. Among *all* finite integer
sets with its directed difference counts there are exactly 2^{r−1}
classes up to translation and reflection. The same exact count holds
among *all* subsets of Z_n with its cyclic interval vector for n≥3D−1.
For r≥2 these are maximal Z-families in the sense of the program.
The statement concerns one fibre, not the maximum over fibres.

Translate an arbitrary integer partner to minimum zero and call its
indicator polynomial B. Its largest positive difference fixes the
degree D. Write P* for x^{deg P}P(x⁻¹). Equality of differences gives
AA*=BB*. We use only unique factorization of integer polynomials.
Every monic irreducible factor of A has constant coefficient ±1, and
in fact +1. A negative constant would force a positive real root,
impossible since A has nonnegative coefficients and constant one.
The same holds for B. Reversal thus permutes the relevant monic
irreducibles and preserves irreducibility by reversing any proposed
factorization. For a self-reciprocal irreducible the multiplicities
in A and B agree. For a pair exchanged by reversal the total
multiplicity agrees. Therefore B can be obtained by independently
reversing some occurrences of irreducible factors of A, even when
several occurrences lie in different displayed factors.

Group these occurrences back into the original L_k and the r signed
trinomials. Reversing any selection within a group preserves that
group's autocorrelation, degree, endpoint coefficients and value at 1.
For the L_k group the new coefficients sum to k and have sum of
squares k, so they are binary and fill all k positions. For a trinomial
group the sum of squares is three. After the two endpoint ones there
is just one nonzero interior coefficient, ±1. Evaluation at 1 forces
it to be −1. For middle position m the only positive lags below p
with nonzero correlation are m and p−m, counted with multiplicity.
Thus the new middle position must be a or b. All partners are
therefore obtained by the displayed whole-factor flips, which SC2
already counted without duplication up to reversal.

Finally let n≥3D−1. Since D≥5, n>2D. Every circular distance in the
fibre is at most D and exactly one unordered pair is at distance D
(the original endpoints).
Translate any one point to zero and represent the others within
[−D,D]. If two such representatives differed by more than D,
their separation would be at least n−D≥2D−1 and at most 2D.
Separation 2D requires both −D and D, giving two pairs at distance
D with zero. Separation 2D−1 requires n=3D−1, with an extreme at
distance D from zero and the two extremes themselves at circular
distance D. Both cases contradict uniqueness. Hence the representatives occupy an
interval of length at most D. Its ordinary distance multiset is the
given interval vector since D<n/2. The point count is fixed by the
total number of pairs since k≥3. These integer lifts are exactly the
partners just classified. Conversely all the constructed line classes
survive, since n>2D gives a unique largest wrap gap. This proves
completeness in the stated cyclic range. At smaller moduli PS3 counts
represented classes and does not by itself imply completeness.

**[COMPUTED]** The claim with only n>2D is false. For pairs
((1,2),(4,5)) and k=9 the set {0,3,5,6,13,16,17,19,20} has D=20.
At n=42 it shares its ICV with {0,1,3,4,6,7,20,32,35}. The latter has
largest cyclic gap 13, whereas both constructed classes have wrap gap
22. Exhaustive anchored search gives three classes at 42 and two
at 59. See [the inverse checks](../results/2026-12-12-shift-classification/fibres.json).

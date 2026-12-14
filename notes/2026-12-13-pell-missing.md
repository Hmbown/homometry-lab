# PQ4 · Absent gaps in the standard blocks

[Independent review](2026-12-13-pell-missing-review.md) ·
[Block definitions](2026-12-12-pell-shadows.md) ·
[ST2 expansions](2026-12-12-scaling.md)

**[PROVED] PM1.** Let h_i=Σ_{j=1}^i u_j,
p=u_d, q=u_{d−1}, d≥2. For A,B among S_d,T_d with the same
word, take k_A=p or p+q respectively. Among 1 through k_A+h_d−1
the positive differences A−B omit exactly

    k_A+h_d−h_i  for 1≤i≤d.

This support is independent of the word because the generating
function for A−B is L_{k_A}(x)L_{k_B}(1/x)H(x)H(1/x), invariant
under every factor flip. The sets also have 0 in common.

For d=2, the zero-word blocks are S₂={0,4,5,10,13,15,16}
and T₂={0,4,5,7,11,12,13,16,18,19}.
The missing positive differences are 7,14 for A=S₂ and 10,17
for A=T₂, for either B.

Induct using the zero word. Put h=h_{d−1}, r=u_{d−2}, and use S,T
for the previous blocks of diameters s=q+h−1 and t=p−q+h−1.
We have q<h<2q, p≤s+1, t<p+q by h≥q+r and the Pell recurrence. Indeed h−q=h_{d−2}<2r<q
by induction from h₁=3. The expansions give

    S_d = S ∪ (p+q+T),
    T_d = S ∪ (p+S) ∪ (p+2q+T).

Let k=k_A. In either case (k+q)+T sits in A and S sits in B.
For x>k up to k+h_d−1, the difference x−k−q runs from −q+1
to t. By induction T−S contains everything here except
(p−q)+h−h_i for i≤d−1. Hence this gives precisely the required
coverage above k, with possible holes starting at k+p. No other
pieces can fill these holes. Using any earlier piece of A allows
at most s for A=S_d or p+s for A=T_d, both below k+p as
q+h<2p and h<p. Using any later piece of B gives at most
k+q+t−p=k+h−1<k+p.

At x=k, the last piece of A against S would require −q in T−S,
absent by induction. If A=S_d, its initial S cannot give p in
S−S. At d=3 we have s=p−1, and for d≥4 we have the hole
p=q+h−h_{d−3}. If A=T_d its initial S is too short and p+S
would require q in S−S, absent. Against a later piece of B, all
earlier A pieces are too short. The last piece of A against the
possible p+S, p+q+T or p+2q+T would respectively require p−q in
T−S, p in T−T, or p+q in T−T. The first two are induction holes
with i=d−1 and i=d−2, while p+q>t.

For x<k and A=T_d, the two S pieces against S suffice. For
p≤x<p+q we have 0≤x−p<q. For 0<x<p, if x and p−x were
both missing in S−S, then 2h−h_i−h_j=r for some i,j≤d−1.
But each summand h−h_i is zero or at least q>r.

For x<p and A=S_d, we have S−S and p+q+T−S. The value q is
filled by (p+q+T) minus p+S if B=T_d or by T−T if B=S_d.
Below q, S−S already suffices. For q<x<p we have p+q−x≤p−1≤s.
If both miss x, then x=q+h−h_i=p−h+h_j by induction. Thus
2h−h_i−h_j=q+r, so one summand is zero and the other q+r,
forcing x=q or p. This completes the induction.

## Application to triples crossing the join

**[PROVED] PM2.** On the first prime circle
at depth d≥2 write D=p+h_d−1 and δ=n−D. Suppose a specified triple
has a cyclic gap g which is absent as a positive line difference
of S_d. Its circular count equals the line count for the two remaining
gaps, with reversal allowed. Indeed, every circular occurrence ordered
in [0,D] must cut at g, since a retained gap g would be an impossible
line difference. Conversely every occurrence with the remaining
two gaps has closing gap g. This counts subsets, so equal gaps require
no multiplicity. If g occurs twice, both counts vanish.

Of these absent-gap queries, only g=p or g=2p can possibly separate
a word from its complement on the lower d−1 bits. Indeed if g>D then
n−g<δ. Otherwise by PM1 the remaining missing values after p and 2p
start at 2p+q if any remain. Then n−g≤h_{d−1}−q−1+δ<q+δ
since h_{d−1}<2q. The circular span is at most n−g. On these primes
δ≤3p−D by [RP1](2026-12-12-pell-repair.md), since for d≥4 the RP1 bound b satisfies
3p−D−b=q+1−2u_{d−3}>0. For d=2,3 use (D,n)=(16,17),(43,47).
Thus [ST3](2026-12-12-scaling.md) gives equality of the two counts.
This is only a necessary condition within this class of queries.
It gives no impossibility result for general triples.

Run the direct finite checks from the repository root.

    PYTHONPATH=. python results/2026-12-13-pell-join/missing.py

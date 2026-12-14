# PQ4 · A uniform shortest triple and the S20 repair

**[PROVED]** RP1 and RP2 after [independent attacks](2026-12-12-pell-repair-review.md).
[Finite results](../results/2026-12-12-pell-repair/README.md). No priority claim.
As in [ST3](2026-12-12-scaling.md), the unknown is a standard Pell
support S_d. Reflection complements all d bits. Fix the highest bit
to zero and index the remaining words by 0 through 2^(d−1)−1.
A reading is the number of distinct copies of an ordinary triple
up to translation and reflection. The two shapes must be fixed before
either answer arrives. This is a promise on the candidate list.

## RP1 · One specified triple separates all complementary pairs

Write p=u_d, q=u_(d−1), r=u_(d−2), D=diameter and g=3p−D. Take
d≥2. On the line set δ=g. On the first prime circle n>D put
δ=min(g,n−D). Then the single triple

    {0, q−r, q+δ}

distinguishes w from its bitwise complement v among the lower d−1
bits **simultaneously for every w**. Its span is minimum for each
such pair. The absolute difference between their readings is 1 or 2.
This strengthens the ST3 quantifiers. It does not say that the
readings of two candidates from different pairs must differ.

### Isolating the comparison

By ST3 no shorter span works. Its proof also describes everything
which can fail to cancel at equality. All within-block occurrences
and all crossings with both endpoints less than q steps from the
gap are paired by reflection. At the nearer gap the only remaining
extreme pair has one endpoint q steps into T and the other on the
border of S, since the S and T prefixes at q are 0 and 1. This
statement applies with complemented words at the wrap gap. The wrap and
internal gaps do not tie since 3p is composite. On the line there
is only the internal gap.

Measure the interior position from the T endpoint towards S.
Positions q−r and r+δ are permitted by the two orientations.
The first reads T at index r counting outward from the gap. The
second, if different, reads T at index j=q−r−δ when j≥0, or is
in the empty gap when j<0. An index zero means the bordering T
point, present for both words. Every index used here is less than q,
where the T and S prefixes coincide. Thus for the two words the
only uncancelled difference is the sum of the prefix differences
at r and possibly j, up to an overall sign. If j=r count it once.

### The two prefix entries

Assume the highest bit of w is zero. At index r the prefix of S_(d−1)
for w has value 0 and that for v has value 1. Indeed the former
starts with S_(d−2) and the latter with T_(d−2). For every common
choice of still lower bits, the T coefficient at r exceeds the S
coefficient by one by the geometric-sum formulas and both are binary.
For d=2 use S₀={0}, T₀={0,1} directly. This proves the claim at r
even though w and v use different lower bits.

On the line j=q−r−g<0. For d=2 this follows directly, and for
d≥3 we have q−g=Σ_{i=1}^{d−3}u_i−1<r by the recurrence.
The prime case d=2 gives j=r and d=3 gives j=0.

For d≥4 put s=u_(d−3), t=u_(d−4), H_s=Σ_{i=1}^{d−3}u_i and
b=2s−H_s. We show below that δ≤b on the first prime circle.
Here r=2s+t, q=2r+s, so j=r+s−δ is less than r+s and at
least s+t+H_s. For w the prefix begins with S_(d−2).
If that block starts with S_(d−3), its next piece starts at r+s.
If it starts with T_(d−3), the next piece starts at 2r−s>r+s.
The initial piece in either case has width (diameter plus one) at most s+t+H_s.
Thus w has coefficient **zero** at j. The second comparison can
only reinforce the strict difference at r or leave it unchanged.
This proves the assertion with no assumption on the other bits.

### Prime gap check

The recurrence gives H_s=(3s+t)/2−2, hence b=(s−t)/2+2>s/4.
Also p=12s+5t<15s, and D=(5p+q)/2−3<3p<45s.
For d≥16, D≥4,351,728 and log D>12. By P. Dusart,
[Estimates of Some Functions Over Primes without R.H.](https://arxiv.org/pdf/1002.0442),
Proposition 6.8, the next prime is at most D+D/(25 log²D).
This is used only above 3.8 million, avoiding the smaller cutoff
discrepancy between proposition and proof. Therefore n−D<s/4.
For d=4 through 15 direct integer trial division gives

| d | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| n−D | 1 | 4 | 3 | 8 | 1 | 2 | 1 | 10 | 11 | 4 | 17 | 54 |
| b | 3 | 4 | 7 | 14 | 31 | 72 | 171 | 410 | 987 | 2380 | 5743 | 13862 |

The elementary identities follow by induction from u₀=1, u₁=3,
u_(i+1)=2u_i+u_(i−1). For the two smallest depths, (D,n) is
(16,17) and (43,47). No prime gap estimate is needed for the line.

## RP2 · An obstruction to recipes with simple Pell gaps

Fix d≥13 and n>D. Write
e=n−(5p+q)/2=n−D−3 and suppose |e|≤99 with
|e| outside {3,44,45,54,55,96}. Call a gap eligible if it can
be written Ap+Bq for integers A,B with

    |B| ≤ max(11, floor(p/12000)).

Even querying **all** triples with at least two eligible cyclic gaps
cannot distinguish the full standard family. More precisely, for each
such e there are two different five-bit suffixes (the low bits) giving
identical answers whenever all higher bits are shared. On the first prime circles at S20
and S21 (e=40 and 43), suffixes 0 and 1 work. Since the highest bit is fixed, these
are inequivalent by PS3 (n≠3p since 3p−D=g>102). For n=3p
the issue would instead be actual identification of representatives.

This excludes an entire class of proposed recursions, not the two-count
conjecture. It gives a necessary condition on a successful pair. At
least one of its shapes must have **two ineligible gaps**. The exceptions
in e are limitations of the certificate. We do not assume prime gaps
are bounded for arbitrary d.

### Lifting and propagation

By rotation and reflection write the shape as 0,a,a+b with a and b
eligible. Count either orientation by intersecting three translated S
blocks, with offsets of one sign and the two nonzero offsets optionally
shifted back by one modulus. This covers all lifts since D<n. Every
relative displacement has the form Ap+Bq, |B|≤2M, or that expression
plus or minus n, where M is the eligibility bound. At least two of
the three blocks have the same lift. The number of distinct copies
is obtained by summing the orientation counts and dividing by the
shape's stabilizer size, the same divisor for both words.

At a lower level j write P=u_j, Q=u_(j−1). Relative displacements
stay in one of two forms

    AP+BQ                              (denominator k=1)
    (AP+BQ)/2 ± e, A and B odd          (denominator k=2).

Indeed split the blocks by ST2 with child offsets iP+j'Q and lP+mQ.
Using P=2Q+u_(j−2), the next coefficients, with unchanged error, are

    Y=A+k(l−i),     X=2Y+B+k(m−j').

Parity is preserved for k=2. Initially |B|≤1+4M in the second
case. We only need branches with nonempty intersections. Throughout
levels j≥5, Q/P lies in [1/3,3/7] by the recurrence and both block
widths are ≤(5P+3Q)/2−2 < 22P/7. Thus

    |A+B Q/P| < 22/7 for k=1 and < 58/7 for k=2

since |e|≤99≤P. It is safe to discard a state if the range of
21A+Bz on 7≤z≤9 does not intersect (−66,66) or (−174,174)
respectively.

The coefficient contraction is |Y|≤(Q/P)|B|+36/7 or
|Y|≤(Q/P)|B|+86/7 respectively, since |l−i|≤2. Iteration from
the root gives bounds (u_j/p)|B_initial|+9 or
(u_j/p)|B_initial|+21.5 by telescoping and a geometric series
of ratio 3/7. At j=10 integer states have |B|≤11 since
u_10=8119, p≥114243 and 8119·max(22/114243,2/12000)+9<11.
For odd states at j=13, separate d=13, where there are
no transitions and |B|≤45 initially. For d≥14 we have p≥275807
and M=floor(p/12000). Thus at level 13
|B|≤114243·(1/275807+4/12000)+21.5<61.
The displacement bounds now give |A|≤10 and |A|≤41 respectively.

### Finite certificate at level five

The [state computation](../src/pell_gap_obstruction.py) begins in these
two boxes and applies the displayed transition independently to every
edge at each step, trying both flips. It permits extra states by ignoring
consistency between edges. This cannot discard any possible triple.
The state includes the two block types, each S or T. Sizes including
the starting boxes after pruning are

    integer    620 274 128 62 34 24
    odd       2408 960 400 182 92 54 44 36 32.

At level five P=99 and Q=41. If two constraints are identical, the
triple reduces to a pair intersection. Its size is independent of all
five low bits, since the mixed correlation polynomial of any two types
is L_i(X)L_j(X⁻¹) H(X)H(X⁻¹), invariant under factor reversal.
If the integer pair has empty intersection for every five-bit word it
contributes zero. Orient remaining integer edges (A,B,s,t) by
(A,B,s)>(0,0,t), where types S=0 and T=1. Explicitly checking all
32 words leaves

    (0,0,1,0), (0,1,1,0), (1,0,1,1), (1,1,0,0).

There is no all-integer triangle on these edges. In lexicographic
order on (formal position coefficients, negative type), two successive
edges would have to sum to a third with compatible types. None do.
Formal positions are consistent because the root coordinates and all
child translations were chosen consistently before taking differences.

Otherwise the two remaining edges are odd, with the same sign of e
when directed toward the third block. For integer edge (A,B,s,t)
and first odd edge (C,E,s,v) require (C−2A,E−2B,t,v) among the
odd states. This leaves 30 triples. For each low word take the 60
intersection sizes (both signs) of

    block s,  99A+41B + block t,  (99C+41E)/2 ± e + block v.

The [lookup table](../results/2026-12-12-pell-repair/obstruction.json)
records a repeated row for each allowed |e|. Equality on this entire
list implies equality at the root by summing all selected intersections
for the shared higher bits. In particular the certificate is simultaneous
over all shapes in the statement. No inference is made from a nonrepeated
lookup table.

# PQ4 · Sharp circle cutoff for the line panel

**[PROVED] PSH1.** Assume [PL1](2026-12-13-pell-line.md).
For the standard S list at depth d≥3 put p=u_d, q=u_{d−1},
A=(p−q)/2, B=(p+q)/2, and let D be the diameter. For each m in
{A,B} count the ordinary T/I copies of {0,m−3,2m}. At every circle
order n≥D+B+3=3p+q these two counts agree with their line values, hence
recover the word with its top bit fixed to zero.

For every d≥6 this cutoff is sharp for **this panel**. At n=D+B+2
it fails. This says nothing about other panels at that order, or
whether the same panel can succeed at some smaller orders. The
first-prime question remains separate.

[Adversarial review and scope](2026-12-13-pell-review.md)

## Prefix coefficients

Write j=d−1, P=u_j, Q=u_{j−1}, h_i=Σ_{k=1}^i u_k. Then
h_j=(3P+Q)/2−2=B−2 and D=2p+h_j−1. Fix any j-bit word w. Denote its signed
product by H_j, and its cumulative coefficients by C_j(t), with
zero values for negative t. The analogous notation at a smaller
level uses the low bits of w. By [PS2](2026-12-12-pell-shadows.md)
these cumulative values are binary, as seen by multiplying by
a geometric sum of length greater than both t and the degree.
The S_j and T_j indicators are respectively

    C_j(t)−C_j(t−P),   C_j(t)−C_j(t−P−Q).

Both vanish at h_j−1 since H_j is monic with H_j(1)=1, giving
C_j(h_j−1)=0, and the indicators are nonnegative. At h_j the
indicators are 1−a_j and 1−b_j where

    a_i=C_i(h_i−u_i),      b_i=C_i(h_i−u_i−u_{i−1}).

The initial pair is (1,0) at i=1 for either bit. On adding a new
highest bit at level i≥2 the updates from (a,b) are

    bit 0     (1−a, a)
    bit 1     (1−b, a).

Indeed, write R=u_{i−1}, U=u_{i−2}. The index for a_i is
h_{i−1}=(3R+U)/2−2<u_i. The new positive term at u_i cannot
contribute there. The negative term subtracts the old cumulative
value at h_{i−1}−R or h_{i−1}−R−U according to the bit. For b_i
the index h_{i−1}−R<R precedes either negative term.

The full S_d word starts with S_j(w) and, read backwards, starts
with T_j(v), where v denotes the j-bit complement of w, by
[ST2](2026-12-12-scaling.md). These formulas cover all positions
through h_j since the next blocks start at p+q and 2p−q,
respectively, both larger than h_j. Write L and R for these
two inward indicators. In particular

    L(h_j−1)=R(h_j−1)=0,
    L(h_j)=1−a_j(w),        R(h_j)=1−b_j(v),
    L(1)=w mod 2,           R(1)=1−L(1).

The last line follows from the first factor, whose negative exponent
is 1 or 2, since P>1.

## The two other cuts

For n≥D+B+2 and either m, the cyclic gaps are m−3, m+3 and n−2m.
They are distinct, with the third largest since D−2B=2p−2B+h_j−1>1.
Thus the shape has trivial stabilizer and each distinct copy has a
unique increasing order in [0,D]. Cutting at its third gap gives
precisely the line copies. Cutting instead at either short gap g
requires span n−g≤D. This is impossible for m=A since B−A=q>1,
and for m=B the only possible short gap is B+3.

For such an extra copy let x be the left endpoint, z the distance
of the right endpoint from D. Then

    x+z=D+B+3−n,

and the middle point must lie B−3=h_j−1 steps from either endpoint.
For n>D+B+3 the right side is negative. At equality x=z=0 and both
middle positions are absent. This proves the transfer including equality.

At n=D+B+2 we have x+z=1. A middle point measured from the
endpoint at 0 or D is still absent. The alternative is at inward
index h_j from the same side as the endpoint at inward index 1.
The endpoints 0 and D are always present. Thus the first reading
is unchanged and the second increases by exactly

    E_j(w)=L(1)L(h_j)+R(1)R(h_j).

## Recurring collisions

**[COMPUTED]** The following four base cases use direct support
counts on the line and on the circle. The second word in each row
has E_j=1 and the first has E_j=0.

| d | n | words | first line pair | second line pair | shared circle pair |
|---:|---:|---|---|---|---|
| 6 | 815 | 6, 7 | (21,50) | (21,49) | (21,50) |
| 7 | 1969 | 10, 11 | (48,129) | (48,128) | (48,129) |
| 8 | 4755 | 56, 59 | (103,308) | (103,307) | (103,308) |
| 9 | 11481 | 22, 23 | (295,738) | (295,737) | (295,738) |

Keep each word index fixed and increase d by four. This appends
four high zero bits to w. The first coordinate a_j(w) is unchanged
after four applications of a↦1−a. On the complemented word four
new high ones act by (a,b)↦(1−b,a), whose fourth power is the
identity. Hence E_j is unchanged. By PL1, differences in the
three internal coordinates transform under each high zero by
minus the transposition of coordinates two and three. Four steps
preserve the differences, and the readout on differences is always
(−Δt₂,Δt₃). The difference between the two words' line readings is therefore
unchanged. This establishes the collision for every d≥6 by induction
in the four residue classes. The indices remain inequivalent by
[PS3](2026-12-12-pell-shadows.md), since D+B+2=3p+q−1>3p.

From the repository root run

    PYTHONPATH=. python results/2026-12-13-pell-sharp/check.py

The replay checks the base cases and a finite sample of transfers.
The periodicity argument supplies the unbounded step.

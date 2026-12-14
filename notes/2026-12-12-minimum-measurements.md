# PQ4 · How much more than the distances?

**[PROVED]** MM1, MM3 and the reductions in MM2 after [adversarial review](2026-12-12-minimum-measurements-review.md).
**[COMPUTED]** MM2 uses [finite certificates](../results/2026-12-12-minimum-measurements/README.md).
No priority claim. Throughout, the interval vector and cardinality are already
known. Arrangements are identified up to translation and reflection (T/I).

## MM1 · A general decision rule

Let C be a finite family of distinct classes. A fixed list of invariant
measurements identifies the unknown class iff every unordered pair from C
gets different answers to at least one measurement. Indeed an uncovered
pair has the same transcript, and conversely two classes matching the same
transcript give such a pair. Thus each available measurement covers a subset
of the pairs, and minimizing the panel size is a finite set cover problem
after identifying duplicate cover sets.
At worst h binary answers, even chosen adaptively, give at most 2^h leaves
by induction on h. For one exact scalar there is no such bit bound unless
its alphabet or precision is specified.

For factor choices indexed by all d-bit words (d≥1) modulo simultaneous complement,
suppose each binary query returns the XOR (different or same) of two specified
bits, possibly negated. A fixed panel works iff its graph on d positions is
connected. If disconnected, flip one component. Every answer stays the same
and this is neither identity nor global complement. If connected, set one
bit to zero by complementing if necessary. Read the remaining bits along a
spanning tree by XOR with the known parent's bit. Thus d−1 edge answers
suffice whenever a connected menu exists, optimal even against adaptive
arbitrary binary questions since there are 2^(d−1) classes. This criterion
does not guarantee that motif thresholds realizing those edges exist.

## MM2 · Exact counts and thresholds at depth eight

Take the [Pell construction](2026-12-12-pell-shadows.md) at depth 8.
Word w in 0..127 fixes bit 7 to zero. The support consists of the nonzero
coefficients of

    (1 + X + ... + X^1392) ∏_{i=0}^7 (1 − X^t_i + X^u_(i+1))

with u = (1,3,7,17,41,99,239,577,1393), t_i = u_i for bit 0
and u_(i+1)−u_i for bit 1. Complement reverses the polynomial.
All words give the same distances since each reversed factor has unchanged
autocorrelation. We restrict to these 128 candidates on the 3769-circle,
or on the line with diameter D = 3768. The separating panels themselves
certify that these representatives are pairwise inequivalent.

One count for gaps (a,b) means the number of distinct three-element subsets
of the unknown set congruent to {0,a,a+b}, including the reflected orientation.
With f the indicator extended periodically or by zero, sum

    f(x) f(x+a+b) (f(x+a) + f(x+b))

over x in the support. This counts both orientations once per allowed
translation. A nonzero translation cannot stabilize three points on a
prime circle of order >3 or on the line. The two orientations give the
same orbit exactly when a=b on the line or any two of a,b,n−a−b agree
on the circle (rotation and reversal permute the three gaps arbitrarily).
Then divide by two. For testing ties the divisor is immaterial.

**[COMPUTED]** The two columns below have no repeated row
in their respective geometries. The listed shapes are specified by offsets.

| Geometry | First | Second | Single shapes exhausted |
|---|---|---|---:|
| 3769 | {0,903,1840} | {0,109,2299} | 1,183,780 |
| line | {0,394,2229} | {0,764,1578} | 3,549,456 |

For a single column the circle representatives are exactly 1≤a≤b≤n−a−b.
For the line use 1≤a≤b, a+b≤D. All longer shapes have zero count.
[scan.py](../results/2026-12-12-minimum-measurements/scan.py) rejects each
column at the first repeated answer. Independently, recheck.py orders by
s=a+b with max(1,2s−n)≤a≤floor(s/2) on the circle (lower bound 1 on the
line), counts from the middle point, and visits the words backwards.
Evaluation of the displayed polynomial at 2 reads off its binary coefficients
without carries by the Pell construction. A tie for every column plus the
displayed witnesses establishes the two-count minimum by finite computation.
For n>2D the line answers transfer to these embedded supports. Each occurring
triple has a unique circular gap >D and deleting it recovers the line
shape up to reversal. Other circular shapes have zero count. This argument
does not itself exclude additional partners. At n≥11303 the earlier SC5
and line classification also give exhaustiveness.

**[COMPUTED]** The seven threshold tests in the accompanying
certificate implement tree edges from MM1 on all 128 words, separately in
each geometry. The rule is (count ≥ T) XOR invert. Each edge records the
largest low answer L and smallest high answer H. For errors of absolute
value at most e, L+e<T≤H−e keeps both decisions correct. No probability
or independence assumption is needed. The edge search only optimizes
over this menu of 2,775 patterns. Start with 1 through 6 and add all
sums and positive differences of two distinct entries of (0,u₀,…,u₈).
Use every pair a<b in that set with a+b≤3768. Neither all four-point shapes nor all larger
motifs have been exhausted.

## MM3 · One exact real number for every odd prime circle

Let p be an odd prime. For a subset A of size 0<k<p, put
F_A(j)=∑_{x∈A} exp(2πijx/p). Fix **any** j nonzero modulo p. Then the
interval vector and k together with the single additional real number

    R_j(A) = Re(F_A(j)^2 conjugate(F_A(2j)))

determine A up to T/I. Thus the minimum number of such exact scalars
is one on any ambiguous fibre and zero on a singleton. This is a weighted
cubic measurement using two frequencies. Ordinary intensity readings do
not supply its phase. Exact algebraic equality is essential to this argument.

Proof. Translation cancels in the product and reflection conjugates it.
The interval vector fixes the number of ordered pairs of each nonzero
difference (one of either sign per unordered pair at that distance).
Thus the magnitudes |F_A(l)| are known by expanding their squares, with
k on the diagonal. The complex cubic product has known magnitude, so
matching real parts imply equality or conjugacy. Reflect the second
candidate B if necessary to obtain equality.

Write ζ=exp(2πij/p) and use the same letters A,B for indicator polynomials
of degree ≤p−1. Neither vanishes at ζ since its minimal polynomial is
1+X+...+X^(p−1), and the coefficients are not constant. The same applies
at ζ². Put r=B(ζ)/A(ζ) in K=Q(ζ). The automorphism σ sending ζ to ζ²
is defined since p is odd. Both r and σ(r) have modulus 1 by the known
magnitudes. Dividing the equal products gives r² conjugate(σ(r))=1,
hence σ(r)=r². Iteration through the finite order h of σ yields
r^(2^h−1)=1. In particular its order t is odd.

K contains a primitive root of order m=lcm(t,p), because the subgroup of
complex roots generated by r and ζ is cyclic and has order m. By the
standard cyclotomic irreducibility theorem φ(m)≤[K:Q]=p−1.
Writing m=p^a b with (b,p)=1 gives p^(a−1)φ(b)≤1. Thus a=1 and
b=1 since b is odd. So r=ζ^s. Reduce X^s A modulo X^p−1 to the
indicator polynomial of the translated set. Its difference from B vanishes
at ζ and has degree ≤p−1, hence is a constant multiple of the minimal
polynomial. The difference evaluates to zero at 1 by equal cardinalities,
forcing that constant to vanish. This proves the assertion.

Equivalently R_j sums cos(2πj(x+y−2z)/p) over ordered triples x,y,z.
Terms with repeated indices are determined by k and pair distances. On
distinct indices the sum over all six orders depends only on the T/I
shape. Hence the full unordered triple counts suffice too. This corollary
does not turn the weighted sum into a single ordinary motif count. The
proof gives neither a uniform noise margin nor an efficient inverse.

## Finite precision at 3769

**[COMPUTED]** For this list choose j=98 after exploring
frequencies. The statistic is unnormalized as defined above. Evaluate
F at 98 and 196 by the factor product, with the initial block evaluated
as a geometric sum. Using mpmath interval arithmetic at 35 decimal digits,
require strict inclusion of 1000R in an integer interval (r−1,r+1) for
each word. The [intervals](../results/2026-12-12-minimum-measurements/spectrum.csv)
in sorted order have minimum inter-interval distance 44556 thousandths
(words 33 and 67). Direct FFT on the indicators independently lands inside
every recorded interval. With an absolute readout error ≤22, the enlarged
intervals are still disjoint since 2·22 < 44.556. This is a computational
bound conditional on the interval arithmetic, only for these 128 and on
the final scalar. No bound for separate input phase errors is implied.

**[COMPUTED]** Two four-point counts also separate on the
circle. The offsets are {0,682,1590,2673} and {0,51,2119,2660}. Direct
enumeration of the 7538 distinct translates and reflected translates per
pattern checks the two bitwise counts. This is only an upper bound.

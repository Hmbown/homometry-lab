# Fresh-context attacks on SC1–SC3

Three independent readers attacked the proofs. This is an in-house review.

## SC1–SC2

The first reader recomputed the three-block decomposition, including
the empty middle block. The outer difference witnesses at m=n=p
exclude the proposed nonsteps without presuming the recursion.
The symmetry d ↦ m−n−d acts on the cross-correlation support because
the shared H contributes its autocorrelation. The minimum-step
diagonal must be exempted from full central coverage. For example
at depth one the set {0,4,5} misses difference two.

The reader challenged the seams d=b, e=2b and s=t=a minimal, then
checked s=a minimal with t=0 separately on either side of d=p. The
last subcase invokes the old outer assertion in the reversed order.
The strict recurrence uses p₀=1 at the first transition. The prime
conclusion uses the earlier PS3 gap proof, whose exceptional modulus
is composite. The only wording change was making the starting index
of the degree sum explicit.

An independent enumeration reached 5,282 nonempty oriented histories
of total degree at most 35 and checked 187,242 ordered pairs including
the root and sizes through h+4. The checked-in reproduction matches
both counts. The reader also tested the earlier cyclic boundary through
depth five. No mathematical defect was reported.

## SC3 and the implementation

The second reader checked the reverse-prefix identity at h=p+b,
in particular t=b, t=p and F(h)=1. The induction is legitimate because
spacing on a prefix is inherited and the working k can change. The
norm argument for reversing factors applies before binary prefixes are
established. The strict ratio h<2a relies on SC2 only after recovering
the legal earlier history. The second reader also rechecked the SC1
exceptional cases and API. No correction was required.

The second reader enumerated bounded ordered lists separately and
checked orientations by direct convolution. The independent attack
also highlighted a scope failure. Reversing the order of the first
two Pell factors leaves the product unchanged but invalidates the
history. This is now covered by a regression test. The checked-in
SC3 replay uses total degree at most 19 and includes the equality seam.

## SC4 and SC5

The SC3 reviewer proposed sorting by the smaller exponent. A third
reader independently attacked the resulting written SC4 proof. The
low-difference branch can reflect the earlier factors while retaining
the chosen last orientation. At d=e the required lower difference
is −c, strictly above −e, even when s=e. Ties give d=0 and still
force a negative coefficient before any two remaining monomials can
contribute. No flaw was found. That reader also checked both sorting
orders on a finite multiset enumeration and tested the short witnesses
directly. The archived comparison below tests arbitrary orders without
assuming either sorting criterion.

The first reader separately attacked SC5, checking repeated factors,
preservation of the individual group norms and the distinction between
recovering a group and uniquely assigning its irreducible occurrences.
The original range n>3D was improved on the reader's suggestion by
using the unique pair at distance D. The reader re-read the revision
including separations 2D and 2D−1 and found no flaw. Their challenge
to n>2D produced the n=42 counterexample. Our independent exhaustive
search using the reference ICV and dihedral normalization confirmed it.

## Scope after review

**[PROVED]** SC1–SC5 as written. Lean checks the block inequalities
and the recovery of the preceding binary prefix and smaller step under
the stated hypotheses. It also checks the witness bound and cyclic
endpoint inequalities. The polynomial identities, full induction and
asymptotic corollary are written proofs. External review and priority
remain open. [Proof](2026-12-12-shift-classification.md) ·
[Reproduction](../results/2026-12-12-shift-classification/README.md)

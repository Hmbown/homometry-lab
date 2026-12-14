import Std
namespace PellAnatomy

-- PA1. The widest block has width P+Q+H, before a pending offset.
theorem prune (P Q H shift sep : Int) (ratio : 7*Q ≤ 3*P)
    (degree : 2*H = 3*P+Q-4) (pending : 3*shift ≤ 2*P)
    (far : 21*sep ≥ 80*P) : P+Q+H+shift < sep := by
  omega

-- PA2. A sum of at most this many crossing pairs cannot bridge one step.
theorem seam (p q r s count : Int) (hp : p=2*q+r) (hq : q=2*r+s)
    (order : s<r) (pairs : 2*count ≤ 2*(r+s)+q+r) : count < p-q := by
  omega

-- PA3. Lower bounds for the consecutive differences at h >= 10.
-- Replace F(h-1),F(h) by their lower bounds 34,55 in nonnegative terms.
theorem gaps (p q u v : Int) (pos : p>0) (lo : p≤3*q)
    (hi : 7*q≤3*p) (hu : 2*u=p+q) (hv : v=p-q) :
    let cap := 2*(9*p+3*q)
    55*v > cap ∧ 34*u > cap ∧ 2*u-v ≥ 0 ∧ 68*q > cap ∧ 3*q-p ≥ 0 := by
  dsimp
  omega
end PellAnatomy

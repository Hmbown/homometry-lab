import Std

namespace PellMissing

-- Each offset h-h_i is zero or at least q. Two such offsets
-- cannot sum to r, and the middle value q+r forces an endpoint.
theorem holes (a b q r : Int) (small : 0 < r ∧ r < q)
    (ha : a = 0 ∨ q ≤ a) (hb : b = 0 ∨ q ≤ b) :
    a+b ≠ r ∧ (a+b=q+r → a=0 ∨ b=0) := by omega

theorem span (n p q h g : Int) (upper : h < 2*q) (gap : g ≥ 2*p+q) :
    n-g < q+(n-(2*p+h-1)) := by omega

theorem primeBound (p q r s H : Int) (h1 : p = 2*q+r)
    (h2 : q = 2*r+s) (h3 : 0 < s ∧ s < r) :
    2*s-H < 3*p - (2*p+q+r+H-1) := by omega
end PellMissing

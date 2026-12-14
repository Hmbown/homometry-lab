import Std

/- TA2. Strip lift after reduction modulo m and cancellation of the unit u.
   'carry' is the multiple left by that congruence. -/
namespace ThirdArrangement

theorem strip_lift (m a b d carry : Int) (large : 21 < m)
    (ha : -7 ≤ a ∧ a ≤ 7) (hb : -7 ≤ b ∧ b ≤ 7)
    (hd : -7 ≤ d ∧ d ≤ 7) (eq : a-b-d = carry*m) : a-b = d := by
  by_cases pos : 0 < carry
  · have lower := Int.mul_le_mul_of_nonneg_right (show 1 ≤ carry by omega)
      (show 0 ≤ m by omega)
    omega
  by_cases neg : carry < 0
  · have upper := Int.mul_le_mul_of_nonneg_right (show carry ≤ -1 by omega)
      (show 0 ≤ m by omega)
    omega
  have : carry = 0 := by omega
  rw [this, Int.zero_mul] at eq
  omega

theorem projected_profiles (s d t : Nat)
    (points : s+2*d+3*t = 9) (squares : s+4*d+9*t = 15) :
    (s = 6 ∧ d = 0 ∧ t = 1) ∨ (s = 3 ∧ d = 3 ∧ t = 0) := by omega

theorem row_involution (i j : Int) : -i-(-i-j) = j := by omega

theorem gap_separation (m : Int) (large : 8 ≤ m) :
    max 4 (m-7) < 2*m-6 ∧ m-1 < 2*m-6 := by omega

#print axioms strip_lift
#print axioms projected_profiles
#print axioms row_involution
#print axioms gap_separation
end ThirdArrangement

import Std
namespace Scale

-- ST1. A single count supported on at most two anchor choices misses
-- at least two of the four. Encode a setting as one of four indices.
abbrev Setting := Fin 4

theorem twoZeros (a b : Setting) (f : Setting → Nat)
    (h : ∀ x, x ≠ a → x ≠ b → f x = 0) :
    ∃ x y, x ≠ y ∧ f x = f y := by
  have missing : ∀ a b : Setting, ∃ x y : Setting,
      x ≠ y ∧ x ≠ a ∧ x ≠ b ∧ y ≠ a ∧ y ≠ b := by decide
  obtain ⟨x,y,d,xa,xb,ya,yb⟩ := missing a b
  exact ⟨x,y,d,(h x xa xb).trans (h y ya yb).symm⟩

-- ST3. The geometric bound and sharp prefix separation.
theorem arc (q h p g D n : Int) (hq : 3 ≤ q) (hh : q ≤ h)
    (hg : g = p+1-h) (hd : D = 2*p-1+h) (hn : D < n) :
    2*(q+g) < n := by omega

theorem prefixGap (r s a b omitted : Nat) (ha : a ≤ r)
    (hb : b + omitted = r+s) (ht : omitted < s) : a < b := by omega

-- Bound the sum of the middle exponents by telescoping.
theorem middle (u t total : Nat → Nat)
    (first : u 0 = 1) (start : total 0 = 0)
    (step : ∀ i, total (i+1) = total i + t i)
    (bound : ∀ i, t i + u i ≤ u (i+1)) (n : Nat) :
    total n + 1 ≤ u n := by
  induction n with
  | zero => omega
  | succ i ih =>
    have h := bound i
    rw [step]
    omega

#print axioms twoZeros
#print axioms arc
#print axioms prefixGap
#print axioms middle
end Scale

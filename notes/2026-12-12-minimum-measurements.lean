import Std

namespace Measurements

-- MM1. Two colourings with equal edge XOR have constant difference
-- along each path. Given reachability from a root there is one global flip.
variable {V : Type} (E : V → V → Prop)
inductive Path (u : V) : V → Prop
  | root : Path u u
  | step {v w : V} : Path u v → E v w → Path u w

theorem connected (r : V) (reach : ∀ v, Path E r v)
    (x y : V → Bool) (agree : ∀ i j, E i j → (x i ^^ x j) = (y i ^^ y j)) :
    ∃ b : Bool, ∀ i, y i = (x i ^^ b) := by
  refine ⟨x r ^^ y r, ?_⟩
  intro i
  induction (reach i) with
  | root => cases x r <;> cases y r <;> decide
  | @step v w _ e ih =>
    have h := agree v w e
    rw [ih] at h
    revert h
    cases x v <;> cases x w <;> cases y w <;> cases x r <;> cases y r <;> decide

theorem safeCut (l h t e a b : Int)
    (safe : l + e < t ∧ t ≤ h - e) (noise : -e ≤ b - a ∧ b - a ≤ e)
    (margin : a ≤ l ∨ h ≤ a) : t ≤ b ↔ t ≤ a := by omega

-- MM3. At each conjugate the ratio is squared. A return forces an
-- odd exponent giving the identity. State powers via their exponent laws.
theorem oddReturn {K : Type} (pow : Nat → K) (sq : K → K)
    (double : ∀ m, sq (pow m) = pow (2*m))
    (cancel : ∀ m, pow (m+1) = pow 1 → pow m = pow 0)
    (r : Nat → K) (start : r 0 = pow 1)
    (step : ∀ i, r (i+1) = sq (r i)) (h : Nat) (back : r (h+1) = r 0) :
    ∃ m, pow (2*m+1) = pow 0 := by
  have all : ∀ i, ∃ m, r i = pow (m+1) := by
    intro i
    induction i with
    | zero => exact ⟨0, start⟩
    | succ i ih =>
      obtain ⟨m, hm⟩ := ih
      refine ⟨2*m+1, ?_⟩
      rw [step, hm, double, show 2*(m+1) = 2*m+1+1 by omega]
  obtain ⟨m, hm⟩ := all h
  refine ⟨m, cancel _ ?_⟩
  rw [step, hm, double, start, show 2*(m+1) = 2*m+1+1 by omega] at back
  exact back

#print axioms connected
#print axioms safeCut
#print axioms oddReturn
end Measurements

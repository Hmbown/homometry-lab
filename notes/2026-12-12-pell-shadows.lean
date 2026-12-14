import Std

/- PS1. The prefix update preserves binary values and two forward steps.
   This file does not formalize the polynomial or orbit arguments. -/
namespace PellShadows

def Binary (f : Int → Int) : Prop := ∀ t, 0 ≤ f t ∧ f t ≤ 1
def Step (f : Int → Int) (a : Int) : Prop := ∀ t, f (t-a) ≤ f t
def update (f : Int → Int) (a b t : Int) := f t - f (t-a) + f (t-(a+b))

theorem advance (f : Int → Int) (a b : Int)
    (hf : Binary f) (ha : Step f a) (hb : Step f b) :
    Binary (update f a b) ∧ Step (update f a b) (a+b) ∧
    Step (update f a b) (a+b+a) := by
  refine ⟨?_, ?_, ?_⟩
  · intro t
    unfold update
    have h := hb (t-a)
    rw [show t-a-b = t-(a+b) by omega] at h
    have := ha t
    have := hf t
    have := hf (t-(a+b))
    omega
  · intro t
    unfold update
    have := ha t
    have h := hb (t-(a+b)-a)
    rw [show t-(a+b)-a-b = t-(a+b)-(a+b) by omega] at h
    omega
  · intro t
    unfold update
    have := ha t
    have h := ha (t-(a+b))
    rw [show t-(a+b)-a = t-(a+b+a) by omega] at h
    have h' := hb (t-(a+b+a)-a)
    rw [show t-(a+b+a)-a-b = t-(a+b+a)-(a+b) by omega] at h'
    omega

def tower : Nat → (Int → Int) × Int × Int
  | 0 => (fun t => if t < 0 then 0 else 1, 1, 2)
  | r+1 =>
    let (f,a,b) := tower r
    (update f a b, a+b, a+b+a)

theorem invariant (r : Nat) :
    Binary (tower r).1 ∧ Step (tower r).1 (tower r).2.1 ∧
    Step (tower r).1 (tower r).2.2 := by
  induction r with
  | zero =>
    simp only [tower, Binary, Step]
    refine ⟨?_, ?_, ?_⟩ <;> intro t <;> split <;> first | omega | split <;> omega
  | succ r ih =>
    exact advance _ _ _ ih.1 ih.2.1 ih.2.2

#print axioms invariant
end PellShadows

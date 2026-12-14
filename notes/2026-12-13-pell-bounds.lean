import Std
namespace PellBounds

-- The recurrence for W gives the negative error bound used by PL1.
theorem oscillation (a b c t : Int)
    (recurrence : c = -b-2*a) (ha : -40*t ≤ a ∧ a ≤ 40*t)
    (hb : -80*t ≤ b ∧ b ≤ 80*t) :
    -160*t ≤ c ∧ c ≤ 160*t := by omega

theorem separation (z z' w t : Int)
    (a : 17*t ≤ z) (b : 34*t ≤ z') (c : -53*t ≤ 4*w) (pos : t>0) :
    68*t ≤ 2*z'+z+w := by omega

-- PL2. Inductive strengthening for the gap relative to the Pell length.
theorem relative (z z' p p' w t : Int)
    (a : 212*t ≤ 16*z-p) (b : 424*t ≤ 16*z'-p')
    (c : -53*t ≤ 4*w) :
    848*t ≤ 16*(2*z'+z+w)-(2*p'+p) := by omega

-- Enough separation for the midpoint test. All variables here can be
-- scaled to integers by clearing a positive common denominator.
theorem midpoint (x y l h err : Int) (gap : 2*err < l-h)
    (near : -err ≤ y-x ∧ y-x ≤ err) (valid : x ≤ h ∨ l ≤ x) :
    (x ≤ h ↔ 2*y < h+l) := by omega

theorem sharp_action (a b : Int) :
    let f : Int × Int → Int × Int := fun p => (1-p.2,p.1)
    f (f (f (f (a,b)))) = (a,b) := by
  dsimp
  congr 1 <;> omega
end PellBounds

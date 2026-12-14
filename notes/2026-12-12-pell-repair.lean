import Std
namespace PellRepair

-- RP1. The second index lies after either initial piece and before
-- either following piece in the level d-2 block.
theorem window (s t r H delta : Int) (recurrence : r=2*s+t)
    (pos : t>0) (gap : 0<delta ∧ delta≤2*s-H) :
    s+t+H ≤ r+s-delta ∧ r+s-delta < r+s ∧ r+s-delta < 2*r-s := by
  omega

theorem signedGap (first other extra : Int) (h : first=0) (k : other=1)
    (bit : 0≤extra ∧ extra≤1) :
    1 ≤ other + extra - first ∧ other + extra - first ≤ 2 := by
  omega

-- RP2. Propagation through a pair of children preserves odd numerators.
theorem oddStep (a b i j l m : Int) (ha : a%2=1) (hb : b%2=1) :
    let y := a+2*(l-i)
    let x := 2*y+b+2*(m-j)
    x%2=1 ∧ y%2=1 := by
  dsimp
  omega

-- The two bounds after separating out the initial depth-thirteen case.
theorem boxBounds :
    8119*22+9*114243 < 11*114243 ∧
    8119*2+9*12000 < 11*12000 ∧
    114243*2*(12000+4*275807)+43*275807*12000 < 122*275807*12000 := by
  decide

#print axioms window
#print axioms signedGap
#print axioms oddStep
#print axioms boxBounds
end PellRepair

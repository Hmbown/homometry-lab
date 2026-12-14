import Std

/- SC1: verify the difference coverage argument. E marks the old steps,
   D m n d means d occurs in A_m - A_n. 'blocks' lists the six
   differences used from the three-block decomposition. -/
namespace ShiftClassification

def blocks (D : Int → Int → Int → Prop) (a b s t d : Int) : Prop :=
  D b a (d - (a+b+s+a)) ∨
  D b b (d - (s-t)) ∨
  (0 < s ∧ D s a (d - (a+b))) ∨
  (0 < t ∧ D b t (d - (a+s))) ∨
  (0 < s ∧ D s b (d + t+a)) ∨
  D a a d

structure Coverage (E : Int → Prop) (D : Int → Int → Int → Prop)
    (lo : Int) : Prop where
  least : ∀ i, E i → 0 < i → lo ≤ i
  central : ∀ i j d, E i → E j → 0 < i → 0 < j →
    -j < d → d < i → (i ≠ j ∨ lo < i ∨ d = 0) → D i j d
  upper : ∀ i j d, E i → E j → 0 < i → 0 < j →
    i ≤ d → ¬ E (d-i) → D i j d
  flip : ∀ i j d, D i j d → D j i (-d)

variable {E : Int → Prop} {D : Int → Int → Int → Prop} {lo a b s t d : Int}

theorem outer (c : Coverage E D lo) (ha : E a) (hb : E b)
    (pos : 0 < a) (lt : a < b) (z : Int) (hz : 0 < z)
    (bad : ¬ (a+b ≤ z ∧ E (z-(a+b)))) : blocks D a b s t (a+b+s+z) := by
  left
  by_cases h : z < a+b
  · exact c.central _ _ _ hb ha (by omega) pos (by omega) (by omega) (by omega)
  · apply c.upper _ _ _ hb ha (by omega) pos (by omega)
    rw [show a+b+s+z-(a+b+s+a)-b = z-(a+b) by omega]
    exact fun he => bad ⟨by omega, he⟩

-- It suffices to check s ≥ t and d ≥ (s-t)/2 by the two symmetries.
theorem central (c : Coverage E D lo) (ha : E a) (hb : E b)
    (hs : E s) (ht : E t) (pos : 0 < a) (lt : a < b)
    (tn : 0 ≤ t) (st : t ≤ s) (low : s-t ≤ 2*d) (high : d < a+b+s)
    (need : 0 < s ∨ d = 0) : blocks D a b s t d := by
  have l := c.least _ ha pos
  have bp : 0 < b := by omega
  by_cases mid : -b < d-(s-t) ∧ d-(s-t) < b
  · exact .inr (.inl (c.central _ _ _ hb hb bp bp mid.1 mid.2 (by omega)))
  have sp : 0 < s := by omega
  by_cases h : d ≤ b
  · by_cases eq : s = t
    · right; right; right; left
      exact ⟨by omega, c.central _ _ _ hb ht bp (by omega) (by omega) (by omega) (by omega)⟩
    · right; right; right; right; left
      exact ⟨sp, c.central _ _ _ hs hb sp bp (by omega) (by omega) (by omega)⟩
  by_cases special : s = a ∧ a = lo
  · have tz : t = 0 ∨ t = s := by
      by_cases tp : 0 < t
      · have := c.least _ ht tp
        omega
      · omega
    by_cases eq : s = t
    · right; right; right; left
      exact ⟨by omega, c.central _ _ _ hb ht bp (by omega) (by omega) (by omega) (by omega)⟩
    by_cases same : d = a+b
    · right; right; left
      exact ⟨sp, c.central _ _ _ hs ha sp pos (by omega) (by omega) (by omega)⟩
    left
    have mx : a+b < d := by omega
    have out : ¬ E (-(d-(a+b+s+a))-a) := by
      intro hit
      have := c.least _ hit (by omega)
      omega
    have v := c.flip _ _ _ (c.upper _ _ _ ha hb pos bp (by omega) out)
    simpa using v
  · right; right; left
    exact ⟨sp, c.central _ _ _ hs ha sp pos (by omega) (by omega) (by omega)⟩

#print axioms outer
#print axioms central
end ShiftClassification

namespace ShiftClassification

/- SC3. Recover the earlier binary prefix and the smaller step from
   the two final orientations and the reflected-prefix identity. -/
def Bit (x : Int) := 0 ≤ x ∧ x ≤ 1
def Good (F : Int → Int) (a b : Int) :=
  ∀ t, Bit (F t - F (t-a) + F (t-(a+b)))

theorem early (F : Int → Int) (a b : Int) (pa : 0 < a)
    (neg : ∀ t, t < 0 → F t = 0) (g : Good F a b) (t : Int)
    (ht : t < a+b) : 0 ≤ F t := by
  by_cases h : t < 0
  · rw [neg t h]
    omega
  · have ih := early F a b pa neg g (t-a) (by omega)
    have l := (g t).1
    rw [neg (t-(a+b)) (by omega)] at l
    omega
termination_by (t+1).toNat
decreasing_by omega

theorem recover (F : Int → Int) (a b h : Int) (pa : 0 < a) (_ab : a < b)
    (space : h ≤ a+b+b)
    (neg : ∀ t, t < 0 → F t = 0)
    (tail : ∀ t, h ≤ t → F t = 1)
    (g : Good F a b) (v : Good F b a)
    (rev : Good (fun t => 1-F (h-1-t)) a b)
    (revB : Good (fun t => 1-F (h-1-t)) b a)
    (t : Int) : Bit (F t) ∧ F (t-a) ≤ F t := by
  have small : ∀ j, j < b → Bit (F j) := by
    intro j hj
    have hv := v j
    rw [neg (j-b) (by omega), neg (j-(b+a)) (by omega)] at hv
    simpa using hv
  have back : ∀ j, h-b ≤ j → Bit (F j) := by
    intro j hj
    have hv := revB (h-1-j)
    dsimp [Bit] at hv
    rw [show h-1-(h-1-j) = j by omega, tail (h-1-(h-1-j-b)) (by omega),
      tail (h-1-(h-1-j-(b+a))) (by omega)] at hv
    unfold Bit
    omega
  constructor
  · constructor
    · by_cases ht : t < a+b
      · exact early F a b pa neg g t ht
      · exact (back t (by omega)).1
    · by_cases ht : t < b
      · exact (small t ht).2
      · have rn : ∀ j, j < 0 → 1-F (h-1-j) = 0 := by
          intro j hj
          rw [tail _ (by omega)]
          omega
        have e := early _ a b pa rn rev (h-1-t) (by omega)
        rw [show h-1-(h-1-t) = t by omega] at e
        omega
  · by_cases ht : t < a+b
    · have u := (g t).1
      rw [neg (t-(a+b)) (by omega)] at u
      omega
    · have u := (v (t+b)).2
      rw [tail _ (by omega), show t+b-b = t by omega, show t+b-(b+a) = t-a by omega] at u
      omega

#print axioms recover
end ShiftClassification

namespace ShiftClassification

/- SC4. The reflected low-difference witness and the upper block
   witness both precede the next quadratic contribution. -/
theorem short_witness (c e h x d v : Int) (_cp : 0 < c) (ce : c < e)
    (prior : h < 2*c) (size : c+e ≤ x) (nd : 0 ≤ d)
    (support : v ≤ h+e-1)
    (orient : d < e → 2*v ≤ h+e-1-d) :
    v < x+d := by omega

/- SC5. Distances L and R from the anchor, with the remaining
   circular arc n-L-R. No two of these three pairs can be at D. -/
theorem unwrap (D n L R : Int) (sep : 3*D-1 ≤ n)
    (left : L ≤ D) (right : R ≤ D)
    (arc : L+R ≤ D ∨ n-L-R ≤ D)
    (lr : L = D → R ≠ D)
    (la : L = D → n-L-R ≠ D)
    (ra : R = D → n-L-R ≠ D) :
    L+R ≤ D := by omega

#print axioms short_witness
#print axioms unwrap
end ShiftClassification

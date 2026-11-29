import Std

namespace RunnerCertificate

/-- Terms of a chosen assignment, in common integer units. Absent options
have cost and load zero. The lower bound can be negative. -/
structure Charge where
  cost : Int
  hit : Int
  lo : Int

def total (f : Charge → Int) : List Charge → Int
  | [] => 0
  | c :: cs => f c + total f cs

/-- If the selected options' hit weights cover W even after counting
multiplicities and the groupwise minima are below each selected reduced
cost, the weighted leaf bound is valid. -/
theorem dualBound (choices : List Charge) (W : Int)
    (cover : W ≤ total Charge.hit choices)
    (reduced : ∀ c ∈ choices, c.lo ≤ c.cost - c.hit) :
    W + total Charge.lo choices ≤ total Charge.cost choices := by
  have aux : ∀ xs : List Charge, (∀ c ∈ xs, c.lo ≤ c.cost - c.hit) →
      total Charge.hit xs + total Charge.lo xs ≤ total Charge.cost xs := by
    intro xs
    induction xs with
    | nil => intro; simp [total]
    | cons c cs ih =>
      intro h
      have hc := h c (by simp)
      have ht := ih (fun d hd => h d (by simp [hd]))
      simp only [total]
      omega
  have bound := aux choices reduced
  omega

/-- The weakest leaf bounds, in integer 1/65536 units. -/
theorem costThresholds :
    (622859 : Int) * 2 > 19 * 65536 ∧
    (1573011 : Int) > 24 * 65536 ∧
    52 + 20 = 72 ∧ 47 + 25 = 72 := by decide +kernel

/-- The numerator comparison for 128/9217 < 1/72, hence the published
closed-radius target implies the open-radius target. -/
theorem radiusNumerators : 128*72 < 9217 ∧ 72 < 73 := by decide +kernel

#print axioms dualBound
#print axioms costThresholds
#print axioms radiusNumerators
end RunnerCertificate

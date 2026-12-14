import EFX.Core.Insertion
import EFX.Core.Rounds
import Mathlib.NumberTheory.Real.Irrational

namespace EFX

theorem empty_bundle_example :
    IsEFX (⟨fun _ e => Fin.elim0 e⟩ : ChoreInstance 2 0 ℚ) (fun e => Fin.elim0 e) := by
  intro _ _ e
  exact Fin.elim0 e

theorem singleton_real_example (r : ℝ) (hr : 1 ≤ r) :
    let v : ChoreInstance 2 2 ℝ := ⟨fun _ e => if e = 0 then 1 else r⟩
    IsCommonBivalued v r ∧ IsEFX v id := by
  dsimp
  refine ⟨⟨hr, ?_⟩, ?_⟩
  · intro i e
    dsimp
    split <;> simp
  · rw [efx_iff_add]
    intro i j e he
    have hb (k : Fin 2) : bundle (id : Allocation 2 2) k = {k} := by
      ext x
      simp [id]
    simp only [hb, bundleCost, Finset.sum_singleton]
    change e = i at he
    subst e
    have hz : 0 ≤ (if j = 0 then (1 : ℝ) else r) := by split <;> linarith
    linarith

theorem irrational_ratio_example :
    Irrational (Real.sqrt 2) ∧
      (let v : ChoreInstance 2 2 ℝ := ⟨fun _ e => if e = 0 then 1 else Real.sqrt 2⟩
       IsCommonBivalued v (Real.sqrt 2) ∧ IsEFX v id) := by
  refine ⟨irrational_sqrt_two, singleton_real_example _ ?_⟩
  exact (Real.le_sqrt (by norm_num) (by norm_num)).mpr (by norm_num)

theorem equal_ratio_example :
    (let v : ChoreInstance 2 2 ℝ := ⟨fun _ e => if e = 0 then 1 else 1⟩
     IsCommonBivalued v 1 ∧ IsEFX v id) :=
  singleton_real_example 1 le_rfl

private def insertionCosts : ChoreInstance 2 2 ℚ :=
  ⟨fun i e => if i = 0 then (if e = 0 then 3 else 1) else if e = 0 then 1 else 4⟩

private def freshCost (i : Fin 2) : ℚ := if i = 0 then 1 else 2

/-- A minimum insertion where both choices fail if whole bundles cannot be exchanged. -/
theorem reassignment_example :
    IsEFX insertionCosts id ∧
    (∀ e, freshCost 0 ≤ insertionCosts.cost 0 e) ∧
    (∀ put, ¬IsEFX (insertInstance insertionCosts freshCost)
      (insertAllocation id put (Equiv.refl (Fin 2)))) ∧
    IsEFX (insertInstance insertionCosts freshCost)
      (insertAllocation id 1 (Equiv.swap 0 1)) := by
  unfold IsEFX
  decide +kernel

end EFX

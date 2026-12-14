import EFX.TwoTypes.Capacity
import Mathlib.NumberTheory.Real.Irrational

#print axioms G3Mixed.capacity_cover
#print axioms G3Mixed.orient
#print axioms G3Mixed.marks
#print axioms G3Mixed.all_table_removals

#print axioms EFX.TwoTypes.literal_table_check
#print axioms EFX.TwoTypes.table_removal
#print axioms EFX.TwoTypes.table_repeated_rounds
#print axioms EFX.TwoTypes.slots_cost
#print axioms EFX.TwoTypes.table_slots_efx
#print axioms EFX.TwoTypes.table_inventory_efx
#print axioms EFX.TwoTypes.capacity_rows
#print axioms EFX.TwoTypes.slot_fiber_count
#print axioms EFX.TwoTypes.capacity_inventory_efx

namespace EFX.TwoTypes
open G3Mixed.Item

private def fixtureKind (e : Fin 7) : G3Mixed.Item :=
  if e = 0 then H else if e = 1 then Y else X

private noncomputable def fixtureRatio : Fin 1 ⊕ Fin 1 → ℝ :=
  Sum.elim (fun _ => 1) (fun _ => Real.sqrt 2)

/-- One H, one Y and five distinct X labels: two full X rounds over a
two-agent capacity instance. The two owners have different real ratios. -/
theorem padded_inventory_fixture :
    Irrational (fixtureRatio (.inr 0)) ∧
      ∃ A : Ownership (Fin 1 ⊕ Fin 1) (Fin 7),
        IsEFX (typedInstance groupType fixtureRatio fixtureKind) A := by
  refine ⟨irrational_sqrt_two, ?_⟩
  apply capacity_inventory_efx 1 1 1 0 0 2 fixtureKind fixtureRatio
  · intro i
    cases i with
    | inl i => exact le_rfl
    | inr i => exact (Real.le_sqrt (by norm_num) (by norm_num)).mpr (by norm_num)
  · decide
  · decide
  · decide
  · decide
  · decide
  · decide
  · decide
  · intro t
    cases t <;> decide +kernel

end EFX.TwoTypes

#print axioms EFX.TwoTypes.padded_inventory_fixture

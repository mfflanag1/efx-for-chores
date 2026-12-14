import EFX.TwoTypes.Marking

#print axioms EFX.TwoTypes.seeded_greedy
#print axioms EFX.TwoTypes.marking_slots_efx
#print axioms EFX.TwoTypes.marked_fiber_stock
#print axioms EFX.TwoTypes.marking_inventory_efx
#print axioms EFX.TwoTypes.manuscript_marking
#print axioms EFX.TwoTypes.manuscript_marking_swapped

namespace EFX.TwoTypes
open G3Mixed.Item

private def directKinds (i : Fin 7) : G3Mixed.Item :=
  if i = 0 then H else if i = 1 then Y else X

private def swappedKinds (i : Fin 7) : G3Mixed.Item :=
  if i.val < 2 then H else if i = 2 then X else Y

theorem direct_marking_fixture :
    ∃ A : Ownership (Fin 3) (Fin 7),
      IsEFX (typedInstance (markingType 1) (markingRatio 1 (2 : ℚ) 3) directKinds) A := by
  apply manuscript_marking 2 1 1 5 1 (2 : ℚ) 3
  · constructor <;> decide
  · decide
  · decide
  · intro t
    cases t <;> decide +kernel

theorem swapped_marking_fixture :
    ∃ A : Ownership (Fin 3) (Fin 7),
      IsEFX (typedInstance (fun i => !(markingType 2 i))
        (markingRatio 2 (3 : ℚ) 2) swappedKinds) A := by
  apply manuscript_marking_swapped 2 1 2 1 4 (2 : ℚ) 3
  · constructor <;> decide
  · decide
  · decide
  · intro t
    cases t <;> decide +kernel

private def noNativeKinds (i : Fin 2) : G3Mixed.Item := if i = 0 then H else Y

theorem relaxed_marking_fixture :
    ∃ A : Ownership (Fin 2) (Fin 2),
      IsEFX (typedInstance (markingType 1) (markingRatio 1 (1 : ℚ) 1) noNativeKinds) A := by
  refine marking_inventory_efx 1 1 0 1 (1 : ℚ) 1 (by decide) (by decide) (by decide)
    (by decide) (by decide) noNativeKinds ?_
  intro t
  cases t <;> decide +kernel

end EFX.TwoTypes

#print axioms EFX.TwoTypes.direct_marking_fixture
#print axioms EFX.TwoTypes.swapped_marking_fixture
#print axioms EFX.TwoTypes.relaxed_marking_fixture

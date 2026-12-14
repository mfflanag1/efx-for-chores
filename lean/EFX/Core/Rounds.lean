import EFX.Core.Reductions

namespace EFX
open scoped BigOperators

variable {I C J α : Type*} [Fintype I] [Fintype C] [Fintype J]
  [DecidableEq I] [DecidableEq C] [Field α] [LinearOrder α] [IsStrictOrderedRing α]

def roundsInstance (v : Instance I C α) (w : I → J → α) : Instance I (C ⊕ (J × I)) α :=
  ⟨fun i e => Sum.elim (v.cost i) (fun x => w i x.1) e⟩

def roundsAllocation (A : Ownership I C) : Ownership I (C ⊕ (J × I)) :=
  Sum.elim A Prod.snd

omit [DecidableEq C] [LinearOrder α] [IsStrictOrderedRing α] in
theorem rounds_bundleCost (v : Instance I C α) (A : Ownership I C) (w : I → J → α) (i j : I) :
    bundleCost (roundsInstance v w) i (bundle (roundsAllocation A) j) =
      bundleCost v i (bundle A j) + ∑ r, w i r := by
  simp [bundleCost_eq_sum_ite, Fintype.sum_sum_type, Fintype.sum_prod_type,
    roundsInstance, roundsAllocation]

/-- Any finite collection of full rounds, each with its own cheap set contained in F. -/
theorem rounds_efx_protected [DecidableEq J] (v : Instance I C α) (A : Ownership I C)
    (lo hi : I → α) (S : J → Finset I) (F : Finset I) (hSF : ∀ r, S r ⊆ F)
    (hcost : ∀ i e, 0 ≤ v.cost i e) (hnonneg : ∀ i, 0 ≤ hi i) (hmax : ∀ i e, v.cost i e ≤ hi i)
    (hEFX : IsEFX v A) (hP : Protected v A lo F) :
    let w := fun i r => if i ∈ S r then lo i else hi i
    IsEFX (roundsInstance v w) (roundsAllocation A) ∧
      Protected (roundsInstance v w) (roundsAllocation A) lo F := by
  dsimp
  constructor
  · rw [efx_iff_add] at hEFX ⊢
    intro i j e he
    rw [rounds_bundleCost, rounds_bundleCost]
    cases e with
    | inl e =>
      have h := hEFX i j e he
      change _ ≤ _ + v.cost i e
      linarith
    | inr e =>
      change _ ≤ _ + (if i ∈ S e.1 then lo i else hi i)
      by_cases hs : i ∈ S e.1
      · simp only [if_pos hs]
        have h := hP i (hSF e.1 hs) j
        linarith
      · simp only [if_neg hs]
        by_cases hempty : (bundle A i).Nonempty
        · obtain ⟨c, hc⟩ := hempty
          have h := hEFX i j c ((mem_bundle A i c).mp hc)
          have hm := hmax i c
          linarith
        · rw [Finset.not_nonempty_iff_eq_empty.mp hempty]
          simp only [bundleCost, Finset.sum_empty]
          linarith only [hnonneg i, Finset.sum_nonneg (f := v.cost i)
            (s := bundle A j) (fun c _ => hcost i c)]
  · intro i hi' j
    rw [rounds_bundleCost, rounds_bundleCost]
    have h := hP i hi' j
    linarith


end EFX

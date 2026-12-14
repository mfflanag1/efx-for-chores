import EFX.Core.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators

namespace EFX
open scoped BigOperators

variable {I C I' C' α : Type*} [Fintype I] [Fintype C]
  [DecidableEq I] [DecidableEq C] [Field α] [LinearOrder α] [IsStrictOrderedRing α]

omit [Fintype I] [DecidableEq C] [LinearOrder α] [IsStrictOrderedRing α] in
theorem bundleCost_eq_sum_ite (v : Instance I C α) (A : Ownership I C) (i j : I) :
    bundleCost v i (bundle A j) = ∑ e, if A e = j then v.cost i e else 0 := by
  simp [bundleCost, bundle, Finset.sum_filter]

def scale (v : Instance I C α) (a : I → α) : Instance I C α :=
  ⟨fun i e => a i * v.cost i e⟩

omit [Fintype I] in
theorem scale_efx_iff (v : Instance I C α) (A : Ownership I C) (a : I → α)
    (ha : ∀ i, 0 < a i) : IsEFX (scale v a) A ↔ IsEFX v A := by
  unfold IsEFX
  have hs (i : I) (P : Finset C) :
      bundleCost (scale v a) i P = a i * bundleCost v i P := by
    simp [bundleCost, scale, Finset.mul_sum]
  simp only [hs]
  constructor <;> intro h i j e he
  · exact (mul_le_mul_iff_right₀ (ha i)).mp (h i j e he)
  · exact (mul_le_mul_iff_right₀ (ha i)).mpr (h i j e he)

def relabel (v : Instance I C α) (pi : I ≃ I') (sigma : C ≃ C') : Instance I' C' α :=
  ⟨fun i e => v.cost (pi.symm i) (sigma.symm e)⟩

def relabelAllocation (A : Ownership I C) (pi : I ≃ I') (sigma : C ≃ C') : Ownership I' C' :=
  fun e => pi (A (sigma.symm e))

omit [Fintype I] in
theorem relabel_efx_iff [Fintype C'] [DecidableEq I'] [DecidableEq C']
    (v : Instance I C α) (A : Ownership I C) (pi : I ≃ I') (sigma : C ≃ C') :
    IsEFX (relabel v pi sigma) (relabelAllocation A pi sigma) ↔ IsEFX v A := by
  have hc (i j : I) :
      bundleCost (relabel v pi sigma) (pi i) (bundle (relabelAllocation A pi sigma) (pi j)) =
        bundleCost v i (bundle A j) := by
    simp only [bundleCost_eq_sum_ite]
    calc
      _ = ∑ e : C, if relabelAllocation A pi sigma (sigma e) = pi j then
          (relabel v pi sigma).cost (pi i) (sigma e) else 0 :=
        (Equiv.sum_comp sigma _).symm
      _ = _ := by simp [relabel, relabelAllocation]
  rw [efx_iff_add, efx_iff_add]
  constructor
  · intro h i j e he
    have h' := h (pi i) (pi j) (sigma e) (by simp [relabelAllocation, he])
    rw [hc, hc] at h'
    simpa [relabel] using h' 
  · intro h i j e he
    obtain ⟨i, rfl⟩ := pi.surjective i
    obtain ⟨j, rfl⟩ := pi.surjective j
    obtain ⟨e, rfl⟩ := sigma.surjective e
    rw [hc, hc]
    simpa [relabel] using h i j e (by simpa [relabelAllocation] using he)

theorem affine_ray_iff (a b r₀ : α) :
    (∀ r ≥ r₀, a * r + b ≤ 0) ↔ a ≤ 0 ∧ a * r₀ + b ≤ 0 := by
  constructor
  · intro h
    have hb := h r₀ le_rfl
    refine ⟨?_, hb⟩
    by_contra! hp
    let t := (1 - (a * r₀ + b)) / a
    have ht : 0 ≤ t := div_nonneg (by linarith) hp.le
    have hd : a * t = 1 - (a * r₀ + b) := by
      dsimp [t]
      rw [mul_div_cancel₀ _ hp.ne']
    have hh := h (r₀ + t) (by linarith)
    rw [mul_add, hd] at hh
    linarith
  · rintro ⟨ha, hb⟩ r hr
    exact (add_le_add (mul_le_mul_of_nonpos_left hr ha) le_rfl).trans hb

def Protected (v : Instance I C α) (A : Ownership I C) (lo : I → α) (F : Finset I) : Prop :=
  ∀ i ∈ F, ∀ j, bundleCost v i (bundle A i) ≤ bundleCost v i (bundle A j) + lo i

def roundInstance (v : Instance I C α) (w : I → α) : Instance I (C ⊕ I) α :=
  ⟨fun i e => Sum.elim (v.cost i) (fun _ => w i) e⟩

def roundAllocation (A : Ownership I C) : Ownership I (C ⊕ I) := Sum.elim A id

omit [DecidableEq C] [LinearOrder α] [IsStrictOrderedRing α] in
theorem round_bundleCost (v : Instance I C α) (A : Ownership I C) (w : I → α) (i j : I) :
    bundleCost (roundInstance v w) i (bundle (roundAllocation A) j) =
      bundleCost v i (bundle A j) + w i := by
  simp [bundleCost_eq_sum_ite, Fintype.sum_sum_type, roundInstance, roundAllocation]

/-- One complete round of any cheap set S ⊆ F in the normalized four-agent manuscript.
The old and new chore types are disjoint, and an initially empty bundle is allowed. -/
theorem round_efx_protected (v : Instance I C α) (A : Ownership I C)
    (lo hi : I → α) (S F : Finset I) (hSF : S ⊆ F)
    (hcost : ∀ i e, 0 ≤ v.cost i e) (hnonneg : ∀ i, 0 ≤ hi i) (hmax : ∀ i e, v.cost i e ≤ hi i)
    (hEFX : IsEFX v A) (hP : Protected v A lo F) :
    let w := fun i => if i ∈ S then lo i else hi i
    IsEFX (roundInstance v w) (roundAllocation A) ∧
      Protected (roundInstance v w) (roundAllocation A) lo F := by
  dsimp
  constructor
  · rw [efx_iff_add] at hEFX ⊢
    intro i j e he
    rw [round_bundleCost, round_bundleCost]
    cases e with
    | inl e =>
      have h := hEFX i j e he
      change _ ≤ _ + v.cost i e
      linarith
    | inr e =>
      change _ ≤ _ + (if i ∈ S then lo i else hi i)
      by_cases hs : i ∈ S
      · simp only [if_pos hs]
        have h := hP i (hSF hs) j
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
    rw [round_bundleCost, round_bundleCost]
    have h := hP i hi' j
    linarith

end EFX

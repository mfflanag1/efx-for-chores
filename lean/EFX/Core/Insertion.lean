import EFX.Core.Reductions
import Mathlib.Dynamics.PeriodicPts.Lemmas
import Mathlib.Data.Fintype.Pigeonhole
import Mathlib.Data.Fintype.Option

namespace EFX
open scoped BigOperators
open Function

variable {I C α : Type*} [Fintype I] [Fintype C] [DecidableEq I] [DecidableEq C]
  [Field α] [LinearOrder α] [IsStrictOrderedRing α]

def insertInstance (v : Instance I C α) (c : I → α) : Instance I (Option C) α :=
  ⟨fun i e => e.elim (c i) (v.cost i)⟩

/-- The new chore is attached to the old physical bundle `put`.
The permutation maps the new owner to the old physical bundle. -/
def insertAllocation (A : Ownership I C) (put : I) (perm : I ≃ I) : Ownership I (Option C) :=
  fun e => perm.symm (e.elim put A)

private def total (v : Instance I C α) (A : Ownership I C) (i j : I) : α :=
  bundleCost v i (bundle A j)

private def grown (v : Instance I C α) (A : Ownership I C) (c : I → α) (put i j : I) : α :=
  total v A i j + if j = put then c i else 0

omit [Fintype I] [DecidableEq C] [LinearOrder α] [IsStrictOrderedRing α] in
private theorem insert_total (v : Instance I C α) (A : Ownership I C) (c : I → α)
    (put : I) (perm : I ≃ I) (i j : I) :
    total (insertInstance v c) (insertAllocation A put perm) i j = grown v A c put i (perm j) := by
  simp only [total, grown]
  rw [bundleCost_eq_sum_ite, bundleCost_eq_sum_ite, Fintype.sum_option]
  simp only [insertInstance, insertAllocation, Option.elim_none, Option.elim_some, Equiv.symm_apply_eq]
  simp only [eq_comm, add_comm]

omit [Fintype I] in
private theorem insert_of_checks (v : Instance I C α) (A : Ownership I C)
    (c : I → α) (put : I) (perm : I ≃ I)
    (hv : ∀ i e, 0 ≤ v.cost i e) (hc : ∀ i, 0 ≤ c i) (hA : IsEFX v A)
    (h : ∀ i,
      (perm i = i ∧ i ≠ put) ∨
      (∀ j, grown v A c put i (perm i) ≤ grown v A c put i j) ∨
      (perm i = put ∧ (∀ e, c i ≤ v.cost i e) ∧
        (∀ j, total v A i put ≤ total v A i j))) :
    IsEFX (insertInstance v c) (insertAllocation A put perm) := by
  rw [efx_iff_add] at hA ⊢
  intro i j e he
  change total (insertInstance v c) (insertAllocation A put perm) i i ≤
    total (insertInstance v c) (insertAllocation A put perm) i j + (insertInstance v c).cost i e
  rw [insert_total, insert_total]
  have hy : total v A i (perm j) ≤ grown v A c put i (perm j) := by
    unfold grown
    split <;> linarith [hc i]
  rcases h i with ⟨hi, hn⟩ | hm | ⟨hi, hcheap, hmin⟩
  · rw [hi, grown, if_neg hn, add_zero]
    have he' : e.elim put A = i := by simpa [insertAllocation, Equiv.symm_apply_eq, hi] using he
    cases e with
    | none => exact (hn he'.symm).elim
    | some e =>
      exact (hA i (perm j) e he').trans (add_le_add hy le_rfl)
  · apply (hm (perm j)).trans
    have hnonneg : 0 ≤ (insertInstance v c).cost i e := by
      cases e with
      | none => exact hc i
      | some e => exact hv i e
    linarith
  · rw [hi, grown, if_pos rfl]
    have hx : c i ≤ (insertInstance v c).cost i e := by
      cases e with
      | none => exact le_rfl
      | some e => exact hcheap e
    exact add_le_add ((hmin (perm j)).trans hy) hx

private theorem exists_periodic_bundlePerm {I : Type*} (f : I → I) :
    ∃ π : Equiv.Perm I, (∀ i ∈ periodicPts f, π i = f i) ∧
      (∀ i ∉ periodicPts f, π i = i) := by
  classical
  let e : Equiv.Perm {i // i ∈ periodicPts f} := (bijOn_periodicPts f).equiv f
  let v := Equiv.refl {i // i ∈ periodicPts f}
  refine ⟨e.extendDomain v, ?_, ?_⟩
  · intro i hi
    rw [Equiv.Perm.extendDomain_apply_subtype e v hi]
    rfl
  · intro i hi
    exact Equiv.Perm.extendDomain_apply_not_subtype e v hi

private theorem periodic_exists {I : Type*} [Finite I] (f : I → I) (x : I) :
    ∃ y : I, y ∈ periodicPts f := by
  obtain ⟨m, n, hne, heq⟩ := Finite.exists_ne_map_eq_of_infinite (fun k : ℕ => f^[k] x)
  rcases lt_or_gt_of_ne hne with hlt | hlt
  · refine ⟨f^[m] x, mk_mem_periodicPts (Nat.sub_pos_of_lt hlt) ?_⟩
    change f^[n - m] (f^[m] x) = f^[m] x
    rw [← iterate_add_apply, Nat.sub_add_cancel hlt.le]
    exact heq.symm
  · refine ⟨f^[n] x, mk_mem_periodicPts (Nat.sub_pos_of_lt hlt) ?_⟩
    change f^[m - n] (f^[n] x) = f^[n] x
    rw [← iterate_add_apply, Nat.sub_add_cancel hlt.le]
    exact heq

/-- KMS minimum insertion allows a reassignment of whole physical bundles.
The fresh chore has weakly minimum cost for every agent except possibly `b`. -/
theorem kms_insert (v : Instance I C α) (A : Ownership I C) (c : I → α) (b : I)
    (hv : ∀ i e, 0 ≤ v.cost i e) (hc : ∀ i, 0 ≤ c i) (hA : IsEFX v A)
    (hmin : ∀ i ≠ b, ∀ e, c i ≤ v.cost i e) :
    ∃ put : I, ∃ perm : I ≃ I,
      IsEFX (insertInstance v c) (insertAllocation A put perm) := by
  classical
  have min_exists (g : I → α) : ∃ j, ∀ k, g j ≤ g k := by
    obtain ⟨j, _, hj⟩ := Finset.exists_min_image Finset.univ g ⟨b, Finset.mem_univ b⟩
    exact ⟨j, fun k => hj k (Finset.mem_univ k)⟩
  choose near hnear using fun i => min_exists (total v A i)
  obtain ⟨new, hnew⟩ := min_exists (grown v A c b b)
  let f i := if i = b then new else near i
  obtain ⟨perm, hp, hn⟩ := exists_periodic_bundlePerm f
  have hchecks (put : I) (hput : put ∈ periodicPts f)
      (hb : b ∈ periodicPts f → put = b) :
      IsEFX (insertInstance v c) (insertAllocation A put perm) := by
    apply insert_of_checks v A c put perm hv hc hA
    intro i
    by_cases hi : i ∈ periodicPts f
    · right
      by_cases hib : i = b
      · left
        subst i
        rw [hb hi, hp b hi]
        simpa [f] using hnew
      · have he : perm i = near i := by rw [hp i hi]; simp [f, hib]
        by_cases heq : perm i = put
        · right
          refine ⟨heq, hmin i hib, fun j => ?_⟩
          rw [← heq, he]
          exact hnear i j
        · left
          intro j
          have hm : total v A i (perm i) ≤ total v A i j := by rw [he]; exact hnear i j
          unfold grown
          rw [if_neg heq, add_zero]
          split <;> linarith [hc i]
    · exact Or.inl ⟨hn i hi, fun e => hi (e.symm ▸ hput)⟩
  by_cases hb : b ∈ periodicPts f
  · exact ⟨b, perm, hchecks b hb (fun _ => rfl)⟩
  · obtain ⟨i, hi⟩ := periodic_exists f b
    let put := f i
    have hput : put ∈ periodicPts f := (bijOn_periodicPts f).mapsTo hi
    exact ⟨put, perm, hchecks put hput (fun h => (hb h).elim)⟩

/-- Cardinality formulation of the same weak-minimum insertion lemma. -/
theorem kms_insert_card [Nonempty I] (v : Instance I C α) (A : Ownership I C)
    (c : I → α) (hv : ∀ i e, 0 ≤ v.cost i e) (hc : ∀ i, 0 ≤ c i) (hA : IsEFX v A)
    (hmin : Fintype.card I - 1 ≤
      (Finset.univ.filter (fun i => ∀ e, c i ≤ v.cost i e)).card) :
    ∃ put : I, ∃ perm : I ≃ I, IsEFX (insertInstance v c) (insertAllocation A put perm) := by
  classical
  let G := Finset.univ.filter (fun i => ∀ e, c i ≤ v.cost i e)
  change Fintype.card I - 1 ≤ G.card at hmin
  have hbad : (Finset.univ \ G).card ≤ 1 := by
    rw [Finset.card_sdiff_of_subset (Finset.subset_univ G), Finset.card_univ]
    omega
  obtain ⟨b, hb⟩ := Finset.card_le_one_iff_subset_singleton.mp hbad
  apply kms_insert v A c b hv hc hA
  intro i hi
  have hm : i ∈ G := by
    by_contra he
    have hh : i ∈ Finset.univ \ G := Finset.mem_sdiff.mpr ⟨Finset.mem_univ _, he⟩
    exact hi (Finset.mem_singleton.mp (hb hh))
  exact (Finset.mem_filter.mp hm).2

end EFX

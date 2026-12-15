import EFX.UniversalThree.ShortComparison
import Mathlib.Data.Fintype.EquivFin

namespace EFX.UniversalThree
open scoped BigOperators

variable {α : Type*} [Field α] [LinearOrder α] [IsStrictOrderedRing α]

omit [Field α] [IsStrictOrderedRing α] in
/-- Assign a finite pool of distinct chores to time-ordered slots. At
each slot, minimize its own cost among all still-unassigned chores. -/
private theorem greedyOn {S C : Type*} [DecidableEq S] [DecidableEq C] [Nonempty C]
    (time : S → ℕ) (htime : Function.Injective time) (cost : S → C → α)
    (T : Finset S) (P : Finset C) (hcard : T.card = P.card) :
    ∃ f : S → C,
      (∀ t ∈ T, f t ∈ P) ∧
      (∀ t ∈ T, ∀ u ∈ T, f t = f u → t = u) ∧
      (∀ t ∈ T, ∀ u ∈ T, time t ≤ time u → cost t (f t) ≤ cost t (f u)) := by
  classical
  induction hn : T.card using Nat.strong_induction_on generalizing T P with
  | h n ih =>
    by_cases hT : T.Nonempty
    · obtain ⟨t, ht, htmin⟩ := T.exists_min_image time hT
      have hP : P.Nonempty := Finset.card_pos.mp (hcard ▸ Finset.card_pos.mpr hT)
      obtain ⟨c, hc, hcmin⟩ := P.exists_min_image (cost t) hP
      have hlt : (T.erase t).card < n := by
        rw [← hn]
        exact Finset.card_erase_lt_of_mem ht
      have heq : (T.erase t).card = (P.erase c).card := by
        rw [Finset.card_erase_of_mem ht, Finset.card_erase_of_mem hc, hcard]
      obtain ⟨f,hf,hinj,hg⟩ := ih _ hlt (T.erase t) (P.erase c) heq rfl
      refine ⟨fun u => if u = t then c else f u, ?_, ?_, ?_⟩
      · intro u hu
        by_cases hu' : u = t
        · simpa [hu'] using hc
        · simpa [hu'] using (Finset.mem_erase.mp (hf u (Finset.mem_erase.mpr ⟨hu',hu⟩))).2
      · intro u hu v hv huv
        by_cases hu' : u = t <;> by_cases hv' : v = t
        · exact hu'.trans hv'.symm
        · have hne := (Finset.mem_erase.mp (hf v (Finset.mem_erase.mpr ⟨hv',hv⟩))).1
          simp [hu',hv'] at huv
          exact (hne huv.symm).elim
        · have hne := (Finset.mem_erase.mp (hf u (Finset.mem_erase.mpr ⟨hu',hu⟩))).1
          simp [hu',hv'] at huv
          exact (hne huv).elim
        · exact hinj u (Finset.mem_erase.mpr ⟨hu',hu⟩) v (Finset.mem_erase.mpr ⟨hv',hv⟩)
            (by simpa [hu',hv'] using huv)
      · intro u hu v hv huv
        by_cases hu' : u = t
        · subst u
          by_cases hv' : v = t
          · subst v
            exact le_rfl
          · simpa [hv'] using hcmin _ (Finset.mem_erase.mp
                (hf v (Finset.mem_erase.mpr ⟨hv',hv⟩))).2
        · by_cases hv' : v = t
          · subst v
            exact (hu' (htime (le_antisymm huv (htmin u hu)))).elim
          · simpa [hu',hv'] using hg u (Finset.mem_erase.mpr ⟨hu',hu⟩)
              v (Finset.mem_erase.mpr ⟨hv',hv⟩) huv
    · have hT' := Finset.not_nonempty_iff_eq_empty.mp hT
      exact ⟨fun _ => Classical.choice ‹Nonempty C›, by simp [hT']⟩

theorem shortSlotTime_injective (n s q : ℕ) :
    Function.Injective (@shortSlotTime n s q) := by
  intro t u et
  cases t with
  | inl i =>
    cases u with
    | inl j => exact congrArg Sum.inl (Fin.ext et)
    | inr j => exact ((shortSlot_prefix_before i j).ne et).elim
  | inr i =>
    cases u with
    | inl j => exact ((shortSlot_prefix_before j i).ne et.symm).elim
    | inr j =>
      rcases i with ⟨k,i⟩
      rcases j with ⟨l,j⟩
      have hkl : k = l := by
        rcases lt_trichotomy k l with h | h | h
        · exact ((shortSlot_later_round k l i j h).ne et).elim
        · exact h
        · exact ((shortSlot_later_round l k j i h).ne et.symm).elim
      subst l
      have hij : i = j := by
        apply Fin.ext
        simp only [shortSlotTime] at et
        omega
      subst j
      rfl

omit [Field α] [IsStrictOrderedRing α] in
/-- Greediness is realizable on every original labeled stock, including
the empty stock. -/
theorem short_greedy_exists {n s q : ℕ} {C : Type*} [Fintype C]
    (hs : s ≤ n) (v : EFX.Instance (Fin n) C α) (hcard : s + q*n = Fintype.card C) :
    ∃ pick : ShortSlot n s q ≃ C, ShortGreedy hs v pick := by
  classical
  have heq : Fintype.card (ShortSlot n s q) = Fintype.card C := by
    simpa [ShortSlot] using hcard
  cases isEmpty_or_nonempty C with
  | inl hc =>
    have hz : Fintype.card (ShortSlot n s q) = 0 := by simp [heq]
    letI : IsEmpty (ShortSlot n s q) := Fintype.card_eq_zero_iff.mp hz
    exact ⟨Equiv.equivOfIsEmpty _ _, fun t => isEmptyElim t⟩
  | inr hc =>
    letI := hc
    obtain ⟨f,_,hinj,hg⟩ := greedyOn shortSlotTime (shortSlotTime_injective n s q)
      (fun t => v.cost (shortSlotOwner hs t)) Finset.univ Finset.univ (by simpa using heq)
    have hi : Function.Injective f := fun _ _ => hinj _ (Finset.mem_univ _) _ (Finset.mem_univ _)
    have hb : Function.Bijective f := (Fintype.bijective_iff_injective_and_card f).2 ⟨hi,heq⟩
    exact ⟨Equiv.ofBijective f hb, fun t u => hg t (Finset.mem_univ _) u (Finset.mem_univ _)⟩

variable {n s q : ℕ} {C : Type*} [Fintype C] [DecidableEq C]

private def fullLabels (pick : ShortSlot n s q ≃ C) (j : Fin n) : Finset C :=
  Finset.univ.map ⟨fun k => pick (.inr (k,j)), by
    intro k l h
    exact congrArg Prod.fst (Sum.inr.inj (pick.injective h))⟩

omit [Fintype C] [DecidableEq C] in
private theorem mem_fullLabels (pick : ShortSlot n s q ≃ C) (j : Fin n) (e : C) :
    e ∈ fullLabels pick j ↔ ∃ k, pick (.inr (k,j)) = e := by
  simp [fullLabels]

private def shortOwnership (hs : s ≤ n) (pick : ShortSlot n s q ≃ C) :
    EFX.Ownership (Fin n) C := shortSlotOwner hs ∘ pick.symm

private theorem bundle_shortOwnership (hs : s ≤ n) (pick : ShortSlot n s q ≃ C)
    (j : Fin n) : EFX.bundle (shortOwnership hs pick) j =
      if hj : j.val < s then insert (pick (.inl ⟨j.val,hj⟩)) (fullLabels pick j)
      else fullLabels pick j := by
  ext e
  rw [EFX.mem_bundle]
  obtain ⟨t,rfl⟩ := pick.surjective e
  simp only [shortOwnership, Function.comp_apply, Equiv.symm_apply_apply]
  cases t with
  | inl l =>
    have hfull : pick (.inl l) ∉ fullLabels pick j := by
      rw [mem_fullLabels]
      rintro ⟨k,h⟩
      exact Sum.inr_ne_inl (pick.injective h)
    split
    · rename_i hj
      simp only [Finset.mem_insert, hfull, or_false, pick.apply_eq_iff_eq, Sum.inl.injEq]
      simp only [shortSlotOwner, Fin.ext_iff]
      constructor <;> exact fun h => h
    · rename_i hj
      simp only [hfull, iff_false]
      intro h
      exact hj ((congrArg Fin.val h) ▸ l.isLt)
  | inr p =>
    rcases p with ⟨k,i⟩
    have hfull : pick (.inr (k,i)) ∈ fullLabels pick j ↔ i = j := by
      rw [mem_fullLabels]
      constructor
      · rintro ⟨l,h⟩
        exact (congrArg Prod.snd (Sum.inr.inj (pick.injective h))).symm
      · rintro rfl
        exact ⟨k,rfl⟩
    split
    · simp [shortSlotOwner, hfull, Sum.inr_ne_inl]
    · simp [shortSlotOwner, hfull]

private theorem card_shortOwnership (hs : s ≤ n) (pick : ShortSlot n s q ≃ C)
    (j : Fin n) : (EFX.bundle (shortOwnership hs pick) j).card =
      q + if j.val < s then 1 else 0 := by
  rw [bundle_shortOwnership]
  have hf : (fullLabels pick j).card = q := by simp [fullLabels]
  split
  · rename_i hj
    have hn : pick (.inl ⟨j.val,hj⟩) ∉ fullLabels pick j := by
      rw [mem_fullLabels]
      rintro ⟨k,h⟩
      exact Sum.inr_ne_inl (pick.injective h)
    simp [Finset.card_insert_of_notMem hn, hf]
  · exact hf

omit [LinearOrder α] [IsStrictOrderedRing α] [Fintype C] [DecidableEq C] in
private theorem sum_fullLabels (v : EFX.Instance (Fin n) C α)
    (pick : ShortSlot n s q ≃ C) (i j : Fin n) :
    EFX.bundleCost v i (fullLabels pick j) =
      ∑ k ∈ Finset.range q, shortFullCost v pick i j k := by
  unfold EFX.bundleCost fullLabels
  rw [Finset.sum_map, ← Fin.sum_univ_eq_sum_range]
  apply Finset.sum_congr rfl
  intro k _
  simp [shortFullCost, k.isLt]

omit [LinearOrder α] [IsStrictOrderedRing α] in
private theorem cost_shortOwnership (hs : s ≤ n) (v : EFX.Instance (Fin n) C α)
    (pick : ShortSlot n s q ≃ C) (i j : Fin n) :
    EFX.bundleCost v i (EFX.bundle (shortOwnership hs pick) j) =
      shortPrefixCost v pick i j + ∑ k ∈ Finset.range q, shortFullCost v pick i j k := by
  rw [bundle_shortOwnership]
  by_cases hj : j.val < s
  · rw [dif_pos hj, shortPrefixCost, dif_pos hj, ← sum_fullLabels]
    apply Finset.sum_insert
    rw [mem_fullLabels]
    rintro ⟨k,h⟩
    exact Sum.inr_ne_inl (pick.injective h)
  · rw [dif_neg hj, shortPrefixCost, dif_neg hj, zero_add, sum_fullLabels]

/-- The greedy schedule gives EFX with exactly q or q+1 chores at each
owner, on arbitrary distinct original labels and for all costs in [1,2]. -/
theorem short_balanced_efx (hs : s ≤ n) (v : EFX.Instance (Fin n) C α)
    (hcard : s + q*n = Fintype.card C) (hv : ∀ i e, 1 ≤ v.cost i e ∧ v.cost i e ≤ 2) :
    ∃ A : EFX.Ownership (Fin n) C, EFX.IsEFX v A ∧
      ∀ j, (EFX.bundle A j).card = q + if j.val < s then 1 else 0 := by
  obtain ⟨pick,hg⟩ := short_greedy_exists hs v hcard
  refine ⟨shortOwnership hs pick, ?_, card_shortOwnership hs pick⟩
  rw [EFX.efx_iff_add]
  intro i j e he
  rw [cost_shortOwnership, cost_shortOwnership]
  obtain ⟨t,rfl⟩ := pick.surjective e
  have ht : shortSlotOwner hs t = i := by simpa [shortOwnership] using he
  exact sub_le_iff_le_add.mp (short_trace_compare hs v pick hg hv i j t ht)

/-- Complete labeled EFX, with the exact balanced floor or ceiling
counts, for arbitrary finite nonempty owners and all row costs in [1,2].
The interval proof does not need costs to be bivalued. -/
theorem short_original_efx {I : Type*} [Fintype I] [DecidableEq I] [Nonempty I]
    (v : EFX.Instance I C α) (hv : ∀ i e, 1 ≤ v.cost i e ∧ v.cost i e ≤ 2) :
    ∃ A : EFX.Ownership I C, EFX.IsEFX v A ∧ ∀ j,
      let q := Fintype.card C / Fintype.card I
      q ≤ (EFX.bundle A j).card ∧ (EFX.bundle A j).card ≤ q + 1 := by
  let b := Fintype.equivFin I
  let n := Fintype.card I
  let m := Fintype.card C
  let u : EFX.Instance (Fin n) C α := ⟨fun j e => v.cost (b.symm j) e⟩
  have hn : 0 < n := Fintype.card_pos
  have hsn : m % n ≤ n := (Nat.mod_lt _ hn).le
  have hm : m % n + m / n * n = m := by
    simpa [Nat.mul_comm] using Nat.mod_add_div m n
  obtain ⟨A,hA,hcount⟩ := short_balanced_efx hsn u hm (fun j e => hv (b.symm j) e)
  let B : EFX.Ownership I C := b.symm ∘ A
  have hfib (i : I) : EFX.bundle B i = EFX.bundle A (b i) := by
    ext e
    simp [B, Equiv.symm_apply_eq]
  refine ⟨B,?_,?_⟩
  · intro i j e he
    rw [hfib] at he
    rw [hfib,hfib]
    simpa [EFX.bundleCost, u] using hA (b i) (b j) e he
  · intro i
    rw [hfib,hcount]
    dsimp [m,n]
    split <;> omega

/-- The manuscript's short-price branch, with the stronger lower
bound floor(m/n) delivered by its actual greedy schedule. -/
theorem short_common_pair_efx {I : Type*} [Fintype I] [DecidableEq I] [Nonempty I]
    (v : EFX.Instance I C α) (r : α) (hv : EFX.IsCommonBivalued v r) (hr : r ≤ 2) :
    ∃ A : EFX.Ownership I C, EFX.IsEFX v A ∧ ∀ j,
      Fintype.card C / Fintype.card I ≤ (EFX.bundle A j).card := by
  have hrow (i : I) (e : C) : 1 ≤ v.cost i e ∧ v.cost i e ≤ 2 := by
    rcases hv.2 i e with h | h
    · simp [h]
    · exact h ▸ ⟨hv.1,hr⟩
  obtain ⟨A,hef,hcount⟩ := short_original_efx v hrow
  exact ⟨A,hef,fun j => (hcount j).1⟩

private def shortFixture : EFX.Instance (Fin 2) (Fin 5) ℚ :=
  ⟨fun i e => if i.val = e.val % 2 then 1 else 2⟩

-- Nonzero prefix: exactly one length-three pile and one length-two pile.
example : ∃ A : EFX.Ownership (Fin 2) (Fin 5), EFX.IsEFX shortFixture A ∧
    (EFX.bundle A 0).card = 3 ∧ (EFX.bundle A 1).card = 2 := by
  have hv (i : Fin 2) (e : Fin 5) : 1 ≤ shortFixture.cost i e ∧ shortFixture.cost i e ≤ 2 := by
    unfold shortFixture
    dsimp
    split <;> norm_num
  obtain ⟨A,he,hc⟩ := short_balanced_efx (n:=2) (s:=1) (q:=2) (by decide)
    shortFixture (by decide) hv
  exact ⟨A,he, by simpa using hc 0, by simpa using hc 1⟩

-- Empty original chore stock remains in scope.
example (v : EFX.Instance Bool (Fin 0) ℚ) :
    ∃ A : EFX.Ownership Bool (Fin 0), EFX.IsEFX v A ∧
      ∀ j, Fintype.card (Fin 0) / Fintype.card Bool ≤ (EFX.bundle A j).card :=
  short_common_pair_efx v 1 ⟨le_rfl,fun _ e => Fin.elim0 e⟩ (by norm_num)

#print axioms short_common_pair_efx
#print axioms short_original_efx

#print axioms short_balanced_efx

#print axioms short_greedy_exists
end EFX.UniversalThree

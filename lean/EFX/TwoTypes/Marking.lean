import EFX.TwoTypes.Capacity
import Mathlib.Data.Finset.Max

namespace EFX.TwoTypes
open scoped BigOperators
open G3Mixed Item

variable {α : Type*} [Field α] [LinearOrder α] [IsStrictOrderedRing α]

def seededLoad {n : ℕ} (t : ℕ) (r : α) (z : Fin n → ℕ) (i : Fin n) : α :=
  (z i : α) + if i.val < t then r else 0

structure SeededInvariant {n : ℕ} (t : ℕ) (r : α) (x : ℕ) (z : Fin n → ℕ) : Prop where
  stock : ∑ i, z i = x
  remove_native : ∀ i j, 0 < z i → seededLoad t r z i ≤ seededLoad t r z j + 1
  remove_seed : ∀ i j, i.val < t → seededLoad t r z i ≤ seededLoad t r z j + r
  seeded_gap : ∀ i j, i.val < t → j.val < t → z i ≤ z j + 1
  unseeded_ge : ∀ i j, i.val < t → t ≤ j.val → z i ≤ z j
  seeded_sorted : ∀ i j, i ≤ j → j.val < t → z i ≤ z j

theorem seeded_greedy (n t x : ℕ) (hn : 0 < n) (r : α) (hr : 1 ≤ r) :
    ∃ z : Fin n → ℕ, SeededInvariant t r x z := by
  classical
  induction x with
  | zero =>
    refine ⟨fun _ => 0, ⟨by simp, ?_, ?_, ?_, ?_, ?_⟩⟩
    · intro _ _ h
      omega
    · intro i j hi
      by_cases hj : j.val < t
      · have hnonneg : 0 ≤ r := le_trans (by norm_num) hr
        simpa [seededLoad, hi, hj] using hnonneg
      · simp [seededLoad, hi, hj]
    · intros; omega
    · intros; omega
    · intros; omega
  | succ x ih =>
    obtain ⟨z, hz⟩ := ih
    let L := seededLoad t r z
    obtain ⟨q, _, hq⟩ := Finset.exists_min_image Finset.univ L ⟨⟨0, hn⟩, Finset.mem_univ _⟩
    let M := Finset.univ.filter (fun i => L i = L q)
    have hm : M.Nonempty := ⟨q, Finset.mem_filter.mpr ⟨Finset.mem_univ _, rfl⟩⟩
    let p := M.max' hm
    have hp : L p = L q := (Finset.mem_filter.mp (Finset.max'_mem M hm)).2
    have hmin (i : Fin n) : L p ≤ L i := hp ▸ hq i (Finset.mem_univ i)
    have htop (i : Fin n) (hi : L i = L p) : i ≤ p :=
      Finset.le_max' M i (Finset.mem_filter.mpr ⟨Finset.mem_univ _, hi.trans hp⟩)
    let u i := z i + if i = p then 1 else 0
    have up : u p = z p + 1 := by simp [u]
    have uoff (i : Fin n) (hi : i ≠ p) : u i = z i := by simp [u, hi]
    have uinc (i : Fin n) : z i ≤ u i := by dsimp [u]; omega
    have lp : seededLoad t r u p = L p + 1 := by
      change seededLoad t r u p = seededLoad t r z p + 1
      unfold seededLoad
      rw [up, Nat.cast_add, Nat.cast_one]
      ring
    have loff (i : Fin n) (hi : i ≠ p) : seededLoad t r u i = L i := by
      simp [seededLoad, L, uoff i hi]
    have linc (i : Fin n) : L i ≤ seededLoad t r u i := by
      unfold L seededLoad
      exact add_le_add (by exact_mod_cast uinc i) le_rfl
    have min_at_p (j : Fin n) : L p ≤ seededLoad t r u j :=
      (hmin j).trans (linc j)
    refine ⟨u, ⟨?_, ?_, ?_, ?_, ?_, ?_⟩⟩
    · simp [u, Finset.sum_add_distrib, hz.stock]
    · intro i j hi
      by_cases h : i = p
      · subst i
        rw [lp]
        linarith only [min_at_p j]
      · rw [loff i h]
        have hpos : 0 < z i := uoff i h ▸ hi
        linarith only [hz.remove_native i j hpos, linc j]
    · intro i j hi
      by_cases h : i = p
      · subst i
        rw [lp]
        linarith only [min_at_p j, hr]
      · rw [loff i h]
        linarith only [hz.remove_seed i j hi, linc j]
    · intro i j hi hj
      by_cases h : i = p
      · subst i
        have l := hmin j
        simp [L, seededLoad, hi, hj] at l
        have l' : z p ≤ z j := by exact_mod_cast l
        rw [up]
        exact Nat.add_le_add_right (l'.trans (uinc j)) 1
      · rw [uoff i h]
        exact (hz.seeded_gap i j hi hj).trans (Nat.add_le_add_right (uinc j) 1)
    · intro i j hi hj
      by_cases h : i = p
      · subst i
        have l := hmin j
        simp [L, seededLoad, hi, Nat.not_lt.mpr hj] at l
        have hle : (z p : α) + 1 ≤ z j := by linarith only [hr, l]
        have hle' : z p + 1 ≤ z j := by exact_mod_cast hle
        rw [up]
        exact hle'.trans (uinc j)
      · rw [uoff i h]
        exact (hz.unseeded_ge i j hi hj).trans (uinc j)
    · intro i j hij hj
      have hi : i.val < t := lt_of_le_of_lt hij hj
      by_cases h : i = p
      · subst i
        by_cases heq : j = p
        · subst j; exact le_rfl
        have l := hmin j
        simp [L, seededLoad, hi, hj] at l
        have l' : z p ≤ z j := by exact_mod_cast l
        have hne : z p ≠ z j := by
          intro hval
          have eqL : L j = L p := by simp [L, seededLoad, hi, hj, hval]
          exact heq (le_antisymm (htop j eqL) hij)
        rw [up, uoff j heq]
        omega
      · rw [uoff i h]
        exact (hz.seeded_sorted i j hij hj).trans (uinc j)

def markedRows {n : ℕ} (h y : ℕ) (z : Fin n → ℕ) (i : Fin n) : List Item :=
  List.replicate (z i) X ++
    (if i.val < h then [H] else if i.val < h + y then [Y] else [])

def markingType {n : ℕ} (b : ℕ) (i : Fin n) : Bool := decide (b ≤ i.val)

def markingRatio {n : ℕ} (b : ℕ) (rA rB : α) (i : Fin n) : α :=
  if b ≤ i.val then rA else rB

omit [LinearOrder α] [IsStrictOrderedRing α] in
private theorem marked_load_A {n : ℕ} (h y : ℕ) (z : Fin n → ℕ) (rA : α) (i : Fin n) :
    load X rA (markedRows h y z i) = seededLoad (h+y) rA z i := by
  by_cases hi : i.val < h
  · have ht : i.val < h+y := by omega
    simp [markedRows, hi, ht, seededLoad, load, price, List.sum_append, List.sum_replicate]
  · by_cases ht : i.val < h+y <;>
      simp [markedRows, hi, ht, seededLoad, load, price, List.sum_append, List.sum_replicate]

omit [LinearOrder α] [IsStrictOrderedRing α] in
private theorem marked_load_B {n : ℕ} (h y : ℕ) (z : Fin n → ℕ) (rB : α) (i : Fin n) :
    load Y rB (markedRows h y z i) =
      (z i : α) * rB + if i.val < h then rB else if i.val < h+y then 1 else 0 := by
  by_cases hi : i.val < h
  · simp [markedRows, hi, load, price, List.sum_append, List.sum_replicate, nsmul_eq_mul]
  · by_cases ht : i.val < h+y <;>
      simp [markedRows, hi, ht, load, price, List.sum_append, List.sum_replicate, nsmul_eq_mul]

omit [IsStrictOrderedRing α] in
private theorem marked_A {n : ℕ} (h y x : ℕ) (z : Fin n → ℕ) (rA : α)
    (hz : SeededInvariant (h+y) rA x z) (i j : Fin n) (e : Item)
    (he : e ∈ markedRows h y z i) :
    load X rA (markedRows h y z i) ≤ load X rA (markedRows h y z j) + price X rA e := by
  rw [marked_load_A, marked_load_A]
  cases e with
  | H =>
    have hi : i.val < h+y := by
      by_contra! ht
      have hh : ¬ i.val < h := by omega
      have hnt : ¬ i.val < h+y := Nat.not_lt.mpr ht
      simp [markedRows, hh, hnt, List.mem_replicate] at he
    simpa [price] using hz.remove_seed i j hi
  | X =>
    have hpos : 0 < z i := by
      by_contra! hn
      by_cases hh : i.val < h <;> by_cases ht : i.val < h+y <;>
        simp [markedRows, hh, ht, Nat.eq_zero_of_le_zero hn] at he
    simpa [price] using hz.remove_native i j hpos
  | Y =>
    have hi : i.val < h+y := by
      by_contra! ht
      have hh : ¬ i.val < h := by omega
      have hnt : ¬ i.val < h+y := Nat.not_lt.mpr ht
      simp [markedRows, hh, hnt, List.mem_replicate] at he
    simpa [price] using hz.remove_seed i j hi

private theorem marked_B {n : ℕ} (b h y x : ℕ) (z : Fin n → ℕ) (rA rB : α)
    (hb : 0 < b) (hbh : b ≤ h) (hT : h+y ≤ n) (hr : 1 ≤ rB)
    (hz : SeededInvariant (h+y) rA x z) (i j : Fin n) (hi : i.val < b) (e : Item)
    (he : e ∈ markedRows h y z i) :
    load Y rB (markedRows h y z i) ≤ load Y rB (markedRows h y z j) + price Y rB e := by
  let cutoff : Fin n := ⟨b-1, by omega⟩
  have hcut : cutoff.val < h+y := by change b-1 < h+y; omega
  have hi' : i.val < h := hi.trans_le hbh
  have hic : i ≤ cutoff := by change i.val ≤ b-1; omega
  have hzi : z i ≤ z cutoff := hz.seeded_sorted i cutoff hic hcut
  have hzi' : (z i : α) ≤ z cutoff := by exact_mod_cast hzi
  have rnonneg : 0 ≤ rB := by linarith only [hr]
  have hiB : price Y rB e = rB := by
    have hne : e ≠ Y := by
      intro hey
      subst e
      simp [markedRows, hi', List.mem_replicate] at he
    simp [price, hne]
  have hmin : (z cutoff : α) * rB ≤ load Y rB (markedRows h y z j) := by
    rw [marked_load_B]
    by_cases hh : j.val < h
    · have hj : j.val < h+y := by omega
      have hgap : z cutoff ≤ z j + 1 := hz.seeded_gap cutoff j hcut hj
      have hgap' : (z cutoff : α) ≤ (z j : α) + 1 := by exact_mod_cast hgap
      have hm := mul_le_mul_of_nonneg_right hgap' rnonneg
      simp only [if_pos hh]
      linarith only [hm]
    · by_cases ht : j.val < h+y
      · have hcj : cutoff ≤ j := by change b-1 ≤ j.val; omega
        have hs : z cutoff ≤ z j := hz.seeded_sorted cutoff j hcj ht
        have hs' : (z cutoff : α) ≤ z j := by exact_mod_cast hs
        have hm := mul_le_mul_of_nonneg_right hs' rnonneg
        simp only [if_neg hh, if_pos ht]
        linarith only [hm]
      · have hs : z cutoff ≤ z j := hz.unseeded_ge cutoff j hcut (Nat.not_lt.mp ht)
        have hs' : (z cutoff : α) ≤ z j := by exact_mod_cast hs
        simpa [hh, ht] using mul_le_mul_of_nonneg_right hs' rnonneg
  rw [marked_load_B, if_pos hi', hiB]
  exact add_le_add ((mul_le_mul_of_nonneg_right hzi' rnonneg).trans hmin) le_rfl

theorem marking_slots_efx {n : ℕ} (b h y x : ℕ) (rA rB : α) (hrB : 1 ≤ rB)
    (hb : 0 < b) (hbh : b ≤ h) (hT : h+y ≤ n)
    (z : Fin n → ℕ) (hz : SeededInvariant (h+y) rA x z) :
    IsEFX (slotInstance (markingType b) (markingRatio b rA rB) (markedRows h y z))
      (slotAllocation (markedRows h y z)) := by
  rw [efx_iff_add]
  intro i j e he
  obtain ⟨owner, slot⟩ := e
  change owner = i at he
  subst owner
  rw [slots_cost, slots_cost]
  let item := (markedRows h y z i).get slot
  have hm : item ∈ markedRows h y z i := List.get_mem _ _
  by_cases hi : b ≤ i.val
  · have ht : markingType b i = true := by simp [markingType, hi]
    have hv : markingRatio b rA rB i = rA := if_pos hi
    simp only [slotInstance, ht, hv]
    exact marked_A h y x z rA hz i j item hm
  · have ht : markingType b i = false := by simp [markingType, hi]
    have hv : markingRatio b rA rB i = rB := if_neg hi
    simp only [slotInstance, ht, hv]
    exact marked_B b h y x z rA rB hb hbh hT hrB hz i j (Nat.lt_of_not_ge hi) item hm

private theorem prefix_num {n k : ℕ} (hk : k ≤ n) :
    (∑ i : Fin n, if i.val < k then (1 : ℕ) else 0) = k := by
  let e : Fin k ≃ {i : Fin n // i.val < k} :=
    { toFun := fun i => ⟨Fin.castLE hk i, i.isLt⟩
      invFun := fun i => ⟨i.val.val, i.property⟩
      left_inv := fun _ => Fin.ext rfl
      right_inv := fun _ => Subtype.ext (Fin.ext rfl) }
  have hc := Fintype.card_congr e
  rw [Fintype.card_fin, Fintype.card_subtype] at hc
  simpa using hc.symm

def markingStock (h x y : ℕ) : Item → ℕ
  | H => h
  | X => x
  | Y => y

theorem marked_fiber_stock {n : ℕ} (h y x : ℕ) (hT : h+y ≤ n)
    (z : Fin n → ℕ) (hx : ∑ i, z i = x) (t : Item) :
    Fintype.card {e : ChoreSlot (markedRows h y z) // slotKind e = t} =
      markingStock h x y t := by
  classical
  rw [slot_fiber_count]
  have hh : h ≤ n := by omega
  have hₕ := prefix_num hh
  have hₜ := prefix_num hT
  cases t with
  | H =>
    calc
      _ = ∑ i : Fin n, if i.val < h then (1 : ℕ) else 0 := by
        apply Finset.sum_congr rfl
        intro i _
        by_cases hi : i.val < h <;> by_cases ht : i.val < h+y <;>
          simp [markedRows, hi, ht, List.count_replicate]
      _ = h := hₕ
  | X =>
    calc
      _ = ∑ i : Fin n, z i := by
        apply Finset.sum_congr rfl
        intro i _
        by_cases hi : i.val < h <;> by_cases ht : i.val < h+y <;> simp [markedRows, hi, ht]
      _ = x := hx
  | Y =>
    change (∑ i : Fin n, List.count Y (markedRows h y z i)) = y
    have hs : (∑ i : Fin n, List.count Y (markedRows h y z i)) +
        (∑ i : Fin n, if i.val < h then 1 else 0) =
        ∑ i : Fin n, if i.val < h+y then 1 else 0 := by
      rw [← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl
      intro i _
      by_cases hi : i.val < h
      · have ht : i.val < h+y := by omega
        simp [markedRows, hi, ht, List.count_replicate]
      · by_cases ht : i.val < h+y <;> simp [markedRows, hi, ht, List.count_replicate]
    omega

/-- Direct marking on actual labeled inputs: first b indexed agents are type B.
The conclusion has no lower bound on x and allows ratios down to one. -/
theorem marking_inventory_efx {n : ℕ} {C : Type*} [Fintype C] [DecidableEq C]
    (b h x y : ℕ) (rA rB : α) (hrA : 1 ≤ rA) (hrB : 1 ≤ rB)
    (hb : 0 < b) (hbh : b ≤ h) (hT : h+y ≤ n) (kind : C → Item)
    (hstock : ∀ t, Fintype.card {e : C // kind e = t} = markingStock h x y t) :
    ∃ A : Ownership (Fin n) C,
      IsEFX (typedInstance (markingType b) (markingRatio b rA rB) kind) A := by
  classical
  have hn : 0 < n := by omega
  obtain ⟨z, hz⟩ := seeded_greedy n (h+y) x hn rA hrA
  let rows := markedRows h y z
  let e (t : Item) : {c : ChoreSlot rows // slotKind c = t} ≃ {c : C // kind c = t} :=
    Fintype.equivOfCardEq ((marked_fiber_stock h y x hT z hz.stock t).trans (hstock t).symm)
  let σ : ChoreSlot rows ≃ C := Equiv.ofFiberEquiv e
  have hk (c : ChoreSlot rows) : kind (σ c) = slotKind c := Equiv.ofFiberEquiv_map e c
  have hv : relabel (slotInstance (markingType b) (markingRatio b rA rB) rows)
      (Equiv.refl _) σ =
      typedInstance (markingType b) (markingRatio b rA rB) kind := by
    unfold relabel slotInstance typedInstance
    congr 1
    funext i c
    have he : kind c = slotKind (σ.symm c) := by simpa using hk (σ.symm c)
    rw [he]
    rfl
  have hs := (relabel_efx_iff (slotInstance (markingType b) (markingRatio b rA rB) rows)
    (slotAllocation rows) (Equiv.refl _) σ).mpr (marking_slots_efx b h y x rA rB hrB hb hbh hT z hz)
  rw [hv] at hs
  exact ⟨_, hs⟩

/-- The exact published core-region assumptions, including those unnecessary for marking. -/
structure MarkingCore (a b h x y : ℕ) (rA rB : α) : Prop where
  h_pos : 0 < h
  h_lt : h < a+b
  x_pos : 0 < x
  y_pos : 0 < y
  many : 2*(a+b) < h+x+y
  order : b ≤ a
  b_pos : 0 < b
  ratio_A : 2 ≤ rA
  ratio_B : 2 ≤ rB

/-- Manuscript lem:mark, first orientation: B agents indexed before A. -/
theorem manuscript_marking {C : Type*} [Fintype C] [DecidableEq C]
    (a b h x y : ℕ) (rA rB : α) (core : MarkingCore a b h x y rA rB)
    (hbh : b ≤ h) (hT : h+y ≤ a+b) (kind : C → Item)
    (hstock : ∀ t, Fintype.card {e : C // kind e = t} = markingStock h x y t) :
    ∃ A : Ownership (Fin (a+b)) C,
      IsEFX (typedInstance (markingType b) (markingRatio b rA rB) kind) A :=
  marking_inventory_efx b h x y rA rB (le_trans (by norm_num) core.ratio_A)
    (le_trans (by norm_num) core.ratio_B) core.b_pos hbh hT kind hstock

private def swapKind : Item → Item
  | H => H
  | X => Y
  | Y => X

private theorem swap_eq_iff (i j : Item) : swapKind i = j ↔ i = swapKind j := by
  cases i <;> cases j <;> decide

/-- Manuscript lem:mark, exchanged orientation: A agents indexed before B.
Only the representation of roles changes; chore labels and original types are preserved. -/
theorem manuscript_marking_swapped {C : Type*} [Fintype C] [DecidableEq C]
    (a b h x y : ℕ) (rA rB : α) (core : MarkingCore a b h x y rA rB)
    (hah : a ≤ h) (hT : h+x ≤ a+b) (kind : C → Item)
    (hstock : ∀ t, Fintype.card {e : C // kind e = t} = markingStock h x y t) :
    ∃ A : Ownership (Fin (a+b)) C,
      IsEFX (typedInstance (fun i => !(markingType a i))
        (markingRatio a rB rA) kind) A := by
  classical
  have ha : 0 < a := core.b_pos.trans_le core.order
  have hswap (t : Item) :
      Fintype.card {e : C // (swapKind ∘ kind) e = t} = markingStock h y x t := by
    let e : {e : C // (swapKind ∘ kind) e = t} ≃ {e : C // kind e = swapKind t} :=
      Equiv.subtypeEquiv (Equiv.refl C) (fun c => swap_eq_iff (kind c) t)
    rw [Fintype.card_congr e, hstock]
    cases t <;> rfl
  obtain ⟨A, hA⟩ := marking_inventory_efx a h y x rB rA
    (le_trans (by norm_num) core.ratio_B) (le_trans (by norm_num) core.ratio_A)
    ha hah hT (swapKind ∘ kind) hswap
  have hv : typedInstance (I := Fin (a+b)) (markingType a) (markingRatio a rB rA) (swapKind ∘ kind) =
      typedInstance (fun i => !(markingType a i)) (markingRatio a rB rA) kind := by
    unfold typedInstance
    congr 1
    funext i c
    cases ht : markingType a i <;> cases hc : kind c <;>
      simp only [Function.comp_apply, ht, hc] <;> rfl
  rw [hv] at hA
  exact ⟨A, hA⟩

end EFX.TwoTypes

import G3MixedCover
import EFX.Core.Reductions
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Fintype.Sigma
import Mathlib.Tactic.Ring

/-! The literal bundles of the two-types capacity table, with distinct labeled chore slots. -/
namespace EFX.TwoTypes
open scoped BigOperators
open G3Mixed

private def native (rich : Bool) : Item := if rich then .X else .Y

/-- The cheap and expensive coefficients of a literal bundle. -/
private def coefficients (cheap : Item) : List Item → ℕ × ℕ
  | [] => (0, 0)
  | x :: xs =>
    let c := coefficients cheap xs
    if x = cheap then (c.1 + 1, c.2) else (c.1, c.2 + 1)

private def dominates (cheap : Item) (own rivalPlus : List Item) : Bool :=
  let a := coefficients cheap own
  let b := coefficients cheap rivalPlus
  decide (a.1 + a.2 ≤ b.1 + b.2 ∧ a.2 ≤ b.2)

private def pad (p : Bool) (xs : List Item) : List Item :=
  if p then .X :: xs else xs

private def literalCheck : Bool :=
  [false, true].all fun upper =>
  [false, true].all fun ownType =>
  [false, true].all fun rivalType =>
  [false, true].all fun isPadded =>
  (table upper ownType).all fun own =>
  (table upper rivalType).all fun rival =>
  (pad isPadded own).all fun item =>
    dominates (native ownType) (pad isPadded own) (item :: pad isPadded rival)

theorem literal_table_check : literalCheck = true := by decide +kernel

private theorem bool_mem (b : Bool) : b ∈ [false, true] := by cases b <;> simp

private theorem comparison_checked (upper ownType rivalType isPadded : Bool)
    (own rival : List Item) (item : Item)
    (ho : own ∈ table upper ownType) (hr : rival ∈ table upper rivalType)
    (he : item ∈ pad isPadded own) :
    dominates (native ownType) (pad isPadded own) (item :: pad isPadded rival) = true := by
  have h₁ := (List.all_eq_true.mp literal_table_check) upper (bool_mem upper)
  have h₂ := (List.all_eq_true.mp h₁) ownType (bool_mem ownType)
  have h₃ := (List.all_eq_true.mp h₂) rivalType (bool_mem rivalType)
  have h₄ := (List.all_eq_true.mp h₃) isPadded (bool_mem isPadded)
  have h₅ := (List.all_eq_true.mp h₄) own ho
  have h₆ := (List.all_eq_true.mp h₅) rival hr
  exact (List.all_eq_true.mp h₆) item he

variable {α : Type*} [Field α] [LinearOrder α] [IsStrictOrderedRing α]

def price (cheap : Item) (r : α) (e : Item) : α :=
  if e = cheap then 1 else r

def load (cheap : Item) (r : α) (xs : List Item) : α :=
  (xs.map (price cheap r)).sum

omit [LinearOrder α] [IsStrictOrderedRing α] in
private theorem load_eq_coefficients (c : Item) (r : α) (xs : List Item) :
    load c r xs = (coefficients c xs).1 + r * (coefficients c xs).2 := by
  induction xs with
  | nil => simp [load, coefficients]
  | cons e xs ih =>
    change price c r e + load c r xs = _
    rw [ih]
    by_cases he : e = c <;> simp [price, coefficients, he] <;> ring

private theorem compare_from_certificate (c : Item) (r : α) (h : 1 ≤ r)
    (own rival : List Item) (hc : dominates c own rival = true) :
    load c r own ≤ load c r rival := by
  unfold dominates at hc
  simp only [decide_eq_true_eq] at hc
  rcases hc with ⟨h₁, h₂⟩
  have h₁' : ((coefficients c own).1 : α) + (coefficients c own).2 ≤
      ((coefficients c rival).1 : α) + (coefficients c rival).2 := by exact_mod_cast h₁
  have h₂' : ((coefficients c own).2 : α) ≤ (coefficients c rival).2 := by exact_mod_cast h₂
  have hm := mul_le_mul_of_nonneg_left h₂' (sub_nonneg.mpr h)
  rw [load_eq_coefficients, load_eq_coefficients]
  linarith only [h₁', hm]

/-- Exact ordinary removal comparisons for every literal row, with zero or one
uniform round of first-native chores. The two observer ratios can be chosen independently. -/
theorem table_removal (upper ownType rivalType isPadded : Bool) (r : α) (hr : 1 ≤ r)
    (own rival : List Item) (item : Item)
    (ho : own ∈ table upper ownType) (ht : rival ∈ table upper rivalType)
    (he : item ∈ pad isPadded own) :
    load (native ownType) r (pad isPadded own) ≤
      load (native ownType) r (pad isPadded rival) + price (native ownType) r item := by
  have h := compare_from_certificate _ r hr _ _
    (comparison_checked upper ownType rivalType isPadded own rival item ho ht he)
  change _ ≤ price (native ownType) r item + load (native ownType) r (pad isPadded rival) at h
  simpa only [add_comm] using h

/-- Addition of any number of identical first-native rounds; the exact checked
one-round comparison handles removal of a freshly added chore. -/
theorem table_repeated_rounds (upper ownType rivalType : Bool) (r : α) (hr : 1 ≤ r)
    (own rival : List Item) (item : Item) (k : ℕ)
    (ho : own ∈ table upper ownType) (ht : rival ∈ table upper rivalType)
    (he : item ∈ List.replicate k .X ++ own) :
    load (native ownType) r (List.replicate k .X ++ own) ≤
      load (native ownType) r (List.replicate k .X ++ rival) + price (native ownType) r item := by
  induction k with
  | zero =>
    have hm : item ∈ pad false own := by simpa [pad] using he
    simpa [pad] using table_removal upper ownType rivalType false r hr own rival item ho ht hm
  | succ k ih =>
    rw [List.replicate_succ, List.cons_append] at he ⊢
    rcases List.mem_cons.mp he with hn | hm
    · subst item
      have hb := table_removal upper ownType rivalType true r hr own rival .X ho ht
        (by simp [pad])
      change price (native ownType) r .X + load (native ownType) r own ≤
        price (native ownType) r .X + load (native ownType) r rival +
          price (native ownType) r .X at hb
      have ht' : ∀ w : List Item,
          load (native ownType) r (List.replicate k .X ++ w) =
            load (native ownType) r (List.replicate k .X) + load (native ownType) r w := by
        intro w
        simp [load, List.sum_append]
      change price (native ownType) r .X + load (native ownType) r (List.replicate k .X ++ own) ≤
        price (native ownType) r .X + load (native ownType) r (List.replicate k .X ++ rival) +
          price (native ownType) r .X
      rw [ht', ht']
      linarith
    · have hb := ih hm
      change price (native ownType) r .X + load (native ownType) r (List.replicate k .X ++ own) ≤
        price (native ownType) r .X + load (native ownType) r (List.replicate k .X ++ rival) +
          price (native ownType) r item
      linarith

section DistinctSlots

variable {I : Type*} [Fintype I] [DecidableEq I]

abbrev ChoreSlot (rows : I → List Item) := Σ i : I, Fin (rows i).length

def slotAllocation (rows : I → List Item) : Ownership I (ChoreSlot rows) := Sigma.fst

def slotInstance (rich : I → Bool) (ratio : I → α) (rows : I → List Item) :
    Instance I (ChoreSlot rows) α :=
  ⟨fun i e => price (native (rich i)) (ratio i) ((rows e.1).get e.2)⟩

omit [LinearOrder α] [IsStrictOrderedRing α] in
theorem slots_cost (rich : I → Bool) (ratio : I → α) (rows : I → List Item) (i j : I) :
    bundleCost (slotInstance rich ratio rows) i (bundle (slotAllocation rows) j) =
      load (native (rich i)) (ratio i) (rows j) := by
  rw [bundleCost_eq_sum_ite, Fintype.sum_sigma]
  simp only [slotAllocation, slotInstance]
  simp_rw [Finset.sum_ite_irrel, Finset.sum_const_zero]
  rw [Finset.sum_ite_eq']
  simp only [Finset.mem_univ, if_true]
  rw [← List.sum_ofFn]
  change (List.ofFn (fun t : Fin (rows j).length =>
    price (native (rich i)) (ratio i) (rows j)[t.val])).sum = _
  rw [List.ofFn_getElem_eq_map]
  rfl

/-- Literal rows give actual EFX over distinct chore slots, allowing arbitrary
numbers of agents, arbitrary valid ratios, and any number of uniform native rounds. -/
theorem table_slots_efx (upper : Bool) (rich : I → Bool) (ratio : I → α)
    (hr : ∀ i, 1 ≤ ratio i) (rows : I → List Item)
    (ht : ∀ i, rows i ∈ table upper (rich i)) (k : ℕ) :
    let padded := fun i => List.replicate k .X ++ rows i
    IsEFX (slotInstance rich ratio padded) (slotAllocation padded) := by
  dsimp
  rw [efx_iff_add]
  intro i j e he
  obtain ⟨owner, slot⟩ := e
  change owner = i at he
  subst owner
  rw [slots_cost, slots_cost]
  exact table_repeated_rounds upper (rich i) (rich j) (ratio i) (hr i)
    (rows i) (rows j) _ k (ht i) (ht j) (List.get_mem _ _)

/-- The actual type of a particular labeled slot, not a multiset count. -/
def slotKind {rows : I → List Item} (e : ChoreSlot rows) : Item := (rows e.1).get e.2

def typedInstance {C : Type*} (rich : I → Bool) (ratio : I → α) (kind : C → Item) :
    Instance I C α :=
  ⟨fun i e => price (native (rich i)) (ratio i) (kind e)⟩

/-- Fiber counts suffice to realize the table construction on a given finite
inventory, with no duplicated or omitted labels. -/
theorem table_inventory_efx {C : Type*} [Fintype C] [DecidableEq C]
    (upper : Bool) (rich : I → Bool) (ratio : I → α) (kind : C → Item)
    (hr : ∀ i, 1 ≤ ratio i) (rows : I → List Item)
    (ht : ∀ i, rows i ∈ table upper (rich i)) (k : ℕ)
    (hcounts : let padded := fun i => List.replicate k .X ++ rows i
      ∀ t : Item, Fintype.card {e : ChoreSlot padded // slotKind e = t} =
        Fintype.card {e : C // kind e = t}) :
    ∃ A : Ownership I C, IsEFX (typedInstance rich ratio kind) A := by
  classical
  let padded := fun i => List.replicate k .X ++ rows i
  let e (t : Item) : {x : ChoreSlot padded // slotKind x = t} ≃ {y : C // kind y = t} :=
    Fintype.equivOfCardEq (hcounts t)
  let σ : ChoreSlot padded ≃ C := Equiv.ofFiberEquiv e
  have hk (x : ChoreSlot padded) : kind (σ x) = slotKind x := Equiv.ofFiberEquiv_map e x
  have hv : relabel (slotInstance rich ratio padded) (Equiv.refl I) σ =
      typedInstance rich ratio kind := by
    unfold relabel slotInstance typedInstance
    congr 1
    funext i y
    have he : kind y = slotKind (σ.symm y) := by simpa using hk (σ.symm y)
    change price (native (rich i)) (ratio i) (slotKind (σ.symm y)) =
      price (native (rich i)) (ratio i) (kind y)
    rw [← he]
  have hs := (relabel_efx_iff (slotInstance rich ratio padded) (slotAllocation padded)
    (Equiv.refl I) σ).mpr (table_slots_efx upper rich ratio hr rows ht k)
  rw [hv] at hs
  exact ⟨_, hs⟩

end DistinctSlots

end EFX.TwoTypes

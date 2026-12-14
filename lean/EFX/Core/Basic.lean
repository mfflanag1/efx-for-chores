import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Data.Fintype.Sum

/-! Shared cost and ownership operations. Finite types permit disjoint extensions without casts. -/

namespace EFX
open scoped BigOperators

structure Instance (Agent Chore α : Type*) where
  cost : Agent → Chore → α

abbrev ChoreInstance (n m : ℕ) (α : Type*) := Instance (Fin n) (Fin m) α
abbrev Ownership (Agent Chore : Type*) := Chore → Agent
abbrev Allocation (n m : ℕ) := Ownership (Fin n) (Fin m)

variable {I C α : Type*}

def IsCommonBivalued [One α] [LE α] (v : Instance I C α) (r : α) : Prop :=
  1 ≤ r ∧ ∀ i e, v.cost i e = 1 ∨ v.cost i e = r

def IsPersonalizedBivalued [Zero α] [LE α] (v : Instance I C α) : Prop :=
  ∃ a b : I → α, (∀ i, 0 ≤ a i ∧ a i ≤ b i) ∧
    ∀ i e, v.cost i e = a i ∨ v.cost i e = b i

def bundle [Fintype C] [DecidableEq I] (A : Ownership I C) (i : I) : Finset C :=
  Finset.univ.filter (fun e => A e = i)

@[simp] theorem mem_bundle [Fintype C] [DecidableEq I] (A : Ownership I C)
    (i : I) (e : C) : e ∈ bundle A i ↔ A e = i := by simp [bundle]

def bundleCost [AddCommMonoid α] (v : Instance I C α) (i : I) (P : Finset C) : α :=
  ∑ e ∈ P, v.cost i e

def IsEFX [Fintype C] [DecidableEq C] [DecidableEq I] [AddCommMonoid α] [LE α]
    (v : Instance I C α) (A : Ownership I C) : Prop :=
  ∀ i j e, e ∈ bundle A i →
    bundleCost v i ((bundle A i).erase e) ≤ bundleCost v i (bundle A j)

theorem efx_iff_add [Fintype C] [DecidableEq C] [DecidableEq I]
    [Ring α] [LinearOrder α] [IsOrderedRing α]
    (v : Instance I C α) (A : Ownership I C) :
    IsEFX v A ↔ ∀ i j e, A e = i →
      bundleCost v i (bundle A i) ≤ bundleCost v i (bundle A j) + v.cost i e := by
  constructor
  · intro h i j e he
    have hm := (mem_bundle A i e).mpr he
    have hs : bundleCost v i ((bundle A i).erase e) + v.cost i e =
        bundleCost v i (bundle A i) := Finset.sum_erase_add _ _ hm
    rw [← hs]
    exact add_le_add (h i j e hm) le_rfl
  · intro h i j e he
    have hs : bundleCost v i ((bundle A i).erase e) + v.cost i e =
        bundleCost v i (bundle A i) := Finset.sum_erase_add _ _ he
    exact le_of_add_le_add_right (hs ▸ h i j e ((mem_bundle A i e).mp he))

end EFX

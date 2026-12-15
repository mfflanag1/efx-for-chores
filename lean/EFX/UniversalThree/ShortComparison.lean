import EFX.Core.Basic
import Mathlib.Tactic

namespace EFX.UniversalThree
open scoped BigOperators

variable {α : Type*} [Field α] [LinearOrder α] [IsStrictOrderedRing α]

/-- The observer picked before the rival in every full round. The prefix
(if any) can always be paid for by the deletion. -/
theorem short_earlier (q : ℕ) (a b : ℕ → α) (x y d : α)
    (hxy : x ≤ d) (hy : 0 ≤ y)
    (hab : ∀ k < q, a k ≤ b k) :
    x + (∑ k ∈ Finset.range q, a k) - d ≤ y + ∑ k ∈ Finset.range q, b k := by
  have h := Finset.sum_le_sum (s := Finset.range q) (fun k hk =>
    hab k (Finset.mem_range.mp hk))
  linarith

/-- The observer picked after the rival in every full round. Charge each
nonfinal full-round pick to the rival's next pick. The first rival pick
plus one more unit pays for the unmatched final full-round pick. -/
theorem short_later_succ (q : ℕ) (a b : ℕ → α) (x y d : α)
    (hlast : a q ≤ 2) (hfirst : 1 ≤ b 0)
    (hpay : 1 ≤ d - x + y)
    (hab : ∀ k < q, a k ≤ b (k + 1)) :
    x + (∑ k ∈ Finset.range (q+1), a k) - d ≤
      y + ∑ k ∈ Finset.range (q+1), b k := by
  have h := Finset.sum_le_sum (s := Finset.range q) (fun k hk =>
    hab k (Finset.mem_range.mp hk))
  rw [Finset.sum_range_succ, Finset.sum_range_succ']
  linarith

/-- Deletion comparisons for the initial-prefix plus full-round schedule.
`x` and `y` are the observer's costs for the two prefix picks, or zero
when a prefix pick is absent. The implication with `y` encodes that
the prefix is an initial segment of the common full-round order. -/
theorem short_compare (q : ℕ) (a b : ℕ → α) (x y d : α)
    (hx : x ≤ d) (hy : 0 ≤ y) (hd : 1 ≤ d)
    (ha : ∀ k < q, a k ≤ 2) (hb : ∀ k < q, 1 ≤ b k)
    (horder : (∀ k < q, a k ≤ b k) ∨
      ((x = 0 ∨ 1 ≤ y) ∧ (∀ k, k+1 < q → a k ≤ b (k+1)))) :
    x + (∑ k ∈ Finset.range q, a k) - d ≤ y + ∑ k ∈ Finset.range q, b k := by
  rcases horder with h | ⟨hp,h⟩
  · exact short_earlier q a b x y d hx hy h
  cases q with
  | zero => simpa using (show x - d ≤ y by linarith)
  | succ n =>
    apply short_later_succ n a b x y d (ha n (by omega)) (hb 0 (by omega))
    · rcases hp with hzero | hy'
      · rw [hzero]
        linarith
      · linarith
    · exact fun k hk => h k (by omega)

/-- Slot labels encode precisely one initial short prefix followed by
full rounds. This does not identify or discard any chore labels. -/
abbrev ShortSlot (n s q : ℕ) := Fin s ⊕ (Fin q × Fin n)

def shortSlotTime {n s q : ℕ} : ShortSlot n s q → ℕ
  | .inl i => i.val
  | .inr (k,i) => s + k.val*n + i.val

def shortSlotOwner {n s q : ℕ} (hs : s ≤ n) : ShortSlot n s q → Fin n
  | .inl i => i.castLE hs
  | .inr (_,i) => i

theorem shortSlot_prefix_before {n s q : ℕ} (i : Fin s) (u : Fin q × Fin n) :
    shortSlotTime (Sum.inl i : ShortSlot n s q) <
      shortSlotTime (Sum.inr u : ShortSlot n s q) := by
  have := i.isLt
  simp only [shortSlotTime]
  omega

theorem shortSlot_same_round {n s q : ℕ} (k : Fin q) (i j : Fin n) (h : i ≤ j) :
    shortSlotTime (Sum.inr (k,i) : ShortSlot n s q) ≤
      shortSlotTime (Sum.inr (k,j) : ShortSlot n s q) := by
  change i.val ≤ j.val at h
  simp only [shortSlotTime]
  omega

theorem shortSlot_later_round {n s q : ℕ} (k l : Fin q) (i j : Fin n) (h : k < l) :
    shortSlotTime (Sum.inr (k,i) : ShortSlot n s q) <
      shortSlotTime (Sum.inr (l,j) : ShortSlot n s q) := by
  change k.val < l.val at h
  have hh := Nat.mul_le_mul_right n (show k.val + 1 ≤ l.val by omega)
  rw [Nat.add_mul, Nat.one_mul] at hh
  have hi := i.isLt
  simp only [shortSlotTime]
  omega

/-- A slot bijection is greedy when the assigned label is cheapest for
the slot's owner among all labels assigned at this or a later slot. -/
def ShortGreedy {n s q : ℕ} {C : Type*} (hs : s ≤ n)
    (v : EFX.Instance (Fin n) C α) (pick : ShortSlot n s q ≃ C) : Prop :=
  ∀ t u, shortSlotTime t ≤ shortSlotTime u →
    v.cost (shortSlotOwner hs t) (pick t) ≤ v.cost (shortSlotOwner hs t) (pick u)

def shortFullCost {n s q : ℕ} {C : Type*} (v : EFX.Instance (Fin n) C α)
    (pick : ShortSlot n s q ≃ C) (i j : Fin n) (k : ℕ) : α :=
  if hk : k < q then v.cost i (pick (.inr (⟨k,hk⟩,j))) else 0

def shortPrefixCost {n s q : ℕ} {C : Type*} (v : EFX.Instance (Fin n) C α)
    (pick : ShortSlot n s q ≃ C) (i j : Fin n) : α :=
  if hj : j.val < s then v.cost i (pick (.inl ⟨j.val,hj⟩)) else 0

/-- All deletion comparisons for the actual chore labels in a greedy
bijection. The displayed sum is its prefix pick plus its full-round picks. -/
theorem short_trace_compare {n s q : ℕ} {C : Type*} (hs : s ≤ n)
    (v : EFX.Instance (Fin n) C α) (pick : ShortSlot n s q ≃ C)
    (hg : ShortGreedy hs v pick) (hv : ∀ i e, 1 ≤ v.cost i e ∧ v.cost i e ≤ 2)
    (i j : Fin n) (del : ShortSlot n s q) (hd : shortSlotOwner hs del = i) :
    shortPrefixCost v pick i i + (∑ k ∈ Finset.range q, shortFullCost v pick i i k) -
      v.cost i (pick del) ≤
      shortPrefixCost v pick i j + ∑ k ∈ Finset.range q, shortFullCost v pick i j k := by
  apply short_compare
  · unfold shortPrefixCost
    split
    · rename_i hi
      have hown : shortSlotOwner hs (Sum.inl ⟨i.val,hi⟩ : ShortSlot n s q) = i := by
        apply Fin.ext
        rfl
      rw [← hown] at hd
      have ht : shortSlotTime (Sum.inl ⟨i.val,hi⟩ : ShortSlot n s q) ≤ shortSlotTime del := by
        cases del with
        | inl l =>
          have hval := congrArg Fin.val hd
          exact le_of_eq hval.symm
        | inr u => exact le_of_lt (shortSlot_prefix_before ⟨i.val,hi⟩ u)
      simpa only [hown] using hg _ _ ht
    · exact le_trans zero_le_one (hv _ _).1
  · unfold shortPrefixCost
    split
    · exact le_trans zero_le_one (hv _ _).1
    · exact le_rfl
  · exact (hv _ _).1
  · intro k hk
    rw [shortFullCost, dif_pos hk]
    exact (hv _ _).2
  · intro k hk
    rw [shortFullCost, dif_pos hk]
    exact (hv _ _).1
  · by_cases h : i ≤ j
    · left
      intro k hk
      simp only [shortFullCost, dif_pos hk]
      exact hg _ _ (shortSlot_same_round ⟨k,hk⟩ i j h)
    · right
      refine ⟨?_,?_⟩
      · by_cases hi : i.val < s
        · right
          have hji : j.val < i.val := lt_of_not_ge h
          rw [shortPrefixCost, dif_pos (hji.trans hi)]
          exact (hv _ _).1
        · left
          rw [shortPrefixCost, dif_neg hi]
      · intro k hk
        have hk' : k < q := by omega
        simp only [shortFullCost, dif_pos hk, dif_pos hk']
        exact hg _ _ (le_of_lt (shortSlot_later_round ⟨k,hk'⟩ ⟨k+1,hk⟩ i j
          (show k < k+1 by omega)))

#print axioms short_trace_compare

example :
    ((List.finRange 3).flatMap fun k => (List.finRange 2).map fun i =>
      shortSlotTime (Sum.inr (k,i) : ShortSlot 2 1 3)) = [1, 2, 3, 4, 5, 6] := by decide

example :
    (1 : ℚ) + (2 + 2) - 1 = 1 + (1 + 2) := by norm_num

#print axioms shortSlot_prefix_before
#print axioms shortSlot_same_round
#print axioms shortSlot_later_round
#print axioms short_compare
end EFX.UniversalThree

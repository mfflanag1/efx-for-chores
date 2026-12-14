import EFX.TwoTypes.Table

/-! From the numerical seating certificate to one distinct literal row per owner. -/
namespace EFX.TwoTypes
open G3Mixed
open Item

def inventoryCount (t : Item) (first second : List (List Item)) : ℕ :=
  ((first ++ second).map (List.count t)).sum

/-- The seat and stock data for a successful capacity allocation, in the
paper's first/second orientation, where the two native kinds are X and Y. -/
def CapacityRows (upper : Bool) (g j s ell v : ℕ) (first second : List (List Item)) : Prop :=
  first.length = g ∧ second.length = j ∧
    (∀ w ∈ first, w ∈ table upper true) ∧ (∀ w ∈ second, w ∈ table upper false) ∧
    inventoryCount H first second = g + j - s ∧
    inventoryCount X first second = s + ell ∧ inventoryCount Y first second = s + v

private theorem lowRows (g j s ell v i c f : ℕ)
    (hi : i ≤ g) (hc : c ≤ j) (hsum : i + c + s = g + j)
    (hf : f ≤ c) (hfl : f ≤ ell) (hx : ell - f ≤ i) (hy : v ≤ c - f) :
    ∃ a b, CapacityRows false g j s ell v a b := by
  let a := List.replicate (ell - f) [H, X] ++
    List.replicate (i - (ell - f)) [H] ++ List.replicate (g - i) [X, Y]
  let b := List.replicate f [H, X] ++ List.replicate v [H, Y] ++
    List.replicate (c - f - v) [H] ++ List.replicate (j - c) [X, Y]
  refine ⟨a, b, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · simp [a]; omega
  · simp [b]; omega
  · simp [a, table, List.mem_replicate]; tauto
  · simp [b, table, List.mem_replicate]; tauto
  · simp [inventoryCount, a, b, List.sum_replicate]; omega
  · simp [inventoryCount, a, b, List.sum_replicate]; omega
  · simp [inventoryCount, a, b, List.sum_replicate]; omega

private theorem highRows (g j s ell v i c f : ℕ)
    (hi : i ≤ g) (hc : c ≤ j) (hsum : i + c + s = g + j)
    (hf : f ≤ c) (hfl : f ≤ ell)
    (hxlo : i ≤ ell - f) (hxhi : ell - f ≤ g + i)
    (hylo : c - f ≤ v) (hyhi : v ≤ j + c - 2*f) :
    ∃ a b, CapacityRows true g j s ell v a b := by
  let x := ell - f - i
  let y := v - (c - f)
  let xh := min i x
  let xp := x - xh
  let yh := min (c - f) y
  let yp := y - yh
  have hx₁ : xh ≤ i := Nat.min_le_left _ _
  have hx₂ : xp ≤ g - i := by dsimp [xp, xh, x]; omega
  have hx₃ : xh + xp = x := by dsimp [xp, xh]; omega
  have hy₁ : yh ≤ c - f := Nat.min_le_left _ _
  have hy₂ : yp ≤ j - c := by dsimp [yp, yh, y]; omega
  have hy₃ : yh + yp = y := by dsimp [yp, yh]; omega
  let a := List.replicate xh [H,X,X] ++ List.replicate (i - xh) [H,X] ++
    List.replicate xp [X,Y,X] ++ List.replicate (g - i - xp) [X,Y]
  let b := List.replicate f [H,X] ++ List.replicate yh [H,Y,Y] ++
    List.replicate (c - f - yh) [H,Y] ++
    List.replicate yp [X,Y,Y] ++ List.replicate (j - c - yp) [X,Y]
  refine ⟨a, b, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · simp [a]; omega
  · simp [b]; omega
  · simp [a, table, List.mem_replicate]; tauto
  · simp [b, table, List.mem_replicate]; tauto
  · simp [inventoryCount, a, b, List.sum_replicate]; omega
  · simp [inventoryCount, a, b, List.sum_replicate]
    dsimp [x] at hx₃
    omega
  · simp [inventoryCount, a, b, List.sum_replicate]
    dsimp [y] at hy₃
    omega

/-- Manuscript capacity lemma, including conversion from the original integer
seat certificate to nonnegative row multiplicities with the exact inventory. -/
theorem capacity_rows (g j s ell v : ℕ) (hg : 0 < g) (hj : 0 < j)
    (hs : 0 < s) (hh : s + j ≤ g + j) (hl : ell < g + j) (hv : v < j)
    (hwidth : ell ≤ 2*g ∨ (ell : ℤ) < 3*(g : ℤ) - s) :
    ∃ upper a b, CapacityRows upper g j s ell v a b := by
  obtain ⟨upper, i, f, hf⟩ := capacity_cover (g : ℤ) (j : ℤ) (s : ℤ) (ell : ℤ) (v : ℤ)
    (by exact_mod_cast hg) (by exact_mod_cast hj) (by exact_mod_cast hs)
    (by omega) (by omega) (by exact_mod_cast hl) (by omega) (by exact_mod_cast hv)
    (hwidth.imp (fun h => by exact_mod_cast h) id)
  let c : ℤ := g+j-s-i
  change 0 ≤ i ∧ i ≤ g ∧ 0 ≤ c ∧ c ≤ j ∧ 0 ≤ f ∧ f ≤ c ∧ f ≤ ell ∧
    (if upper then i ≤ ell-f ∧ ell-f ≤ g+i ∧ c-f ≤ v ∧ v ≤ j+c-2*f
      else ell-f ≤ i ∧ v ≤ c-f) at hf
  obtain ⟨hi₀, hi, hc₀, hc, hf₀, hfc, hfl, hbounds⟩ := hf
  have hi' : i.toNat ≤ g := by omega
  have hc' : c.toNat ≤ j := by omega
  have hsum : i.toNat + c.toNat + s = g + j := by dsimp [c] at *; omega
  have hfc' : f.toNat ≤ c.toNat := by omega
  have hfl' : f.toNat ≤ ell := by omega
  cases upper with
  | false =>
    simp only [Bool.false_eq_true, if_false] at hbounds
    obtain ⟨a,b,h⟩ := lowRows g j s ell v i.toNat c.toNat f.toNat
      hi' hc' hsum hfc' hfl' (by omega) (by omega)
    exact ⟨false,a,b,h⟩
  | true =>
    simp only [if_true] at hbounds
    obtain ⟨a,b,h⟩ := highRows g j s ell v i.toNat c.toNat f.toNat
      hi' hc' hsum hfc' hfl' (by omega) (by omega) (by omega) (by omega)
    exact ⟨true,a,b,h⟩

private theorem list_count_eq_sum (row : List Item) (t : Item) :
    List.count t row = ∑ i : Fin row.length, if row.get i = t then 1 else 0 := by
  rw [← List.sum_ofFn]
  change _ = (List.ofFn (fun i : Fin row.length => if row[i.val] = t then 1 else 0)).sum
  rw [List.ofFn_getElem_eq_map row (fun x => if x = t then 1 else 0)]
  induction row with
  | nil => rfl
  | cons e row ih =>
    by_cases he : e = t <;> simp [he, ih, Nat.add_comm]

theorem slot_fiber_count {I : Type*} [Fintype I]
    (rows : I → List Item) (t : Item) :
    Fintype.card {e : ChoreSlot rows // slotKind e = t} = ∑ i, List.count t (rows i) := by
  classical
  calc
    _ = ∑ e : ChoreSlot rows, if slotKind e = t then (1 : ℕ) else 0 := by
      rw [Fintype.card_subtype]
      simp
    _ = _ := by
      rw [Fintype.sum_sigma]
      simp only [slotKind, list_count_eq_sum]
      apply Finset.sum_congr rfl
      intro i _
      apply Finset.sum_congr rfl
      intro x _
      simp

private theorem rows_stock (a b : List (List Item)) {g j : ℕ}
    (ha : a.length = g) (hb : b.length = j) (t : Item) :
    let rows := Sum.elim (fun i : Fin g => a.get (Fin.cast ha.symm i))
                         (fun i : Fin j => b.get (Fin.cast hb.symm i))
    (∑ i, List.count t (rows i)) = inventoryCount t a b := by
  subst g
  subst j
  dsimp
  rw [Fintype.sum_sum_type]
  simp only [inventoryCount, List.map_append, List.sum_append]
  congr 1
  · rw [← List.sum_ofFn]
    change (List.ofFn (fun i : Fin a.length => List.count t a[i.val])).sum = _
    rw [List.ofFn_getElem_eq_map]
  · rw [← List.sum_ofFn]
    change (List.ofFn (fun i : Fin b.length => List.count t b[i.val])).sum = _
    rw [List.ofFn_getElem_eq_map]

def capacityStock (g j s ell v k : ℕ) : Item → ℕ
  | H => g + j - s
  | X => s + ell + k * (g + j)
  | Y => s + v

def groupType {g j : ℕ} : Fin g ⊕ Fin j → Bool := Sum.elim (fun _ => true) (fun _ => false)

/-- The capacity part of the manuscript realizes the table on the given chores,
restores any number of first-native rounds and produces an actual EFX allocation.
No marking-case or global two-type theorem is asserted here. -/
theorem capacity_inventory_efx {C α : Type*} [Fintype C] [DecidableEq C]
    [Field α] [LinearOrder α] [IsStrictOrderedRing α]
    (g j s ell v k : ℕ) (kind : C → Item) (ratio : Fin g ⊕ Fin j → α)
    (hr : ∀ i, 1 ≤ ratio i) (hg : 0 < g) (hj : 0 < j)
    (hs : 0 < s) (hh : s + j ≤ g + j) (hl : ell < g + j) (hv : v < j)
    (hwidth : ell ≤ 2*g ∨ (ell : ℤ) < 3*(g : ℤ) - s)
    (hstock : ∀ t, Fintype.card {e : C // kind e = t} = capacityStock g j s ell v k t) :
    ∃ A : Ownership (Fin g ⊕ Fin j) C, IsEFX (typedInstance groupType ratio kind) A := by
  classical
  obtain ⟨upper, a, b, ha, hb, hA, hB, hH, hX, hY⟩ :=
    capacity_rows g j s ell v hg hj hs hh hl hv hwidth
  let rows := Sum.elim (fun i : Fin g => a.get (Fin.cast ha.symm i))
                       (fun i : Fin j => b.get (Fin.cast hb.symm i))
  have hrows : ∀ i, rows i ∈ table upper (groupType i) := by
    intro i
    cases i with
    | inl i => exact hA _ (List.get_mem _ _)
    | inr i => exact hB _ (List.get_mem _ _)
  apply table_inventory_efx upper groupType ratio kind hr rows hrows k
  dsimp
  intro t
  rw [hstock, slot_fiber_count]
  simp only [List.count_append, Finset.sum_add_distrib, Finset.sum_const,
    Finset.card_univ, nsmul_eq_mul, Fintype.card_sum, Fintype.card_fin]
  rw [rows_stock a b ha hb t]
  cases t <;> simp [capacityStock, List.count_replicate, hH, hX, hY, Nat.add_comm, Nat.mul_comm]

end EFX.TwoTypes

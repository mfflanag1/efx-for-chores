# Two types: direct marking on labeled chores

This slice implements manuscript Lemma `lem:mark` in both orientations. It is
not the full common-pair or two-type existence theorem. The reduced stock
consists only of H, X and Y. Costs use the normalized positive pair
`{1, r}`; type A's native kind is X and type B's is Y.

| Manuscript step | Lean declaration |
| --- | --- |
| Seed h+y piles once; add each of x native chores to a weak-minimum A pile | `seeded_greedy`: exact X stock, all type-A removals, seeded differences at most one, and seeded-to-unseeded native-count inequality. Ties choose the largest index, maintaining seeded counts in ascending order. |
| Give the first b seeded piles to B; give the last y seeds kind Y | `markedRows`, `marking_slots_efx`: b≤h ensures B keeps the H prefix. The largest B native count gives the lower bound on all B rival costs, including potentially empty unseeded piles. |
| Exact counts and no duplicate or missing labels | `marked_fiber_stock`, `marking_inventory_efx`: match each fiber by a bijection, then use Phase 0 relabeling. |
| Published assumptions `eq:core` with h≥b and h+y≤n; exchanged roles with h≥a and h+x≤n | `MarkingCore`, `manuscript_marking`, `manuscript_marking_swapped`. The latter explicitly swaps X and Y and then identifies the transported costs with the original costs. |

The construction proves the stronger range r_A,r_B ≥ 1 and arbitrary x ≥ 0,
with no core-size restriction. That stronger range is claimed only for the
marking case. Both manuscript wrappers retain every printed core hypothesis.
The direct wrapper indexes B agents first; the symmetric wrapper indexes A
agents first. These are just enumerations of the two type groups.

Proofs are unbounded over finite inputs. The three exact fixtures exercise
the full core hypotheses in both orientations and the relaxed boundary with
zero X chores and equal levels.

The import depends on the audited capacity slice at
`0e137a2f0a842e98480484aaae27ca5c137491da` (PR #2): its general
`slot_fiber_count` bridge and literal-table module are reused, but the
capacity seating theorem is not a premise of the marking argument. No legacy
or Phase 0 source is modified.

From the pinned Lake project:

```sh
lake exe cache get
lake build
lake env lean EFX/TwoTypes/MarkingAudit.lean
```

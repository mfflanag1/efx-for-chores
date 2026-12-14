# Two types: capacity table and labeled realization

This is one dependency-complete slice of Phase 1.1. It proves the capacity-table
case on actual finite instances, including all reserved rounds of the first
native kind. It is not the separate marking lemma or the full two-type EFX
theorem. The two group ratios may differ, and there is no bound on agent or chore
counts. It applies in particular when both groups share one positive pair.

| Manuscript | Lean |
| --- | --- |
| Capacity, `lem:cap`; width hypothesis `eq:width` | `G3Mixed.capacity_cover` covers the five integer seat cases. `EFX.TwoTypes.capacity_rows` then constructs complete rows for both groups from any winning band, including mandatory and optional seats, and proves exact H/R/S counts. The right-hand width inequality is over integers, not truncated natural subtraction. |
| Literal `tab:bundles` and admissibility of every owner's removal | `G3Mixed.table` is reused unchanged. `literal_table_check` checks the 694 literal occurrence comparisons, including one extra first-native item on every pile. `table_removal` uses the linear coefficients and the endpoint at one, so the numerical comparisons hold for all real ratios at least one. The legacy certificate at endpoint two remains byte-identical. |
| Completion after restoring the reserved full rounds of first-native chores | `table_repeated_rounds` lifts the one-round comparison to every natural round count; if a removed first-native chore is newly added, the one-round comparison supplies exactly that case. |
| Actual allocation on a given labeled inventory | `table_slots_efx` uses a distinct dependent slot for every occurrence, and `table_inventory_efx` transfers the allocation by a kind-preserving fiber equivalence. `capacity_inventory_efx` composes seat construction, stock counting, this transfer, and the EFX theorem. R and S are denoted by X and Y after orienting the groups. |
| `lem:mark` (the alternate marking case) | Not proved here. The original `G3Mixed.marks` is the numerical eligibility bound only; seeded greedy placement, pile balance, selecting owners and eligible marks remain separate. |
| `G3Mixed.orient` | Original arithmetic orientation is unchanged and not composed into the full main theorem in this slice. |

The example audits seven distinct labels, two identical full rounds for each
owner, and real ratios one and irrational square root of two. The EFX claim
uses every individual removal, including repeated cost types with distinct
identities. Costs are normalized in the model to the positive pair
`{1, ratio i}`; Phase 0 proves positive rescaling invariance.

From the pinned Lake project, run:

```sh
lake exe cache get
lake build
lake env lean EFX/TwoTypes/Audit.lean
```

This source delta changes only the root Lean import list and adds files below
`lean/EFX/TwoTypes/`. It does not edit the manuscript, legacy module, Phase 0
definitions, or dependency lock.

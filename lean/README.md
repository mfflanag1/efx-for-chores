# Bi-valued chore EFX formalization: core checkpoint

This Lake project preserves the original `G3MixedCover.lean` and establishes
shared definitions and reusable reductions. It does not yet claim end-to-end
formalization of any of the associated EFX papers.

## Statement fidelity

| Mathematical source | Lean declaration and scope |
| --- | --- |
| Complete allocation and chore EFX | `EFX.Allocation` is `Fin m → Fin n`; `EFX.IsEFX` quantifies over all owners, rivals and every removal from the owner's own bundle. `EFX.efx_iff_add` is the addition-form equivalence without truncated subtraction. |
| Common normalized pair vs. personalized weakly ordered nonnegative pair | `EFX.IsCommonBivalued` and `EFX.IsPersonalizedBivalued` are separate predicates. The latter includes zero rows and coincident cost levels. The scalar is not restricted to rational or integral ratios. |
| Positive row scaling; agent and chore renaming | `EFX.scale_efx_iff` uses one strictly positive multiplier per agent; `EFX.relabel_efx_iff` renames each type by any equivalence. |
| Affine lower-endpoint and slope test, including equality | `EFX.affine_ray_iff` states both directions for a closed ray over an ordered field. It is not the different two-endpoint test on a bounded price cube. |
| Kobayashi–Mahara–Sakamoto, Lemma 4.2; four-agent manuscript `lem:insert` | `EFX.kms_insert_card` takes a nonempty set of agents and a fresh chore with weakly minimum cost for at least `n - 1` agents. `EFX.kms_insert` states the equivalent exceptional-agent hypothesis. The conclusion may permute complete physical bundles. No assumption of strict minima, positive low costs or preexisting nonempty bundles. |
| Four-agent manuscript `eq:extra`, `lem:round` | `EFX.Protected` writes the same comparison in addition form. `EFX.rounds_efx_protected` adds any finite collection of rounds, each with one fresh chore per agent and its own cheap set contained in the fixed protected set. It preserves both EFX and protection, including mixed rounds, empty cheap sets, zero rounds and initially empty bundles. Instantiating upper costs by one and lower costs by the given personalized normalized values recovers the manuscript. `EFX.round_efx_protected` is the single-round form. |

The core uses an ordered field and finite index types (including their
zero-cardinality cases where the claim allows). The insertion theorem excludes
zero agents, because a fresh chore must have an owner. The examples check
empty and singleton bundles, equal cost levels, the actual irrational ratio
`√2` over the reals, and a case in which attaching a new chore without
permuting bundles fails for both destinations.

## Reproduce

From this directory with the pinned toolchain:

```sh
lake exe cache get
lake build
lake env lean EFX/Audit.lean
```

The dependency manifest pins Mathlib v4.32.2. The audit prints each exported
theorem's kernel dependencies. The original legacy file prints its own audit
when built.

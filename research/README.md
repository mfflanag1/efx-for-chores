# Research map

[Main page](../README.md) · [Reproduction guide](../REPRODUCING.md) · 12 December 2026

A **row** records one agent's costs. A **mask** lists the agents who pay their lower cost for a particular chore. Its multiplicity counts chores with that same list. A common positive cost pair can be scaled to $\{1,r\}$ with $r\ge 1$. With personalized costs, each agent has a separate pair. Some results allow a zero lower cost, in which case deleting a free chore still counts in the EFX test.

## Existence and efficiency

| Question | What the results cover |
|---|---|
| Two types | The [main paper](../manuscript.pdf) gives polynomial-time EFX for arbitrary positive pairs. Its common-pair results include a sharp uniform guarantee for EFX with fractional Pareto optimality (fPO) and a family where compatibility disappears and returns as the ratio grows. |
| Two types with fPO | Later notes propose [unequal-ratio criteria](research_2026-12-12/CLASSIFICATION.md) and [common-ratio windows](research_2026-12-12/push222/diagonal/DIAGONAL.md) for fixed group sizes. The [classification code](research_2026-12-12/push222/compatibility.py) asks whether **every** inventory works. The [decision algorithm](research_2026-12-12/decide.py) tests one inventory. These extensions are separate from the main paper. |
| Free chores | The [strong EFX argument](research_2026-12-12/zero/README.md) allows any population and costs $\{0,\alpha_i,\beta_i\}$ with $0<\alpha_i\le\beta_i\le 2\alpha_i$. A [two-type extension](research_2026-12-12/push222/zeros/RESULT.md) covers specified inventories at larger ratios. |
| Three types | The [computer-assisted result](research_2026-12-12/push222/THREE_TYPES.md) covers five through eight agents sharing a positive pair, plus nine and ten when there is a singleton group. Use the [extensions archive](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-12/efx-extensions.zip) for the constructor's large input tables. |
| Four agents | The [standalone paper and supplement](https://github.com/mfflanag1/four-agent-efx) allow unrelated nonnegative pairs and characterize when the reduced instance needs one binary cost comparison. |
| Five agents | The [standalone paper](five_paper/output/pdf/efx-five-agents.pdf) covers every finite inventory with a common positive pair. On separated residual rows it also gives a core of at most sixteen chores and batches that can be retained in any subcollection. See the [precise hypotheses](five_paper/README.md) and [allocator](five_paper/supplement/five_unrestricted/README.md). |

## Six agents

Set aside each chore cheap for at least five agents. Count repeated occurrences separately. These papers build on each other.

1. [Matching and EFX](repair/output/pdf/efx-six-matching.pdf) gives reductions using cheap neighbors, repeated masks and ways to restore removed chores. Earlier cases include [at most four distinct rows](six_agents/close/RESULT.md) and [groups with too few cheap neighbors](six_agents/struct/README.md).
2. [Residues and robust matchings](sevenplus/output/pdf/efx-six-residues.pdf) studies multiplicities modulo six. At least eight nonempty masks must have nonzero remainders in a counterexample, and together those masks must cover every agent.
3. [Thirteen chores](thirteen/output/pdf/efx-thirteen.pdf) uses a [held-item matching test](sevenplus/HOLD.md) and a [pairing argument](thirteen/PROOF.md).
4. [Fourteen chores](fourteen/output/pdf/efx-fourteen.pdf) handles two ways the matching can fail. One [finds a group with many internal chores](fourteen/upper/RESULT.md). The other [contracts groups with a single spare neighbor](fourteen/low/RESULT.md). The final step has hand proofs and separate computational checks. Earlier reductions use computer assistance. See the [review of the combined argument](fourteen/review/NOTE_REVIEW.md).

A surviving counterexample would need a ratio above two, at least fifteen remaining chores, five or six distinct rows, and between eight and sixteen distinct nonempty masks of size at most four. Every nonempty group would need more cheap neighbors than members. These are necessary conditions. **Unrestricted six-agent existence remains open here.**

## What scales with the population

- **Separation.** If each pair of agent rows differs in its low and high labels on at least $2n(n-1)$ chores, [one allocation works](six_agents/core/ORDER.md) for every choice of individual nonnegative costs respecting those labels.
- **Repeated chores.** [Ordered reserves](ordered_extension/output/pdf/efx-reserves.pdf) bound the second-largest multiplicity needed in a counterexample. The [finite test](frequent/output/pdf/efx-finite-test.pdf) also compresses the remaining multiplicity and ratio. If a counterexample exists at population $n$ for a common positive pair, one exists with at most $2^{O(n)}$ chores and a rational ratio of $O(n)$ bits. The bound still leaves a large search at six.
- **Unknown future chores.** The [fixed-allocation theorem](fourteen/reserve/RESULT.md) starts from an allocation that stays EFX over independent intervals of normalized low costs. Its [algorithm](fourteen/reserve/capacity.py) computes how many additional chores each agent can take without knowing the new masks. The resulting list of owners works after every prefix while the old assignments stay fixed.

### What happens at fifteen chores

In [two examples](fourteen/next15.log), every choice of three designated agents fails the matching test. Starting instead from twelve chores, the fixed-allocation algorithm accommodates three future chores on one base and seven on the other. Both cases therefore admit EFX. This [experiment](fourteen/next15.py) is outside the reviewed fourteen-chore archive. It leaves open whether every remaining fifteen-chore instance admits such a base or another construction.

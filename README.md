# EFX for chores

[Maxwell Flanagan](https://orcid.org/0009-0004-0602-1440) · [Research map](research/README.md) · [Reproduction guide](REPRODUCING.md) · [Verification archives](https://github.com/mfflanag1/efx-for-chores/releases/tag/research-2026-12-12)

How far can we divide indivisible chores fairly when each person sees just two levels of cost? An allocation is **envy-free up to any chore (EFX)** if, after removing any one chore from their own bundle, each person assigns the remaining work a cost no greater than the cost they assign to anyone else's bundle. All comparisons use the evaluating person's additive costs.

**Five agents** sharing a positive cost pair admit a complete EFX allocation for any finite number of chores. The proof is computer-assisted and includes a [constructor](research/five_paper/supplement/five_unrestricted/README.md). For **six agents**, the guarantee covers up to fourteen chores after setting aside those cheap for at least five agents. The unrestricted six-agent case remains open in this work.

## Papers and results

| Setting | Result | Paper and evidence |
|---|---|---|
| Two agent types, any population | Polynomial-time EFX with separate positive pairs. With a common pair, EFX and fractional Pareto optimality are compatible through ratio three, or at every ratio with a singleton type. | [Paper](manuscript.pdf) · [Proofs and checks](TWO_TYPES.md) |
| Four agents | Each agent may have their own pair of nonnegative costs, including zero. A linear-time construction gives EFX. | [Paper](https://github.com/mfflanag1/four-agent-efx/blob/main/four-agent-efx.pdf) · [Companion repository](https://github.com/mfflanag1/four-agent-efx) |
| Five agents | All five rows may differ. No bound on the number of chores or the common positive ratio. | [Paper](research/five_paper/output/pdf/efx-five-agents.pdf) · [Supplement](research/five_paper/) |
| Six agents | Sufficient conditions from matching, multiplicities and the size of the remaining inventory. | [Fourteen-chore paper](research/fourteen/output/pdf/efx-fourteen.pdf) · [Proof sequence](research/README.md#six-agents) |
| Any population | A counterexample with common positive costs, if one exists at a given population, has a bounded witness at that population. | [Ordered reserves](research/ordered_extension/output/pdf/efx-reserves.pdf) · [Finite test](research/frequent/output/pdf/efx-finite-test.pdf) |

The [research map](research/README.md) also covers three types, zero costs, proposed efficiency classifications and a way to handle future chores without knowing who will find them cheap. The papers are research manuscripts. The included computational and AI-assisted reviews describe their own scope.

## Try a check

From the repository root with Python 3.10 or later, run

~~~sh
python3 -B research/fourteen/reserve/test.py
~~~

This compares a formula for assigning unknown future chores against direct enumeration. The [proof](research/fourteen/reserve/RESULT.md) explains why it works for any number of agents.

The original two-type [LaTeX source](manuscript.tex), [exact checks](checks/README.md) and [Lean file](lean/G3MixedCover.lean) remain at their original paths. The [reproduction guide](REPRODUCING.md) covers the separate archives, PDF builds and checksums. Code and supplementary verification materials are available under the [MIT License](LICENSE).

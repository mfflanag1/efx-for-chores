# EFX for chores

[Maxwell Flanagan](https://orcid.org/0009-0004-0602-1440) · [Research map](research/README.md) · [Reproduction guide](REPRODUCING.md) · [Latest release (`research-2026-12-13-r2`)](https://github.com/mfflanag1/efx-for-chores/releases/tag/research-2026-12-13-r2) · [Earlier releases](https://github.com/mfflanag1/efx-for-chores/releases)

How far can we divide indivisible chores fairly when each person sees just two levels of cost? An allocation is **envy-free up to any chore (EFX)** if, after removing any one chore from their own bundle, each person assigns the remaining work a cost no greater than the cost they assign to anyone else's bundle. All comparisons use the evaluating person's additive costs.

This repository anchors the bi-valued chore EFX research program and cross-links the four standalone preprints. **Five agents** sharing a common positive cost pair admit complete EFX for any finite number of chores ([`mfflanag1/five-agent-efx`](https://github.com/mfflanag1/five-agent-efx)). For **every population $n \ge 4$**, complete EFX holds through **$m \le 2n + 4$ chores** under a common positive pair without structural restrictions ([`mfflanag1/efx-four-extra-chores`](https://github.com/mfflanag1/efx-four-extra-chores)), and by a **pure hand proof** for every $m = 2n + s$ ($5 \le s \le n$) whenever every nonempty group has cheap-neighborhood surplus $\lambda \ge s - 1$ ([`mfflanag1/efx-parity-surplus`](https://github.com/mfflanag1/efx-parity-surplus)). **Unrestricted six-agent existence and unrestricted arbitrary-population common-pair EFX remain open in this work.**

## Standalone preprints and main results

| Setting | Result | Paper and repository |
|---|---|---|
| Two agent types, any population | Polynomial-time EFX with separate positive pairs. With a common pair, EFX and fractional Pareto optimality are compatible through ratio three, or at every ratio with a singleton type. | [Paper](manuscript.pdf) · [Proofs and checks](TWO_TYPES.md) |
| Four agents (personalized pairs) | Each agent may have their own pair of nonnegative costs, including zero. Linear-time EFX construction and exact classification of price-oblivious allocations on reduced instances. | [Preprint 1 (`v1.0`)](https://github.com/mfflanag1/four-agent-efx/releases/tag/v1.0) · [`four-agent-efx`](https://github.com/mfflanag1/four-agent-efx) |
| Five agents (common positive pair) | Complete EFX for arbitrary chore counts, arbitrary common positive ratio, and all five cost rows potentially distinct ($O(m+1)$ with fixed certificates); separated rows admit a core of at most $16$ chores with subcollection-stable batches. | [Preprint 1 (`v1.0`)](https://github.com/mfflanag1/five-agent-efx/releases/tag/v1.0) · [`five-agent-efx`](https://github.com/mfflanag1/five-agent-efx) |
| Arbitrary population $n \ge 4$, $m \le 2n + 4$ (common positive pair) | Complete EFX without restrictions on distinct rows, mask frequencies, or neighborhood expansion (Theorem P, polynomial time, self-contained small-complement certificate); plus variable-excess Proposition Q and deferral extension (superseding six agents through 16 remaining chores). | [Preprint 1 (`v1.0`)](https://github.com/mfflanag1/efx-four-extra-chores/releases/tag/v1.0) · [`efx-four-extra-chores`](https://github.com/mfflanag1/efx-four-extra-chores) |
| Arbitrary population, surplus $\lambda \ge s - 1$ (pure hand proof) | Complete EFX for $m = 2n + s$ ($5 \le s \le n$) across **every** feasible visible count $L$ whenever $\lambda \ge s - 1$, in polynomial time via Tutte–Berge parity matching (Theorem AH, bundling pure hand proofs AC and repaired AG). | [Preprint 1 (`v1.0`)](https://github.com/mfflanag1/efx-parity-surplus/releases/tag/v1.0) · [`efx-parity-surplus`](https://github.com/mfflanag1/efx-parity-surplus) |
| Lower-surplus & six-agent frontier ($\lambda \ge s - 2, s - 3$) | Independently audited and repaired chain (`lines` AC, `canopy` AG, `parity` AH, `orbit` AI, `arc` AJ/AK, `hinge` AL/AM/AN, `bend` AO/AP, `reach` AQ): covers six agents through 16 remaining chores unconditionally, all visible counts at $(17, \lambda \ge 3)$ and $(18, \lambda \ge 4)$, and low visible counts at $(17, L \le 13, \lambda \ge 2)$ and $(18, L \le 14, \lambda \ge 3)$. | [Research map](research/README.md#six-agents) · [`research-2026-12-13-r2`](https://github.com/mfflanag1/efx-for-chores/releases/tag/research-2026-12-13-r2) |

The [research map](research/README.md) documents exact theorem quantifiers, proof dependencies, and all independent AI-assisted audit findings and repairs. Common-pair and personalized results are kept distinct, and ordinary EFX existence does not imply Pareto optimality. These manuscripts are AI-assisted research preprints and notes; no human specialist refereeing or formal proof-assistant certification is claimed beyond the explicit Lean file for the two-type paper.

## Try a check

From the repository root with Python 3.10 or later (standard library only):

~~~sh
python3 -B research/fourteen/reserve/test.py
python3 -B research/reach/boundary.py
~~~

The first compares a formula for assigning unknown future chores against direct enumeration ([proof](research/fourteen/reserve/RESULT.md)). The second verifies the outside-incidence transfer classification across all six overload rows of Theorem AQ ([proof](research/reach/TRANSFER.md)).

## Authorship, AI use, and license

All manuscripts and code are by Maxwell Flanagan (Independent researcher, Brooklyn, NY, USA; [ORCID](https://orcid.org/0009-0004-0602-1440)). OpenAI Codex was used to develop proofs, algorithms, certificate generators, verifiers, and text; separate read-only Codex sessions performed multiple rounds of independent computational and adversarial mathematical audits. Google Gemini (Antigravity) implemented the verified repairs, consolidated the preprints and releases, and checked reproducibility. The author takes full responsibility for the content.

The original two-type [LaTeX source](manuscript.tex), [exact checks](checks/README.md), and [Lean file](lean/G3MixedCover.lean) remain at their original paths. The [reproduction guide](REPRODUCING.md) covers all standalone preprints, release archives, PDF builds, and checksums. Code and supplementary verification materials are released under the [MIT License](LICENSE).

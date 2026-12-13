# EFX for chores

[Maxwell Flanagan](https://orcid.org/0009-0004-0602-1440) · [Research map](research/README.md) · [Reproduction guide](REPRODUCING.md) · [Latest release (`research-2026-12-13`)](https://github.com/mfflanag1/efx-for-chores/releases/tag/research-2026-12-13) · [Earlier release (`research-2026-12-12`)](https://github.com/mfflanag1/efx-for-chores/releases/tag/research-2026-12-12)

How far can we divide indivisible chores fairly when each person sees just two levels of cost? An allocation is **envy-free up to any chore (EFX)** if, after removing any one chore from their own bundle, each person assigns the remaining work a cost no greater than the cost they assign to anyone else's bundle. All comparisons use the evaluating person's additive costs.

This repository anchors the broader bi-valued chore EFX research program and cross-links the standalone preprints. **Five agents** sharing a common positive cost pair admit a complete EFX allocation for any finite number of chores ([`mfflanag1/five-agent-efx`](https://github.com/mfflanag1/five-agent-efx)). For **every population $n \ge 4$**, complete EFX holds through **$m \le 2n + 4$ chores** under a common positive pair without structural restrictions ([`mfflanag1/efx-four-extra-chores`](https://github.com/mfflanag1/efx-four-extra-chores)), which via deferral also covers six agents through sixteen remaining chores. **Unrestricted six-agent existence and unrestricted arbitrary-population common-pair EFX remain open in this work.**

## Standalone preprints and main results

| Setting | Result | Paper and repository |
|---|---|---|
| Two agent types, any population | Polynomial-time EFX with separate positive pairs. With a common pair, EFX and fractional Pareto optimality are compatible through ratio three, or at every ratio with a singleton type. | [Paper](manuscript.pdf) · [Proofs and checks](TWO_TYPES.md) |
| Four agents (personalized pairs) | Each agent may have their own pair of nonnegative costs, including zero. Linear-time EFX construction and exact classification of price-oblivious allocations on reduced instances. | [Preprint 1 (`v1.0`)](https://github.com/mfflanag1/four-agent-efx/releases/tag/v1.0) · [`four-agent-efx`](https://github.com/mfflanag1/four-agent-efx) |
| Five agents (common positive pair) | Complete EFX for arbitrary chore counts, arbitrary common positive ratio, and all five cost rows potentially distinct ($O(m+1)$ with fixed certificates); separated rows admit a core of at most $16$ chores with subcollection-stable batches. | [Preprint 1 (`v1.0`)](https://github.com/mfflanag1/five-agent-efx/releases/tag/v1.0) · [`five-agent-efx`](https://github.com/mfflanag1/five-agent-efx) |
| Arbitrary population $n \ge 4$, $m \le 2n + 4$ (common positive pair) | Complete EFX without restrictions on distinct rows, mask frequencies, or neighborhood expansion (Theorem P, polynomial time, self-contained small-complement certificate); plus variable-excess Proposition Q and deferral extension (superseding six agents through 16 remaining chores). | [Preprint 1 (`v1.0`)](https://github.com/mfflanag1/efx-four-extra-chores/releases/tag/v1.0) · [`efx-four-extra-chores`](https://github.com/mfflanag1/efx-four-extra-chores) |
| Arbitrary population, surplus & projection theorems (pure hand proofs) | Complete EFX for $m = 2n + s$ ($1 \le s \le n$) at minimum surplus $\lambda \ge s$ across all visible counts ([Theorem AC](research/lines/output/pdf/efx-lines.pdf)); and at $\lambda \ge s - 3$ for low visible counts $j \le 2$ with scalable overload projection ([Theorem AQ & AP](research/reach/output/pdf/efx-reach.pdf)). | [Research map](research/README.md#general-surplus-and-structural-results) · [`research-2026-12-13`](https://github.com/mfflanag1/efx-for-chores/releases/tag/research-2026-12-13) |
| Six agents & historical bounds | Sixteen-chore six-agent theorem ([Theorem K](research/degree2/output/pdf/efx-sixteen.pdf)) and earlier fourteen-chore sequence ([`research-2026-12-12`](https://github.com/mfflanag1/efx-for-chores/releases/tag/research-2026-12-12)), plus finite-witness bounds ([`ordered_extension`](research/ordered_extension/output/pdf/efx-reserves.pdf), [`frequent`](research/frequent/output/pdf/efx-finite-test.pdf)). | [Research map](research/README.md#six-agents) |

The [research map](research/README.md) documents exact theorem quantifiers, proof dependencies, independent AI-assisted audit findings, and intermediate drafts deliberately held back pending repair. Common-pair and personalized results are kept distinct, and ordinary EFX existence does not imply Pareto optimality. These manuscripts are AI-assisted research preprints and notes; no human specialist refereeing or formal proof-assistant certification is claimed beyond the explicit Lean file for the two-type paper.

## Try a check

From the repository root with Python 3.10 or later (standard library only):

~~~sh
python3 -B research/fourteen/reserve/test.py
python3 -B research/reach/boundary.py
~~~

The first compares a formula for assigning unknown future chores against direct enumeration ([proof](research/fourteen/reserve/RESULT.md)). The second verifies the outside-incidence transfer classification across all six overload rows of Theorem AQ ([proof](research/reach/TRANSFER.md)).

## Authorship, AI use, and license

All manuscripts and code are by Maxwell Flanagan (Independent researcher, Brooklyn, NY, USA; [ORCID](https://orcid.org/0009-0004-0602-1440)). OpenAI Codex was used to develop proofs, algorithms, certificate generators, verifiers, and text; separate Codex sessions performed independent computational and adversarial mathematical audits. Google Gemini (Antigravity) assisted with the 13 December 2026 publication consolidation, literature positioning, and reproducibility verification. The author takes full responsibility for the content.

The original two-type [LaTeX source](manuscript.tex), [exact checks](checks/README.md), and [Lean file](lean/G3MixedCover.lean) remain at their original paths. The [reproduction guide](REPRODUCING.md) covers all standalone preprints, release archives, PDF builds, and checksums. Code and supplementary verification materials are released under the [MIT License](LICENSE).

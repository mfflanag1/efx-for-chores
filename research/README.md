# Research map

[Main page](../README.md) · [Reproduction guide](../REPRODUCING.md) · Updated 13 December 2026 (`research-2026-12-13-r2`)

A **row** records one agent's costs. A **mask** lists the agents who pay their lower cost for a particular chore; its multiplicity counts distinct labelled chores sharing that mask. A **common positive cost pair** scales to $\{1, r\}$ with $r \ge 1$; **personalized costs** allow each agent an independent pair. Write $m = 2n + s$, $N(A)$ for the union of cheap chores seen by group $A$, $f(A) = |N(A)| - |A|$, $\lambda = \min_{A \ne \varnothing} f(A)$, $L = |N(V)| = n + s + j$ for the count of visible chores, and $M(Z)$ for the count of visible chores whose observers all lie in $Z$.

## Standalone preprints

| Preprint | Setting & main theorem | Status & audit scope |
|---|---|---|
| [Four-agent personalized EFX (`v1.0`)](https://github.com/mfflanag1/four-agent-efx/releases/tag/v1.0) | Four agents with unrelated nonnegative pairs (including zero costs). Complete EFX in $O(m+1)$ arithmetic operations; exact classification of price-oblivious allocations on reduced instances (sole parity-family exception needing one comparison); $O(\log(m+1))$ query bound for general instances. | Computer-assisted (198,297 witnesses, dual exact checkers). Independently replayed. Human refereeing pending. |
| [Five-agent common-pair EFX (`v1.0`)](https://github.com/mfflanag1/five-agent-efx/releases/tag/v1.0) | Five agents with a common positive pair, arbitrary chore count, arbitrary ratio $r \ge 1$, all five rows potentially distinct ($O(m+1)$ with fixed certificates). Separated residual rows decompose into a core of $\le 16$ chores and subcollection-stable batches valid over $[0,1/2]^5$. | Computer-assisted (58,168,050 separated positions; $5^{12}2^{11}$ repeated-row classes). Historical 8-page draft audited in `supplement/`; 12-page Preprint 1 independently audited by Codex (minor fixes applied). Human refereeing pending. |
| [Arbitrary population, $m \le 2n + 4$ (`v1.0`)](https://github.com/mfflanag1/efx-four-extra-chores/releases/tag/v1.0) | **Theorem P:** Every population $n \ge 4$ and $m \le 2n + 4$ under a common positive pair admits complete EFX in polynomial time, with no restriction on distinct rows, mask frequencies, or neighborhood expansion. Self-contained small-complement certificate (341,975 projection witnesses, 15,920 lifted profiles); no 5- or 6-agent census needed. Plus variable-excess **Proposition Q** and deferral/round extension (implying six agents through 16 remaining chores). | Computer-assisted (dual exact checkers + C++17 regeneration). Independently audited by Codex with third certificate reconstruction; minor fixes in §9, §15 and iterative-stack `construct.py` applied. Human refereeing pending. |
| [Parity matching & surplus $\lambda \ge s - 1$ (`v1.0`)](https://github.com/mfflanag1/efx-parity-surplus/releases/tag/v1.0) | **Theorem AH:** Pure hand proof (no finite enumeration) establishing complete EFX for arbitrary $n$, $m = 2n + s$ ($5 \le s \le n$), and $\lambda \ge s - 1$ across **every** feasible visible count $L$, computable in polynomial time. Bundles pure hand proofs AC and repaired AG. | Pure hand proof; two rounds of independent Codex adversarial audits repaired AG §15 (verified over all 229,814 eligible 3- and 4-agent multisets / 3,071,576 calls) and AH §11 fixed-triple visibility. Human refereeing pending. |

## Two types, three types, and free chores

| Question | What the results cover |
|---|---|
| Two types | The [main paper](../manuscript.pdf) gives polynomial-time EFX for arbitrary positive pairs. Its common-pair results include a sharp uniform guarantee for EFX with fractional Pareto optimality (fPO) and a family where compatibility disappears and returns as the ratio grows. |
| Two types with fPO | Notes in [`research_2026-12-12/`](research_2026-12-12/) propose [unequal-ratio criteria](research_2026-12-12/CLASSIFICATION.md) and [common-ratio windows](research_2026-12-12/push222/diagonal/DIAGONAL.md) for fixed group sizes. The [classification code](research_2026-12-12/push222/compatibility.py) tests universal compatibility; [decide.py](research_2026-12-12/decide.py) tests one inventory. Separate from the main paper. |
| Free chores | The [strong EFX argument](research_2026-12-12/zero/README.md) allows any population and costs $\{0, \alpha_i, \beta_i\}$ with $0 < \alpha_i \le \beta_i \le 2\alpha_i$. A [two-type extension](research_2026-12-12/push222/zeros/RESULT.md) covers specified inventories at larger ratios. |
| Three types | The [computer-assisted result](research_2026-12-12/push222/THREE_TYPES.md) covers five through eight agents sharing a positive pair, plus nine and ten with a singleton group. Use `efx-extensions.zip` in [`research-2026-12-12`](https://github.com/mfflanag1/efx-for-chores/releases/tag/research-2026-12-12) for the constructor's input tables. |

## General surplus and structural results

All packages below passed independent read-only Codex adversarial audits (and re-audits after repair where defects were found; human specialist refereeing remains pending):

- **Surplus $\lambda \ge s$ ([Theorem AC](lines/output/pdf/efx-lines.pdf), [`lines/`](lines/)):** Pure hand proof for $m = 2n + s$ ($1 \le s \le n$), all visible counts $L$, polynomial time. Audited **SOUND** (`efx-lines.zip` in `research-2026-12-13`).
- **Surplus $\lambda \ge s - 1$, lower visible counts ([Theorem AG](canopy/output/pdf/efx-canopy.pdf), [`canopy/`](canopy/)):** Pure hand proof for $5 \le s \le n$, $0 \le j \le s - 2$, $\lambda \ge s - 1$. Repaired §15 three-case $j = 1, \lambda \ge s$ construction and full-block search in `one()`; re-audited over all 229,814 eligible 3- and 4-agent multisets (`efx-canopy.zip` in `research-2026-12-13-r2`).
- **Surplus $\lambda \ge s - 1$, all visible counts ([Theorem AH](parity/output/pdf/efx-parity.pdf), [`parity/`](parity/)):** Pure hand proof removing the visible-count cap via Tutte–Berge parity matching; also published as standalone preprint [`mfflanag1/efx-parity-surplus`](https://github.com/mfflanag1/efx-parity-surplus) (`efx-parity.zip` in `research-2026-12-13-r2`).
- **Surplus $\lambda \ge s - 2$, high and intermediate visible counts:**
  - **Theorem AI ([`orbit/`](orbit/output/pdf/efx-orbit.pdf)):** $5 \le s \le j \le n$, $\lambda \ge s - 2$ under concentration caps, or unconditionally at $n=6, m=17$ (using five-agent return in one branch) and $n=6, m=18$ with $\le 3$ private items per agent. Local-index bug in `two()` fixed; re-audited **SOUND** (`efx-orbit.zip`).
  - **Theorems AJ & AK ([`arc/`](arc/output/pdf/efx-arc.pdf)):** AJ (hand proof, $j = s - 1, \lambda \ge s - 2, M(Z) \le 3|Z|$) and AK (finite 5-agent 16-item return deletion bound); six-agent corollary for $(17, L \ge 15, \lambda \ge 3)$ and $(18, L \ge 17, \lambda \ge 4)$. Re-audited **SOUND** (`efx-arc.zip`).
  - **Theorems AL, AM, & AN ([`hinge/`](hinge/output/pdf/efx-hinge.pdf)):** Pure hand proofs for $j = s - 2, \lambda \ge s - 2$ (unrestricted concentration for $s \in \{5, 6\}$ or $n \le 7$ or $r \le 3$), conditional template extension AM (with explicit validated `template=` support in `wide.py`), and $n = 6, m = 19, L = 14, \lambda \ge 5$ (AN). Re-audited **SOUND** for AL/AN and repaired AM interface (`efx-hinge.zip`).
  - **Theorems AO & AP ([`bend/`](bend/output/pdf/efx-bend.pdf)):** AO covers six agents at **all** visible counts for $(17, \lambda \ge 3)$ and $(18, \lambda \ge 4)$ (plus specified seven-agent cases; finite classification at $(n=6, m=18, L=15)$ independently reproduced). AP (pure hand proof) lowers surplus to $\lambda \ge 2, 3$ at $(17, 13)$ and $(18, 14)$ under $M(Z) \le 2|Z|$. Repaired `TWO.md:13`, `SECOND.md:10`, and inherited `ai.py`/`ag.py`/`ah.py`; re-audited **SOUND** (`efx-bend.zip`).
- **Surplus $\lambda \ge s - 3$ at low visible counts and scalable overload projection ([Theorem AQ](reach/output/pdf/efx-reach.pdf), [`reach/`](reach/)):** Pure hand proof (depending only on AP) removing AP's proper-group cap at six agents for $(17, 13)$ and $(18, 14)$ and proving arbitrary-population projection through $j \le 2$. Audited **SOUND** (`efx-reach.zip` in `research-2026-12-13`).
- **Separation, finite witness bounds, and unknown future chores (preserved from `research-2026-12-12`):** [Separation](six_agents/core/ORDER.md), [Ordered reserves](ordered_extension/output/pdf/efx-reserves.pdf), [Finite test](frequent/output/pdf/efx-finite-test.pdf), and [Fixed-allocation theorem](fourteen/reserve/RESULT.md).

## Six agents

Set aside each chore cheap for at least five agents. **Unrestricted six-agent existence remains open in this work.**

- **Through sixteen remaining chores:** Independently established by **Theorem P** in [`mfflanag1/efx-four-extra-chores`](https://github.com/mfflanag1/efx-four-extra-chores) (via deferral, no six-agent census needed), and historically via **Theorem K** ([`degree2/`](degree2/output/pdf/efx-sixteen.pdf), `efx-sixteen.zip`) building on [`repair/`](repair/output/pdf/efx-six-matching.pdf), [`sevenplus/`](sevenplus/output/pdf/efx-six-residues.pdf), [`thirteen/`](thirteen/output/pdf/efx-thirteen.pdf), and [`fourteen/`](fourteen/output/pdf/efx-fourteen.pdf).
- **Necessary conditions for a reduced surviving failure at 17 or 18 remaining chores (combining Theorem P, AO, AP, AQ, and AN):**

| Remaining chores | Visible count $L$ | Necessary minimum surplus $\lambda$ |
|---|---|---|
| 17 | 12 or 13 | 1 |
| 17 | 14 through 17 | 1 or 2 |
| 18 | At most 14 | 1 or 2 |
| 18 | 15 through 18 | 1 through 3 |

At $m = 17$, $L \ge 12$ is still required (since $L \le 11$ has six empty chores allowing an empty round). At $m = 19, L = 14$, AN excludes $\lambda \ge 5$. No counterexample is inferred from these surviving cases.

## Scientific limits

- Unrestricted five-agent common-pair existence (`mfflanag1/five-agent-efx`) and arbitrary-population $m \le 2n + 4$ existence (`mfflanag1/efx-four-extra-chores`) are computer-assisted proof proposals; `mfflanag1/efx-parity-surplus` (Theorem AH) is a pure hand proof proposal; AO uses a finite classification at $(n=6, m=18, L=15)$ plus earlier five-agent and AK dependencies.
- Unrestricted six-agent existence and unrestricted arbitrary-population common-pair EFX remain open here.
- Common-pair and personalized bi-valued settings are distinct and not conflated.
- Ordinary EFX existence does not imply EFX + Pareto optimality.
- Independent AI-assisted reviews and computational verifiers are distinct from human peer review and formal proof-assistant verification.

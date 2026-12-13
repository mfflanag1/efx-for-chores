# Research map

[Main page](../README.md) · [Reproduction guide](../REPRODUCING.md) · Updated 13 December 2026

A **row** records one agent's costs. A **mask** lists the agents who pay their lower cost for a particular chore; its multiplicity counts distinct labelled chores sharing that mask. A **common positive cost pair** scales to $\{1, r\}$ with $r \ge 1$; **personalized costs** allow each agent an independent pair. Write $m = 2n + s$, $N(A)$ for the union of cheap chores seen by group $A$, $f(A) = |N(A)| - |A|$, $\lambda = \min_{A \ne \varnothing} f(A)$, $L = |N(V)| = n + s + j$ for the count of visible chores, and $M(Z)$ for the count of visible chores whose observers all lie in $Z$.

## Standalone preprints

| Preprint | Setting & main theorem | Status & audit scope |
|---|---|---|
| [Four-agent personalized EFX (`v1.0`)](https://github.com/mfflanag1/four-agent-efx/releases/tag/v1.0) | Four agents with unrelated nonnegative pairs (including zero costs). Complete EFX in $O(m+1)$ arithmetic operations; exact classification of price-oblivious allocations on reduced instances (sole parity-family exception needing one comparison); $O(\log(m+1))$ query bound for general instances. | Computer-assisted (198,297 witnesses, dual exact checkers). Independently replayed. Human refereeing pending. |
| [Five-agent common-pair EFX (`v1.0`)](https://github.com/mfflanag1/five-agent-efx/releases/tag/v1.0) | Five agents with a common positive pair, arbitrary chore count, arbitrary ratio $r \ge 1$, all five rows potentially distinct ($O(m+1)$ with fixed certificates). Separated residual rows decompose into a core of $\le 16$ chores and subcollection-stable batches valid over $[0,1/2]^5$. | Computer-assisted (58,168,050 separated positions; $5^{12}2^{11}$ repeated-row classes). Historical 8-page draft audited in `supplement/`; 12-page Preprint 1 independently audited by Codex (minor prose/wording fixes applied). Historical Dec 12 copy retained in [`five_paper/`](five_paper/). Human refereeing pending. |
| [Arbitrary population, $m \le 2n + 4$ (`v1.0`)](https://github.com/mfflanag1/efx-four-extra-chores/releases/tag/v1.0) | **Theorem P:** Every population $n \ge 4$ and $m \le 2n + 4$ under a common positive pair admits complete EFX in polynomial time, with no restriction on distinct rows, mask frequencies, or neighborhood expansion. Self-contained small-complement certificate (341,975 projection witnesses, 15,920 lifted profiles); no 5- or 6-agent census needed. Plus variable-excess **Proposition Q** and deferral/round extension (implying six agents through 16 remaining chores). | Computer-assisted (dual exact checkers + C++17 regeneration). Independently audited by Codex with third certificate reconstruction; minor fixes in §9, §15 and iterative-stack `construct.py` applied. Human refereeing pending. |

## Two types, three types, and free chores

| Question | What the results cover |
|---|---|
| Two types | The [main paper](../manuscript.pdf) gives polynomial-time EFX for arbitrary positive pairs. Its common-pair results include a sharp uniform guarantee for EFX with fractional Pareto optimality (fPO) and a family where compatibility disappears and returns as the ratio grows. |
| Two types with fPO | Notes in [`research_2026-12-12/`](research_2026-12-12/) propose [unequal-ratio criteria](research_2026-12-12/CLASSIFICATION.md) and [common-ratio windows](research_2026-12-12/push222/diagonal/DIAGONAL.md) for fixed group sizes. The [classification code](research_2026-12-12/push222/compatibility.py) tests universal compatibility; [decide.py](research_2026-12-12/decide.py) tests one inventory. Separate from the main paper. |
| Free chores | The [strong EFX argument](research_2026-12-12/zero/README.md) allows any population and costs $\{0, \alpha_i, \beta_i\}$ with $0 < \alpha_i \le \beta_i \le 2\alpha_i$. A [two-type extension](research_2026-12-12/push222/zeros/RESULT.md) covers specified inventories at larger ratios. |
| Three types | The [computer-assisted result](research_2026-12-12/push222/THREE_TYPES.md) covers five through eight agents sharing a positive pair, plus nine and ten with a singleton group. Use `efx-extensions.zip` in [`research-2026-12-12`](https://github.com/mfflanag1/efx-for-chores/releases/tag/research-2026-12-12) for the constructor's input tables. |

## General surplus and structural results

The following arbitrary-population results are **pure hand proofs** (no finite census) that passed independent adversarial Codex audits on 13 December 2026 (human refereeing remains pending):

- **Surplus $\lambda \ge s$ across all visible counts ([Theorem AC](lines/output/pdf/efx-lines.pdf), [`lines/`](lines/)):** For $m = 2n + s$ with $1 \le s \le n$ and a common positive pair, $\lambda \ge s$ implies complete EFX across all visible counts $L$, computable in polynomial time. Independently audited **SOUND** (76,566 additional core calls verified). Complete replay archive `efx-lines.zip` in [`research-2026-12-13`](https://github.com/mfflanag1/efx-for-chores/releases/tag/research-2026-12-13).
- **Surplus $\lambda \ge s - 3$ at low visible counts and scalable overload projection ([Theorem AQ](reach/output/pdf/efx-reach.pdf), [`reach/`](reach/)):** For $n \ge 6$, $5 \le s \le n$, and $\lambda \ge s - 3$, complete EFX with every own deletion costing at most $2r$ holds in polynomial time whenever: (i) $j \le 0$ (all $n, r$); (ii) $j = 1$ with $n \le 7$, or $j = 2$ with $n = 6$; (iii) $j \in \{1, 2\}$ and some proper group $Z$ satisfies $M(Z) > 2|Z|$; or (iv) $j \in \{1, 2\}$ and $r \le 2$ or $j\lceil r\rceil \le s + j - 4$. Removes the proper-group cap at six agents for $(m, L) = (17, 13)$ and $(18, 14)$. Independently audited **SOUND** together with its hand-proof dependency Theorem AP (Sections 14–16 of the reference note bundled in `efx-reach.zip`; Sections 1–13 of that note concern Theorem AO and are held back—see below).
- **Separation, repeated chores, and unknown future chores (preserved from `research-2026-12-12`):**
  - **Separation:** Pairwise row distance $\ge 2n(n-1)$ admits [one universal allocation](six_agents/core/ORDER.md) across independent nonnegative costs.
  - **Finite witness bounds:** [Ordered reserves](ordered_extension/output/pdf/efx-reserves.pdf) and [Finite test](frequent/output/pdf/efx-finite-test.pdf) show any common-pair counterexample at fixed $n$ has a witness with at most $2^{O(n)}$ chores and $O(n)$-bit rational ratio.
  - **Unknown future chores:** The [fixed-allocation theorem](fourteen/reserve/RESULT.md) computes exact future-chore capacities while holding prior assignments fixed.

## Six agents

Set aside each chore cheap for at least five agents. **Unrestricted six-agent existence remains open in this work.**

- **Through sixteen remaining chores:** Independently established by **Theorem P** in the standalone preprint [`mfflanag1/efx-four-extra-chores`](https://github.com/mfflanag1/efx-four-extra-chores) (via deferral of $\ge 5$-cheap chores, with no six-agent census required), and historically proved via the separate six-agent sequence culminating in **Theorem K** ([`degree2/`](degree2/output/pdf/efx-sixteen.pdf), 15,835,786 certified records in `efx-sixteen.zip`), building on [Matching and EFX](repair/output/pdf/efx-six-matching.pdf), [Residues](sevenplus/output/pdf/efx-six-residues.pdf), [Thirteen chores](thirteen/output/pdf/efx-thirteen.pdf), and [Fourteen chores](fourteen/output/pdf/efx-fourteen.pdf).
- **Seventeen and eighteen remaining chores (verified low-visible regime):** By [Theorem AQ](reach/output/pdf/efx-reach.pdf), six agents admit complete EFX at $m = 17, L \le 13, \lambda \ge 2$ and $m = 18, L \le 14, \lambda \ge 3$ (and at $L \le 11$ for $m = 17$ by an empty round to $m = 11 \le 12$).

## Results deliberately held back from this release

During independent adversarial Codex reviews on 13 December 2026, two concrete, repairable defects were identified in the intermediate $\lambda \ge s - 1$ and $\lambda \ge s - 2$ surplus-lowering chain. Those drafts are intentionally **excluded** from this public release until repaired and re-audited:

- **Lower surplus $\lambda \ge s - 1$ (`canopy/` Theorem AG and `parity/` Theorem AH):** Two independent adversarial audits found a false Hall matching claim in AG §15 ($j = 1, \lambda \ge s$ one-owner demand), producing explicit 5-agent and 6-agent counterexamples that raise `OutsideDomain` in both AG and AH constructors. A clean repair routing $l = 1, \lambda \ge b$ to Theorem AC (which passed all counterexamples) is documented for the next revision.
- **Lower surplus $\lambda \ge s - 2$ (`orbit/` Theorem AI, `arc/` Theorems AJ/AK, `hinge/` Theorems AL/AM/AN, `bend/` Theorem AO):** An adversarial audit found a reproducible local-index bug in the `ai.py` exchange routine (causing `ValueError` on valid six-agent seventeen-chore inputs at integer prices $r \ge 3$) and a repairable local incidence count slip in AO's seven-agent heavy-triple argument. Both are isolated pending repair and consolidation into a single clean manuscript.

## Scientific limits

- Unrestricted five-agent common-pair existence (`mfflanag1/five-agent-efx`) and arbitrary-population $m \le 2n + 4$ existence (`mfflanag1/efx-four-extra-chores`) are computer-assisted proof proposals.
- Unrestricted six-agent existence and unrestricted arbitrary-population common-pair EFX remain open here.
- Common-pair and personalized bi-valued settings are distinct and not conflated.
- Ordinary EFX existence does not imply EFX + Pareto optimality.
- Independent AI-assisted reviews and computational verifiers are distinct from human peer review and formal proof-assistant verification.

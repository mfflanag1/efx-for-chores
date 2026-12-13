# EFX Allocations of Chores for Two Agent Types with Bi-Valued Costs

**Author:** Maxwell Flanagan (Independent researcher, Brooklyn, NY, USA)

**ORCID:** [0009-0004-0602-1440](https://orcid.org/0009-0004-0602-1440)

**Manuscript:** [`manuscript.pdf`](manuscript.pdf) (20 pages) · [`manuscript.tex`](manuscript.tex)

## Overview

He and Tao (2026) showed that additive chore instances need not admit an envy-free up to any chore (EFX) allocation, even with only two agent types and three positive cost values. This paper settles the bi-valued boundary for two agent types and establishes sharp fairness-and-efficiency results:

1. **Unconditional EFX existence (Theorem 5, Corollaries 6–7):** Every additive chore instance with at most two agent types in which each type has arbitrary positive bi-valued costs $\{\alpha_t, \beta_t\}$ admits an EFX allocation, computable in polynomial time for any numbers of agents and chores. Combined with He and Tao (2026), three is the exact minimum number of distinct positive cost values permitting EFX to fail with two agent types.
2. **Exact structure of Pareto optimality (Lemma 13):** For two types sharing a common cost pair $\{1, r\}$ ($r > 1$), Pareto optimality (PO) and fractional Pareto optimality (fPO) coincide and are characterized by three explicit combinatorial forms.
3. **EFX + fPO compatibility (Theorems 14, 18, and 19):** For a common cost pair $\{1, r\}$, an EFX and fPO allocation exists and is computable in polynomial time whenever $r \le 3$ (for all group sizes) and for every $r \ge 1$ when one group has a single agent ($b = 1$). The constant $3$ is sharp.
4. **Sharp incompatibility and non-monotone failing windows (Propositions 15 and 16):**
   - For all $a \ge b \ge 2$, the family $(a+b-1, a+1, b+1, 0)$ admits an EFX and PO allocation if and only if $r \le a + 1$.
   - For all $b \ge 2$ and $a \ge b + 2$, the family $(a+b-2, 2a+1, b+1, 0)$ fails EFX and PO **precisely on the bounded open interval $r \in (a, a+1)$**, with compatibility returning for all $r \ge a + 1$.

## Files in the repository root

- `manuscript.pdf` — Compiled 20-page paper.
- `manuscript.tex`, `references.bib`, `manuscript.bbl` — Complete LaTeX source (builds cleanly with `latexmk -pdf manuscript.tex`).
- `lean/G3MixedCover.lean` — Lean 4 verification of the integer capacity lemma (`Lemma 12`) and mixed-bundle table inequalities.
- `checks/` — Exact-arithmetic Python 3 (standard library only) implementations, exhaustive deciders, stress tests, and recorded JSON logs (see [`checks/README.md`](checks/README.md)).
- `checks/independent/` — Standalone independent exact-arithmetic verifiers with zero imports from `checks/`.
- `SHA256SUMS` — SHA-256 checksums for the tracked files other than the manifest itself.
- `LICENSE` — MIT License.

## Reproducing the Paper and Checks

### Build the PDF
```sh
latexmk -pdf -interaction=nonstopmode manuscript.tex
```

### Run exact-arithmetic verification checks (Python 3.10+, standard library only)
```sh
cd checks
python3 -B verify_probe.py
python3 -B verify_stress.py mixed 4
python3 -B verify_stress.py single 4
python3 -B verify_stress.py three 4
python3 -B stress_v2.py
python3 -B independent/windows.py
python3 -B independent/scan.py
python3 -B independent/boundaries.py
```

### Verify checksums
```sh
shasum -a 256 -c SHA256SUMS
```

## AI Disclosure

The author used OpenAI Codex, Google, and Anthropic AI models to review proofs and assist with drafting, and takes full responsibility for the content.

## License

Code and supplementary verification materials are released under the [MIT License](LICENSE).

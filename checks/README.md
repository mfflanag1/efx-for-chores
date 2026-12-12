# Exact-Arithmetic Verification Programs

All programs use Python 3.10+ with the standard library only (no third-party dependencies). Every cost calculation and EFX/PO check uses exact fractions (`fractions.Fraction`) or scaled integers. The proofs in `../manuscript.tex` do not depend on these computations; the scripts corroborate every construction and negative example.

## Quick Run

Run from this directory (`checks/`):

```sh
python3 -B verify_probe.py
for a in 4 5 6 7; do python3 -B verify_probe.py "$a"; done
python3 -B verify_stress.py mixed 4
python3 -B verify_stress.py single 4
python3 -B verify_stress.py three 4
python3 -B stress_v2.py
python3 -B independent/windows.py
python3 -B independent/scan.py
python3 -B independent/boundaries.py
```

The trailing integer on `verify_stress.py` sets the worker count (seed `20261212`).

## Programs

| Program | Description | Recorded Log |
|---|---|---|
| `allocator_v3.py` | Complete Theorem 5 allocator for arbitrary positive bi-valued pairs $(r_A, r_B)$ | `logs/mixed_sweep.json` |
| `split_allocator.py` | Split-scan allocator (`allocate(a, b, H, x, y, d, rA, rB)`) covering mixed ratios, $b=1$, and $r \le 3$ EFX+fPO | `logs/mixed_sweep.json`, `logs/singleton_sweep.json`, `logs/common_r3_sweep.json` |
| `efxpo_b1_allocator.py` | Theorem 18 interface for $b = 1$, every $y \ge 0$, and every $r \ge 1$ | `logs/singleton_sweep.json` |
| `allocator_v2.py`, `stress_v2.py` | Same-side-of-2 type-specific allocator and boundary/random sweeps (408,030 boundary + 20,000 random instances; 181,455 round-robin fPO checks) | `logs/stress_v2.json` |
| `verify_probe.py` | Targeted falsification probe ($n \in \{6,7,8\}$, $r \in \{5/2, 2999/1000, 3\}$) and Proposition 16 endpoint/midpoint decider checks | `logs/probe.json`, `logs/window_{4,5,6,7}.json` |
| `verify_stress.py` | Primary exact sweeps: `mixed` (508,524 tests), `single` (325,500 tests), `three` (371,153 tests) | `logs/mixed_sweep.json`, `logs/singleton_sweep.json`, `logs/common_r3_sweep.json` |
| `efx_decider.py`, `cross_validate.py`, `brute_general.py` | Independent rectangle-cover exact decider over $(r_A, r_B) \in [1, \infty)^2$, cross-validation against plain enumeration, and negative control reproducing He–Tao's $n=4$ three-cost non-existence instance | `logs/cross_validate.json` |
| `search_type_specific.py` | Exhaustive quadrant search over $(r_A, r_B) \in [1, \infty)^2$ for $n \le 6, m \le 14$ | `logs/type_specific_n{4,5,6}.json` |
| `search_efx_po.py`, `efx_po_fixed_r.py`, `search_efx_po_large.py` | Validation of Lemma 13 (`PO <=> fPO <=> 3 forms`) on 665,130 allocations and exhaustive EFX+PO searches | `logs/po_characterisation_validate.json`, `logs/efx_po_*.json` |
| `hetao_family_threshold.py`, `po_failure_sets.py`, `po_window_family.py`, `indep_po_decider.py` | Exact failing ratio intervals for Propositions 15 and 16 and independent brute-force cross-checks | `logs/hetao_family_threshold.json`, `logs/po_failure_sets.json`, `logs/po_window_family.json` |
| `search_zero_costs.py`, `search_zero_costs_n4.py` | Strong EFX ($\text{EFX}_0$) searches with zero-cost chores on $\{0, 1, r\}$ (including 485,628 four-agent instances) | `logs/zero_costs_n2_3.json`, `logs/zero_costs_n4.json` |
| `independent/windows.py`, `independent/scan.py`, `independent/boundaries.py` | Standalone independent exact verifiers with zero imports from `checks/` | `independent/{windows,scan,boundaries}.json` |

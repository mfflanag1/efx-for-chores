# Exchanging chores across groups

[Proof note](output/pdf/efx-orbit.pdf) · [Theorem AI](MAIN.md) · [Repair](REPAIR.md) · [Six agents](SIX.md) · [Evidence](CHECKS.md) · [Eighteen-item example](LIMIT.md) · [Initial plan](PLAN.md)

For additive common positive costs with $m=2n+s$ and $5\le s\le n$, suppose at least $n+2s$ chores are cheap to someone. Each nonempty group must see at least $s-2$ more cheap items than members. The group caps (C) in Theorem AI then suffice for complete EFX. Section 12 extends this to cases where removing internal pairs preserves the visible threshold. At six agents and seventeen items the two caps can be dropped. At six agents and eighteen items they can be replaced by a maximum of three items private to any one owner.

## Construct an allocation

Each entry is the bit mask of observers for a distinct labelled item. Bit i denotes cost one to owner i. All other entries cost the common ratio. Supply an integer, rational string or Fraction. Piles contain zero-based item indices. The code checks the partition, all own deletions and the bound $2r$.

~~~python
from allocate import allocate
events = []
x = [3]*5 + [60]*11 + [0]
print(allocate(6,x,'9/2',trace=events),events)
~~~

An OutsideDomain error does not mean EFX fails. The main graph construction is in `ah.py`, copied from the preceding note. The folder `prior` contains the earlier AC and AG code plus the AC, AG, AH and five-agent proofs. Only the five-agent step in Section 13 relies on a prior computer-assisted theorem. Here it uses direct exact search at the fixed size 5 by 15. The earlier five-agent table verification is separate. Its instructions are in the five-agent manuscript and the sibling folder `five_unrestricted` in the research workspace.

## Reproduce

From a writable extraction, enter `efx-orbit/orbit`. The default verifier uses the standard library only. Full replay also needs NetworkX, a C++17 compiler, Pandoc, pdfLaTeX and New TX. Reference versions are Python 3.13.5, NetworkX 3.7 and TeX Live 2026. Matching choices and PDF bytes may depend on versions.

~~~sh
python3 -B replay.py
python3 -B replay.py --all
python3 -B package.py
~~~

* `examples.jsonl` contains [family, n, masks, intervals]. Each interval contains [left, right, piles, events]. A zero right endpoint means infinity. `generate.py` builds these examples. `audit.py` verifies hypotheses, coverage, partitions and prices without importing solver code.
* `compare.py` checks decisions by direct Hall tests. `barriers.py` forces exceptional cases and tests the four-increment step. `four.cpp` separately enumerates every multiset for the two residual visible counts using direct pile tests.
* The deterministic archive contains this guide, proof, software, witnesses and logs. The local ledger, handoff receipt and extraction log stay outside it.

This is a proposed result. Independent mathematical review remains pending. The lower surplus threshold for arbitrary visible inventories, unrestricted six-agent existence and Pareto guarantees remain outside the claim.

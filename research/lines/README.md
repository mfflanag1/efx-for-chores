# Chore EFX at the surplus boundary

[Proof note](output/pdf/efx-lines.pdf) · [Theorem AC](MAIN.md) · [Exact checks](CHECKS.md)

For $n$ agents, $m=2n+s$ labelled chores and $1\le s\le n$, assume additive costs from the same positive pair normalized to $1,r$. Every nonempty agent group should see at least $s$ more cheap chores in union than its size. Theorem AC gives complete EFX for every price and every inventory count under this hypothesis.

## Guide

[Projection](PROJECT.md) leaves a smaller problem with internal upper bounds. The [basic price rules](PILES.md) and [rooted case](ROOT.md) use the preceding surplus construction. When no root exists the [incidence lemma](LINES.md) either forces [private chores](CROSS.md) or permits [directed cycles](CYCLES.md). An [odd last step](SIDES.md) needs separate demands. With [one extra nonempty chore](ONE.md), the incidence lemma applies after omitting one agent and [two restricted slots](GUARD.md) protect that agent.

## Use

The allocator uses zero-based labels. Bit $i$ of a mask means the corresponding item is cheap for agent $i$. Pass an integer, fraction or exact string as the high price. The result lists the labelled item indices for each owner. For example, the following six-agent instance has seventeen chores, surplus five and no root.

~~~python
from allocate import allocate
masks = [7,25,42,52]*3 + [0]*5
trace = []
piles = allocate(6,masks,'11/2',trace=trace)
print(piles,trace)
~~~

Each of the six agents sees six chores. The masks of any two nonempty chores intersect. The constructor gives one owner two empty chores and restricts one slot of each distinguished owner. The algorithm can also succeed beyond the sufficient hypotheses. A rejected input does not establish nonexistence. No Pareto property is imposed.

## Six-agent supplement

[Proposition AD](TWELVE.md) and its [covering argument](COVER.md) treat six agents with seventeen chores, exactly twelve nonempty masks of size at most four, and surplus at least four. Use `twelve.allocate12(masks,ratio)` at equality and the main constructor for surplus at least five. The [test](twelve_tests.py) checks 450 inputs over twelve intervals each.

## Reproduce

Use a writable extraction. From the directory containing this README run

~~~sh
python3 -B replay.py
python3 -B replay.py --all
~~~

The first command uses only the standard library. It checks the manifest, the input surpluses and every labelled allocation in `examples.jsonl` over its full price interval. Each row contains a family, agent count, masks and records of the form `[lo,hi,piles,trace]`. A zero upper endpoint denotes infinity. Trace labels are diagnostic. The verifier derives EFX directly from costs.

The full command regenerates the four-agent census, stress tests, saved intervals and PDF, and compares digests again. The recorded environment used Python 3.13.5 with NetworkX 3.7, Pandoc and TeX Live 2026 with pdfLaTeX. Different versions may give different tie choices or PDF bytes. The census substitutes brute-force subsets for cuts, keeping the assignment routines. All scripts and proofs were developed in the same session. Independent mathematical review is pending.

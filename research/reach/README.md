# Chore EFX with fewer visible items

[Theorem AQ](output/pdf/efx-reach.pdf) · [Statement](MAIN.md) · [Transfer lemma](TRANSFER.md) · [Verification](CHECKS.md) · [Replay archive with Theorem AP](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-13/efx-reach.zip)

Let $n\ge6$, $m=2n+s$ with $5\le s\le n$, and $L=n+s+j$ visible items. Costs are additive with a common pair $1,r$ for $r\ge1$. Every nonempty group must collectively see at least its size plus $s-3$ items. A group confines a visible item if all its observers belong to that group.

The proposed theorem guarantees complete EFX with every deletion leaving at most $2r$ in each of the following cases.

* $j\le0$ at all populations.
* $j=1$ at six or seven agents, or $j=2$ at six.
* At either positive index above and any population, some proper group confines more than twice its size.
* At either positive index above and any population, $r\le2$ or $j\lceil r\rceil\le s+j-4$.

The last price test translates to $r\le s-3$ at index one and $r\le\max(2,\lfloor(s-2)/2\rfloor)$ at index two. The proof is by hand, with a dependency on Sections 14 to 16 of the enclosed earlier note at six agents and index two. No earlier finite search is needed.

## Use

Run in `efx-reach/reach` inside the extracted archive. The constructor and verifier use the Python standard library. Each integer mask is one labelled chore. Bit $i$ marks cost one to owner $i$. Zero means high for everyone. Retain labels at a tie. Pass an integer, rational string or `Fraction`.

```python
from allocate import allocate

events = []
x = [15]*9 + [51]*5 + [0]*4
print(allocate(6, x, 10, trace=events))
print(events)
```

The piles contain zero-based original positions in owner order. Every returned partition is checked for EFX and the deletion ceiling. The constructor also tries sufficient matching tests on some profiles outside the theorem. An `OutsideDomain` exception leaves existence undecided.

## Replay

* `python3 -B replay.py` checks all file digests, the stored interval certificates and the [outside incidence calculation](boundary.py).
* `python3 -B replay.py --all` also regenerates the examples, tests the constructor on adversarial inputs and rebuilds the PDF. Use a writable extraction with Pandoc and pdfLaTeX including New TX. Reproduction used Python 3.13.5 and TeX Live 2026. Versions may affect output bytes.
* `python3 -B package.py` recreates the archive. The manifest paths are relative to `efx-reach`.

[The allocation verifier](audit.py) imports no constructor code. For each sampled profile it checks the surplus by testing unions of distinct cost rows, counted at their full multiplicities. For each assignment it checks the partition and affine inequalities over every interval, including the unbounded ray. The [additional tests](challenge.py) probe exact endpoints and concentrated internal stocks. The finite [transfer calculation](boundary.log) covers the incidences on the removed side by cases and item permutations, using Hall bounds on the other side. This counts possible outside patterns, including some incompatible with being a smallest overloaded group. It is separate from the sampled allocation checks.

Local proposal, with all software produced in one session. Independent mathematical review and novelty assessment are pending. Unrestricted six-agent existence is still open in this work.

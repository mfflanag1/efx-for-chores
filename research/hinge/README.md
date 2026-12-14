# Open chains for chore EFX

[19-page proof note](output/pdf/efx-hinge.pdf) · [AL](MAIN.md) · [Matching tests](GRAPH.md) · [Endpoint](END.md) · [Price bound](PRICE.md) · [AN](SIX.md) · [AM](WIDE.md) · [Checks](CHECKS.md) · [Initial plan](PLAN.md)

The statements below are proposed hand proofs for indivisible chores with additive costs in a common pair $1,r$, $r\ge1$. A visible chore costs one to at least one owner. Keep these labels at a tie. Surplus is the number of distinct chores cheap somewhere in a nonempty group minus its size. Write $\lambda$ for the minimum surplus. Let $m=2n+s$ and let $L=n+s+j$ be the number of visible items.

* **AL.** For $5\le s\le n$, $j=s-2$, $\lambda\ge s-2$ we obtain EFX with every own deletion costing at most $2r$ if $n\le7$, $s\le6$ or $(\lceil r\rceil-2)(s-5)\le n+1$. At any population and ratio the same conclusion holds under either internal count condition in [the theorem](MAIN.md). The auxiliary case $s=4$, $j=2$, $\lambda\ge3$ is also implemented.
* **AM.** When $s-j=2k>0$ and $0\le j<s\le n$, require a cheap assignment into triples and singles and no cheap assignment into one five, triples and singles. It suffices to have $k$ triples each with a single seeing two items, or $\lambda\ge4k-3$. This is a conditional extension at lower visible counts.
* **AN.** For six owners, nineteen chores, fourteen visible and $\lambda\ge5$, we obtain EFX for every ratio. The deletion bound is included for $r\ge2$. At equal prices that stronger bound is impossible. This lemma enables the seventh owner to return with a private pair.

## Use the constructors

Each entry is the bit mask of cheap observers of one labelled item. Bit $i$ denotes owner $i$. A zero is high to everyone. Equal entries at different positions represent distinct chores. The return value lists zero-based positions in owner order. Use integers, rational strings or Fraction objects.

~~~python
from allocate import allocate
from six import allocate as six_allocate
from wide import allocate as wide_allocate
x = [1,1,2,2,4,8,12,16,20,27,32,39,40,48,0,0,0]
events = []
print(allocate(6, x, '7/2', trace=events), events)
print(wide_allocate(6, x, 5))
print(six_allocate(6, [63]*14 + [0]*5, 7))
~~~

An OutsideDomain exception signals an unmet sufficient condition. The AM code works from the ordinary matching it finds and can succeed with fewer eligible positions when additional direct splits are available. AL attempts the residual construction even outside the price bound and counts its actual singletons. At seven owners the private pair case uses AN directly.

## Replay

Enter `efx-hinge/hinge` in a writable extraction. The default replay needs only Python's standard library. Full reproduction used Python 3.13.5, NetworkX 3.7, Pandoc and pdfLaTeX with New TX fonts from TeX Live 2026. Versions can affect matching choices or PDF bytes.

~~~sh
python3 -B replay.py
python3 -B replay.py --all
python3 -B package.py
~~~

* `audit.py` has no imports from the constructors. It enumerates owner subsets and checks all labelled deletions on every price interval and final ray in `examples.jsonl`. Records contain the family, owner count, masks and a list of [left, right, piles, events]. A zero right endpoint denotes infinity. The checker tests both endpoints, or the left endpoint and slope on a ray. Events are diagnostics only.
* `prior/witness.py` replays the previous obstruction to using two fours. `compare.py` tests matching decisions directly by Hall inequalities. `generate.py` regenerates all interval witnesses.
* `stress.py` supplies specific feasible starting assignments or obstructions to exercise the exchanges, including long walks. `wide_test.py` checks multiple chains and direct splits. `return_test.py` checks the price bound, all three intersection sizes in AN and the return to seven agents. Some tests deliberately call an internal construction to reach a branch that the first successful test can bypass.
* `find.py` was used to search for the six examples in `forced.json`. With optional z3-solver, try `python3 -B find.py 6 1`. The model can vary. Replay checks the supplied examples directly without Z3.
* Earlier proof notes AC, AG, AH, AI and AJ are included under `prior`. The local copies of the AC and AG code favor keeping the current singleton at a tie. AH, AI and AJ supply routines used by the constructor. `reduced.py` accompanies AJ for import compatibility. The current proofs do not use the computer-assisted unrestricted five-agent result.

The archive includes the manifest and reference logs. The local ledger, extraction transcript and handoff receipt are maintained outside it. All arguments and tests in this update were produced in one session. Independent mathematical review remains pending. Neither unrestricted six-agent existence nor Pareto efficiency is claimed.

# Choosing the long piles for chore EFX

[Proof note](output/pdf/efx-arc.pdf) · [Statements](MAIN.md) · [Exchange](WALK.md) · [Two choices](LINK.md) · [Finite lemma](FINITE.md) · [Six agents](PROJECTION.md) · [Checks](CHECKS.md) · [Plan](PLAN.md)

For labelled indivisible chores and additive costs from a common pair $1,r$, call a chore visible when someone sees it at cost one. Keep the labels at a tie. The surplus of a nonempty group is the number of chores seen by at least one member minus the number of members. Write $\lambda$ for the minimum such surplus. All guarantees are for complete EFX with every own deletion costing at most $2r$.

* **AJ, hand proof.** Assume $m=2n+s$, $5\le s\le n$, exactly $n+2s-1$ visible, $\lambda\ge s-2$ and at most $3|Z|$ visible items confined to each group $Z$. The construction works at every $r\ge1$. Complementation gives $M(Z)\le |Z|+s+1$ on proper sets, so the other cap used by the code is automatic. The earlier AI covers higher visible counts under both caps.
* **AK, computer-assisted.** With five agents, sixteen chores, at least two invisible chores and $\lambda\ge4$, the bound holds at $r\ge2$. This stronger conclusion lets a sixth agent return with a pair of private chores. The proof of AK uses only the new finite lemma and earlier hand arguments.
* **Six-agent corollary.** At seventeen chores assume at least fifteen visible and $\lambda\ge3$. At eighteen assume at least seventeen visible and $\lambda\ge4$. No further caps are needed. Both conclusions hold for all $r\ge1$.

## Construct an allocation

A list entry is the bit mask of cheap observers for a distinct item. Bit $i$ denotes cost one for agent $i$. All other bits denote cost $r$. Use an integer, rational string or Fraction. A zero mask is invisible to everyone. Returned piles list zero-based item indices.

~~~python
from allocate import allocate
from reduced import reduced
events = []
x = [1,1,15,6,6,4,10,8,8,113,48,48,32,80,64,64,0,0,0]
print(allocate(7, x, '9/2', trace=events), events)
print(reduced([31]*14 + [0]*2, 3))
~~~

`allocate` handles AJ and the six-agent case with all eighteen visible. For six agents with sixteen or seventeen visible among seventeen use `ai.allocate`. Use `reduced` for AK. The code checks the partition, EFX and the deletion bound. An OutsideDomain exception does not imply failure of EFX.

The earlier AI and AH implementations are `ai.py` and `ah.py`. The folder `prior` includes the AC and AG implementations and the earlier proof notes. A private concentration at seventeen chores uses the earlier computer-assisted five-agent theorem. The constructor solves that fixed subproblem by direct search. This replay does not regenerate the earlier five-agent tables.

## Reproduce

Enter `efx-arc/arc` in a writable extraction. The default replay uses Python's standard library. For the complete replay use Python 3.13.5, NetworkX 3.7, a C++17 compiler, Pandoc and pdfLaTeX with New TX. The reference build uses TeX Live 2026. Graph tie-breaking or PDF bytes may change with versions.

~~~sh
python3 -B replay.py
python3 -B replay.py --all
python3 -B package.py
~~~

* `audit.py` reads `examples.jsonl` without any constructor imports. Each record is [family, n, masks, intervals]. Each interval is [left, right, piles, events], with right zero meaning infinity. It verifies the hypotheses, the entire price range, all directed deletion inequalities and the bound.
* `small.py` proves the finite lemma by enumerating small masks up to sorted singleton counts. `direct.cpp` separately enumerates all owner labellings and uses direct subset inequalities. The counts refer to small-mask multisets before adding the necessary triple masks. The much larger space of completions is handled in the proof.
* `compare.py` uses direct Hall tests and recounts the odd components. `switches.py` tests failed marks on complete examples and checks the local exchange on separate synthetic inputs. `exercise.py` tests AK and six-agent returns at exact prices. `generate.py` regenerates the witnesses.
* The manifest covers the proof, code, earlier notes, witnesses and logs. The ledger, extraction record and pending handoff receipt are local to the research workspace.

These results await independent mathematical review. Unrestricted six-agent existence, lower visible counts at the same surplus and Pareto guarantees are outside the claims.

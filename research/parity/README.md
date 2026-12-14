# Parity matching for bi-valued chores

[Proof note](output/pdf/efx-parity.pdf) · [Theorem AH](MAIN.md) · [Matching](MATCH.md) · [Exact checks](CHECKS.md) · [Initial target](PLAN.md)

For common positive additive costs, write $m=2n+s$ with $5\le s\le n$. Suppose every nonempty group sees at least $s-1$ more distinct cheap items than members. The proposed theorem gives complete EFX for all such inputs. No separate restriction on the count of visible items is needed. The previous result ended at $n+2s-2$ visible items. The advance starts at $n+2s-1$.

The original plan asked if the two marks of the earlier graph could be exchanged. This proof directly solves for every owner simultaneously, allowing the set of triple owners to change. A failed perfect matching gives a partition used by a different construction. The original question about exchanges within a fixed graph is unnecessary here and is not asserted.

## Using the constructor

Run from the directory containing `allocate.py`. Each labelled item is a nonnegative mask, with bit $i$ indicating cost one to agent $i$. The input price is the common high-to-low ratio as an integer, exact string or Fraction. Identical masks retain different positions. Piles contain the zero-based positions. The constructor checks all deletions. An input outside the theorem can still have EFX.

~~~python
from allocate import allocate
# Six agents, 17 items, 15 visible. Two groups with no common items.
events = []
x = [7]*7 + [56]*8 + [0]*2
print(allocate(6,x,'7/2',trace=events),events)
~~~

The upper-inventory path checks for a private triple first. Otherwise it tries the marked case at $j=s-1$ and the ordinary case at $j\ge s$. The code imports unchanged earlier constructors from `prior`, which also contains the AC and AG proof notes. Only the specific core lemmas named in Section 2 are needed. The supplementary code uses [Tutte-Berge and maximum matching](https://math.mit.edu/~goemans/18433S15/matching-nonbip-notes.pdf). General motivation appears in [Section 8 of the December preprint](https://arxiv.org/pdf/2612.15762#page=17). No priority claim is made.

## Reproduction

Enter `efx-parity/parity` after extraction. The default check verifies the manifest, hypotheses, coverage and costs without importing solver code. Full replay requires a writable extraction.

~~~sh
python3 -B replay.py
python3 -B replay.py --all
~~~

Full replay used Python 3.13.5, NetworkX 3.7, Pandoc and TeX Live 2026 with New TX. It recomputes `examples.jsonl`, all three test logs and the PDF. Matching choices and PDF bytes can depend on software versions. The earlier copies are verified by digest. Run `python3 -B package.py` to reconstruct the deterministic archive.

* `generate.py` produces labelled profiles and witnesses for closed intervals and final rays. Records are [family, n, masks, intervals]. Each interval is [left, right, piles, diagnostics]. A right endpoint of zero denotes infinity.
* `audit.py` enumerates group neighborhoods and checks every deletion against the minimum rival price and the additional bound $2r$. A ray is checked by value at its finite endpoint and by slope. No trace is needed as a proof of EFX.
* `compare.py` compares matching decisions with direct Hall demands and verifies barrier deficiencies by rebuilding graph adjacency as bit sets. It tests only eligible upper-inventory cores of the stored examples with at most eight agents.
* `barriers.py` supplies deletion sets for exceptional cases, including the branch where a special owner takes three cheap items. Its forced inputs need not follow the default solver's choice of deletion set.

The tests and proof are local work in the same session. Independent mathematical review remains pending. No unrestricted or Pareto claim is made.

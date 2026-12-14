# Chore EFX at minimum surplus three and four

[Theorems AO and AP](output/pdf/efx-bend.pdf) · [Proof outline](SCOPE.md) · [Verification](CHECKS.md)

Costs are additive with common values $1,r$ for $r\ge1$. A group sees the union of the chores cheap to its members. Let $\lambda$ be the minimum, over nonempty groups, of the number seen minus group size. Let $L$ count chores seen by at least one owner. Proposed Theorem AO guarantees a complete EFX allocation with own cost after every single deletion at most $2r$ in these cases.

| Owners | Chores | Minimum $\lambda$ | Allowed $L$ |
|---|---|---|---|
| 6 | 17 | 3 | All |
| 6 | 18 | 4 | All |
| 7 | 19 | 3 | Up to 15 |
| 7 | 20 | 4 | Up to 15 or exactly 17 |

[Theorem AP](LOW.md) gives the same guarantee at six owners with thirteen visible chores among seventeen or fourteen among eighteen when every proper group confines at most twice its size in visible chores. A group confines a visible chore when every observer belongs to it. This allows one less unit of minimum surplus. The [joint miss argument](MISSES.md) and [matching proof](HIGH.md) use no finite classification.

## Construct an allocation

Run inside `efx-bend/bend` with NetworkX installed. In `allocate(n, masks, ratio, *, trace=None)` each mask is an integer. Bit $i$ marks a cost of one to owner $i$. A zero mask costs $r$ to everyone. Keep the labels at $r=1$. Use an integer, a string such as `"7/3"` or a `fractions.Fraction` for the ratio.

```python
from allocate import allocate

x = [1,1,2,3,4,5,9,9,17,17,33,33,63,63,63,0,0,0]
events = []
print(allocate(6, x, 5, trace=events), events)
```

The returned lists give original zero-based chore indices in owner order. The example uses the exceptional pattern of [Section 11](STAR.md). See [the test output](challenge.log) for a partition. The constructor checks the partition, every EFX inequality and the deletion bound. An `OutsideDomain` exception for a failed sufficient condition leaves existence undecided.

## Reproduce

From a writable extraction, enter `efx-bend/bend`. Use `python3 -B replay.py` for a standard-library check. It verifies the manifest, checks the stored allocations with `audit.py` and reruns the classification by saturated sets in `second.py`.

Use `python3 -B replay.py --all` to also compile the integer search, regenerate the allocation records, run adversarial tests and rebuild the PDF. Use `python3 -B package.py` to recreate the archive. The tested environment used Python 3.13.5, NetworkX 3.7, a C++17 compiler invoked as `c++`, Pandoc and pdfLaTeX with New TX fonts in TeX Live 2026. Different versions can change tie choices or PDF bytes. Full replay compares bytes.

## Evidence and limits

* [Integer enumeration](FINITE.md) and [saturated sets](SECOND.md) classify the finite case with six owners and fifteen visible chores among eighteen. They use separate programs and different pruning arguments. Both find four possible small-mask patterns up to relabelling. The extra run at index two checks a case proved by counting.
* [Allocation checks](audit.log) cover 5,878 labelled profiles including 1,174 covered only by AP over the entire price range for each stored profile. The verifier checks affine inequalities at endpoints and on unbounded rays. These profiles are samples. [Challenge tests](challenge.py) include the four-owner reservation in [Section 5](CROSS.md).
* Earlier proof notes are in `prior/`. The higher-count constructors and their dependencies come from the preceding package. The local `prior/ag.py` also accepts an order for assigning extra items to inactive owners. One earlier branch uses the computer-assisted five-agent theorem. This replay does not rerun the five-agent tables.

The proof and both classification programs were developed in one research session. Independent mathematical review is pending. Unrestricted six-agent EFX remains open in this work.

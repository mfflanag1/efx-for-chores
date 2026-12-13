# A singleton among three cost rows, with at most ten agents

Local computer-assisted theorem, 12 December 2026. The [five-agent proof](../singleton/SINGLETON.md) supplies the underlying reduction. The tables here extend it to 18 population splits. [Independent check](../singleton/REVIEW_LADDER.md) · [Exact verification results](verified.json) · [Labelled constructor](allocate.py).

**Theorem.** Take $a,b,1$ agents of three types, $a\ge b\ge1$, with $5\le n=a+b+1\le10$. For a common real $r\ge1$, each item has additive cost 1 or r to each agent. **Any finite number of items admits EFX.** The allocation may depend on r. A rational-input construction using the fixed tables takes polynomial time in the explicitly listed input. The five-agent result covers at most three types, since the rows can coincide and every partition of five into three nonzero counts has a singleton.

For $b\ge2$ and $r\ge2$ the exceptional singleton C can have arbitrary nonnegative monotone costs. The same strengthening holds for $a=b=2$ down to $r=1$ by the separate five-agent tables. The statements here concern existence of EFX. There is no guarantee of efficiency or, for the supplementary direct records, simultaneous surrogate matchings.

## Proof

Ratios through two follow from the positive part of [the round-robin proof](../zero/README.md). With no zeros the first s agents pick once and all agents then pick in q identical rounds for $m=qn+s$. This also follows from [He and Tao, Section 5](https://arxiv.org/pdf/2606.08872). Hence take $r\ge2$.

Apply Steps 1–3 of the [coupled proof](../singleton/SINGLETON.md) to the projection onto A and B. In each class X or Y reduce the count z by
$$
f(z)=z\ (z<n),\qquad f(z)=n+(z\bmod n)\ (z\ge n).
$$
Take the H count modulo n. Use the marking families directly and, when $b=1$, the analytic family $(h,x,y)=(0,n-1,n+1)$ of Step 4. For each remaining projected inventory the two allocations in a certificate assign the extra agent differently. Every pile on the side without an extra agent contains its counterpart from the other partition. After restoring uniform rounds and coupling the labels, a cheapest pile for C across both allocations can therefore be taken on a side with an extra agent. Unit inequalities on every row that may receive a cheap round justify restoring arbitrarily many rounds. In the equal split it suffices to order x and y after reduction. The following exact count includes the shorter five-agent tables for $r\ge2$.

| n | Splits | Residuals | Marking | Analytic | Tabulated | Interval records | Partial projected coverage |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 2 | 775 | 125 | 1 | 649 | 699 | 0 |
| 6 | 2 | 1,728 | 264 | 1 | 1,463 | 1,652 | 0 |
| 7 | 3 | 3,479 | 490 | 1 | 2,988 | 3,503 | 0 |
| 8 | 3 | 6,144 | 832 | 1 | 5,311 | 6,509 | 7 |
| 9 | 4 | 10,287 | 1,323 | 1 | 8,963 | 11,157 | 61 |
| 10 | 4 | 16,000 | 2,000 | 1 | 13,999 | 18,048 | 152 |

Every partial projected case has $b=1$. This proves the result for $b\ge2$ including the stated freedom in C. For $b=1$, start by deleting every item cheap to A and at least one of B,C. Each such item is cheap to at least $n-1$ agents. It can be restored one at a time by [Kobayashi, Mahara and Sakamoto, Lemma 4.2](https://arxiv.org/pdf/2305.04168#page=10). Equivalently apply the directed-cycle or directed-path proof in Step 1 at each insertion, ignoring the additional surrogate invariant. The exceptional agent may change. This step is performed **before choosing** the projection.

There remain five actual classes. Let $H,X,U,V,W$ count items cheap respectively to nobody, only A, only B, only C, and both B and C. Projecting onto A and B, or onto A and C, gives two keys
$$
((H+V)\bmod n,f(X),f(U+W)),\qquad
((H+U)\bmod n,f(X),f(V+W)).
$$
For each key the table and direct arguments above cover an unbounded closed interval starting at some $L_i\ge2$. It suffices to handle $[2,\min(L_1,L_2)]$ when both endpoints exceed two.

Reduce H modulo n and reduce each other true count by f. Both keys are preserved since f preserves residues and $f(f(x)+f(y))=f(x+y)$. Each of U,V may now be as large as $2n-1$. Exchange B and C if necessary so that reduced U is at most reduced V. This finite reduction leaves the following supplementary checks.

| n | Direct residuals | Closed interval records |
|---:|---:|---:|
| 8 | 1,088 | 3,216 |
| 9 | 10,789 | 30,544 |
| 10 | 30,324 | 90,191 |

In the direct files a digit is the mask of the cheap rows with bits 1,2,4 for A,B,C. Each line contains the lower and upper rational endpoints as four integers and the n assigned words, A first and then B,C. These are actual EFX allocations. For each observer who finds any class with reduced multiplicity at least n cheap, the owner's cost minus one is bounded by the cost of every bundle in that view. Thus restoring every omitted round by distributing one item per bundle preserves EFX. Restore the initially deleted items last. This finishes the proof.

## Verification and computation

Run `python3 -B verify.py` here, and `python3 -B audit_ladder.py --direct` in the sibling singleton directory. They use independent implementations. Neither relies on the generators' success reports or missing-case logs. The first also rechecks the all-ratio five-agent tables. For the larger tables they enumerate the projected domains, derive the required direct coverage from the paired records, check paired containments and item conservation, and verify all cost inequalities at both endpoints, using the slope at infinity. Affine inequalities extend from the endpoints to each interval. There are 41,568 paired-format records, of which 4,531 actually use two different partitions, and 123,951 direct records. No search-completeness assumption is needed.

For regeneration in a working copy use the following commands.

```sh
bash gather.sh 10
python3 -B produce.py
clang++ -O3 -std=c++17 repair.cpp -o repair
for n in 8 9 10; do ./repair "$n" < "extra-$n.in" > "lifted-$n.txt" 2> "lifted-$n.log"; done
python3 -B verify.py
```

The projected generator intentionally reports partial coverage. The supplement takes over where necessary. The generator searches at rational probes, while the verifier works directly with closed intervals. In this finite domain every partial lower endpoint is integral. The verifier accepts arbitrary rational endpoints.

For a concrete allocation, from this directory use the following Python call.

```python
from fractions import Fraction
from allocate import allocate
piles, method = allocate(2, 2, Fraction(9, 2), [1]*12 + [2]*3 + [4]*6 + [7])
```

The returned bundles index the input list starting at zero. The interface takes the common-pair model only. The constructor matches real labels, checks actual acceptability by bipartite matching and tries all insertion locations. At n=5 it also enforces that every pile is acceptable to A or B. Run `python3 -B allocate.py` for the seeded labelled checks in [allocate.json](allocate.json). Each output is checked against the original rows for every possible removal.

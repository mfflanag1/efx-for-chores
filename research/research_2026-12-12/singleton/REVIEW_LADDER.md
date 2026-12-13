# Independent check of the singleton extension

12 December 2026. I checked the logic of the extension to populations (a,b,1), a ≥ b ≥ 1 and 5 ≤ n = a+b+1 ≤ 10, and checked the exact interval certificates in `../ladder/`. I found no uncovered residual or invalid endpoint comparison. This review independently implements the coverage and inequality checks for the larger tables. I developed the original n=5 coupled-partition method, so this review should be read alongside the separate review of that underlying proof.

## Scope and reasoning

For b ≥ 2 the proof of Steps 1–3 of [SINGLETON.md](SINGLETON.md) is independent of n. Equal-size group symmetry compares the two reduced native counts. Marking applies directly with full native inventory whenever its stated residual test holds. In particular, in a marking branch h≥b≥1 and h+y≤n imply y<n. No Y round must be restored there. The transpose has the same property.

For b=1, deleting every A-cheap item cheap for either singleton is sound for actual EFX. Each such item is cheapest for at least n−1 agents. Apply [Kobayashi, Mahara and Sakamoto, Lemma 4.2](https://arxiv.org/pdf/2305.04168#page=10) for each insertion with its own exceptional agent. The five remaining masks are 0,1,2,4,6, encoding nobody cheap, A only, B only, C only, and both B and C. Denote their counts by H,X,U,V,W.

Define f(z)=z when z<n and f(z)=n+(z mod n) otherwise. The A,B projection gives the key

`((H+V) mod n, f(X), f(U+W))`.

The A,C projection gives

`((H+U) mod n, f(X), f(V+W))`.

One applicable projection suffices. A marking key or the analytic key (0,n−1,n+1) from Step 4 works at every ratio in the table's domain. Otherwise the corresponding intervals cover [L,∞), where L is the least certified endpoint. The union across the two projections starts at the **smaller** L. Direct witnesses are required only when both L values exceed 2. I derived these endpoints from the table rows, independent of the search diagnostics.

Reducing H modulo n and X,U,V,W each by f preserves both keys. Indeed f preserves the residue of each count, and f(z)≥n exactly when z≥n. For any two nonnegative counts either both are below n and neither changes, or one is at least n before and after reduction. Thus the status of their sum relative to n also persists. This proves f(f(U)+f(W))=f(U+W), and likewise with V. Exchanging the singletons is a symmetry, allowing f(U)≤f(V).

The direct witnesses use n−2 A owners followed by B,C. A true mask appearing at least n times in the reduced inventory signals a possible full round of that same mask. The unit bound is required for every row cheap in at least one such mask. All costs then grow by a row-dependent common increment. Rows facing only expensive additions preserve EFX through the usual trimmed-cost argument, including empty initial piles. This reasoning applies to a direct allocation on true masks, independently of the choice of projection.

The conclusion for the whole extension is **actual EFX**. The direct witnesses and changes in the exceptional agent during insertion do not establish the simultaneous surrogate property throughout the expanded range. The certificates below cover real r ≥ 2. Smaller ratios follow from the separate small-ratio result. Populations without a singleton are outside this check.

## Recount

| n | Projected interval records | Partial projection keys after analytic case | Direct residuals up to singleton exchange | Direct interval records |
|---|---:|---:|---:|---:|
| 5 | 699 | 0 | 0 | 0 |
| 6 | 1,652 | 0 | 0 | 0 |
| 7 | 3,503 | 0 | 0 | 0 |
| 8 | 6,509 | 7 | 1,088 | 3,216 |
| 9 | 11,157 | 61 | 10,789 | 30,544 |
| 10 | 18,048 | 152 | 30,324 | 90,191 |
| Total | 41,568 | 220 | 42,201 | 123,951 |

The respective counts by upper endpoint of the direct intervals, grouping complete residuals rather than individual records, are as follows.

| n | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|
| 8 | 0 | 1,088 | 0 | 0 | 0 |
| 9 | 1,760 | 3,810 | 3,657 | 1,562 | 0 |
| 10 | 4,540 | 7,420 | 7,524 | 6,900 | 3,940 |

## Reproduction

Run `python3 -B audit_ladder.py --direct` from this directory. The recorded output is `audit_ladder.json`. The script reads only the `case-*.txt` and `lifted-*.txt` certificates. It enumerates the full projected grid and the full true-mask Cartesian product, discarding the required symmetries and analytic cases. It verifies exact equality of required and recorded direct inventories, interval adjacency from 2 through the appropriate endpoint, and unbounded projected tails.

With `--direct` the checker also tests projected resource counts, paired containments, and every owner inequality for both the projected and direct records. Costs at finite endpoints are integer-scaled and at infinity the comparison uses slopes. The cheapest-removal test suffices since costs are additive. For owners with possible cheap additions the test uses the stronger unit bound. The reported counts include partial projected records for analytic keys if those records occur in the files. The verifier does not use those records to discharge the analytic case.

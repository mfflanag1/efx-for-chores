# Second reading of the local and five-empty-item lemmas

12 December 2026 · Built-in Codex session sixstruct

**Verdict.** The [sparse complement lemma](../local/RESULT.md) and [five-empty-item lemma](../tiny/RESULT.md) pass. Both proofs give one assignment for all independent normalized low prices in $[0,1/2]$, including deletion of a free item.

**Scope.** I checked both hand arguments and read and reran the optional local checker. I used these lemmas in neighboring work on the upper and one-outside-agent branches. I did not write the reviewed proofs or their checker. The optional replay reused the supplied implementation.

## Sparse complement

After setting aside $H$ there are $2k+1$ items and $k+1-s$ empties in the projection. Shortening its triple increases both counts by one and keeps every outside pile cheap to its owner and high for all of $L$. Local deletion leaves at most two and outside deletion leaves at most twice the owner's low price, sufficient since every local pile has length at least two.

For $s=1$ the $k$ available empty items suffice for the triple and all other pairs. At $s=2$ and $k=1$ all three available items are cheap, so the direct triple succeeds. For $s\ge2$ and $k\ge2$, the union bound for rows with no disjoint cheap pairs is at most $k+1$. This uses both single-row degree bounds in the two-copy Hall test. Releasing one more empty item for $s=2$ provides exactly the $k$ required.

For $s=3$ the largest possible number of witnesses for a maximal row occurring once is four. Padding to four preserves those witnesses. A cheap quadruple compares to the mixed pairs since $3x\le1+x$. For the two-triple construction the second pair has $k-1$ possible additions. With all rows small, its first rival holds two disjoint cheap items already, so cannot see both items of that pair as cheap. The other $k-2$ rivals exclude at most one addition each. If the chosen pair contains an item outside a repeated maximal row, only small rows containing that item can exclude an addition. Neither copy of the repeated row excludes any.

When the repeated maximal row covers the whole neighborhood, the third hypothesis bounds each remaining degree by $k$. For $k=3,4,5$ the counts of good triples are at least $19,27,26$. In a circular ordering of at least six items, relative to a fixed triple interval every intersecting interval starts within two steps on either side. The two forbidden pairs of starts at distance three leave at most three starts including the fixed one. Averaging gives upper bounds $10,15,21$ for intersecting families, strictly below those counts. The resulting two triples and the remaining pairs use all items. The separate $k=2$ case keeps the outside triple and has exactly five cheap items for the two local agents.

## Five empty masks

The chosen first item has at most three other cheap observers. Inclusion maximality and multiplicity one give an excluding witness for each of them within the selected row, so four items suffice. In the two-triple case at most three rivals can see both items of the second pair as cheap, and each can exclude at most one of the five unused items. An item outside the repeated large maximal row can only be cheap for small rows once the first case has been excluded.

If the two repeated rows see all nine items as cheap, any other observer sees at most four different cheap labels. The eight-label condition permits just one additional copy beyond the first occurrences. Thus at most $4\binom{5}{3}=40$ triples are bad. For two disjoint uniformly ordered triples the union bound $80/84<1$ suffices without independence. The three remaining nonempty items and five empties form the required four pairs. Every deletion comparison remains valid at both boundary prices.

## Optional replay

The [checker](../local/check.cpp) lists sorted projected multisets with additional empty labels allowed, orders agents by nondecreasing cheap count, and filters the multiplicity and repeated-row conditions. Its assignment test checks disjoint ownership, exhaustion, actual deletions against each local pile and the outside lower bound at both endpoints. I rebuilt it with C++17 and reproduced [the transcript](../local/verified.log) byte for byte. The counts sum to 1,948,786 admissible records, 1,946,860 retained triples, 1,926 shortened triples and 213,853,864 directed local comparisons.

Reviewed SHA-256 values follow.

```
e7b1229f5aee941113ae6b13f13cd7961d9be762d9b330cb966537763c7f1b33  ../local/RESULT.md
53b8bf233f6bf8974cada69cced493555d532bfa036ef4ea09e24a3f97f3af25  ../local/check.cpp
de22a2386bf9037d1873d8f478867d645eee2535835677b6470e047e0e44bcdc  ../local/verified.log
1d704da074ad568fd2d87a5704523826bc973997921ea6f9c31ec7fe616922bd  ../tiny/RESULT.md
```

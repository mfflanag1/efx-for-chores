# Six agents when at least two agents violate Hall's condition

12 December 2026 · Local computer-assisted proof

**Theorem.** Six agents divide any finite set of indivisible chores with additive costs from a common positive pair. Set aside the items cheap for five or six agents. If **some set of at least two agents collectively sees fewer cheap remaining chores than its size**, there is a complete EFX allocation. The conclusion also holds for independent low prices in $[0,1/2]$ when high prices are normalized to one. Every deletion counts, including removal of a free item.

No restriction is imposed on row multiplicities or on the number of chores. If this theorem does not apply, either every agent can be matched to a distinct cheap item or precisely one agent sees no cheap items and every nonempty subset of the other five has at least one more cheap neighbor than its size. In the latter case deleting any one item still leaves a matching for those five. These are the two unresolved alternatives **for this reduction**.

## Applying the bound on the maximizing set

Write $N(S)$ for the union of the cheap chores of agents in $S$, counting occurrences. Maximize $d=|S|-|N(S)|$. Under our hypothesis a maximizing set exists with $|S|\ge2$, since a singleton has deficiency at most one. The [first part](RESULT.md) proves the theorem for $|S|\ge3$ and gives all preliminary reductions. Its counts and review concern only that part. The size-two argument below completes the stated theorem.

For clarity, the preliminary reductions used in both parts are as follows.

* For a common ratio $r\le2$ normalize prices to $1,r$. Use a partial initial round of $m\bmod6$ agents followed by full rounds in the same order, taking cheapest remaining items. Comparing two equal-length sequences, earlier picks are weakly preferred by the earlier picker. A later pick except the last is no dearer for the later picker than the earlier agent's next choice. This bounds the later picker's excess by $r-1\le1$. For a short picker comparing to a long one the spare initial item offsets this bound. A long picker can discard her initial pick, cheapest in her pile, and compare the remaining rounds to a short picker termwise.
* For other cases normalize high prices to one. Strip full rounds of six uniformly expensive items as in the first part. After solving, restore these rounds before the set-aside cheap items. To insert a cheap item, choose five cheap agents and give each an arrow to the owner of a minimum pile in her view. On a cycle, including a loop, assign its indicated piles and append the item to one of those piles. Every deletion there leaves at most the previous minimum. With no cycle append to the sixth agent's pile. If she rejects it, give her a minimum pile in the new partition, necessarily elsewhere. Follow the prior arrows from that pile's owner to her, each displaced agent receiving the indicated pile. The final predecessor takes the enlarged pile, formerly a minimum. All untouched owners compare against weakly increased costs. This works for zero prices as well.
* Throughout, [Kobayashi, Mahara and Sakamoto, Theorem 3.1](https://arxiv.org/pdf/2305.04168#page=7) applies to every additive instance with at most twelve chores. If a cost is zero, let positive approximations converge to it. Some allocation recurs infinitely often, and its literal inequalities are closed.

## Two agents in the maximizing set

Let $|S|=2$. Put $T=N(S)$, $t=|T|\le1$, $L$ the four remaining agents and $B$ the bulk of chores outside $T$. Reserve distinct cheap bulk items for all four agents of $L$, possible by the second injection in [the first part](RESULT.md). Uniformly expensive rounds were removed before the reservation. If fewer than seven bulk chores remain, the small-inventory theorem applies.

While the bulk has at least thirteen chores, peel six unreserved items as a batch. There are at least nine unreserved items with at most four active agents, satisfying the bound $\max(6,5+u)$ of the first part. **In the first batch include at least the lesser of two and the number of uniformly expensive items.** Indeed a Hall-deficient group's discarded cheap neighbors never include any uniformly expensive item. At the successful stage the matching uses at most four items, none uniformly expensive, and at least two padding positions are available. The reservation itself contains no uniformly expensive item.

The remaining bulk has size seven through twelve and still admits the reserved matching. It has at most five uniformly expensive items, and at most three if any batch was peeled. Check one row of [the table in `six_agents/struct/k2/w`](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-12/six-hall.zip) for each such bulk and each $t=0,1$. Number the four agents of $L$ by $0$ through $3$. Bulk masks range from 0 through 15. Use increasing bulk size, then lexicographically increasing sorted words. To fix names sort rows by nondecreasing number of cheap bulk items, retaining the lexicographically smallest word under permutations preserving these counts. This retains at least one representative of every orbit. For each word check $t=0$ then $t=1$.

An ordinary row gives one owner digit per item, in word order and then the placeholder if present. The placeholder is cheap to everyone and its owner must be one of the two agents in $S$. Orient those two agents to let an actual cheap owner receive the item of $T$. The same substitution proof as in the first part applies. All four agents of $L$ have the stronger bound, so any peeled batches can be restored.

Every marker has **at least four uniformly expensive items**, checked explicitly. Consequently it arises only when no batch has been removed. Ordinary EFX now suffices. Up to twelve items use the small-inventory theorem. The only larger cases have twelve bulk items and one item of $T$. For each such marker, [the second table](k2/extras) gives actual EFX assignments for every possible mask of that last item in increasing numerical order. These are the 41 masks in $16,\ldots,63$ having at most four set bits. This completes the proof.

| Size-two check | Count |
|---|---:|
| Bulk representatives | 1,367,931 |
| Keys with and without the placeholder | 2,735,862 |
| Generic protected assignments | 2,735,669 |
| Markers of size at most twelve | 186 |
| Thirteen-item markers | 7 |
| Actual thirteen-item assignments | 287 |
| Literal deletion comparisons | 387,096,996 |
| Additional protected comparisons | 131,312,112 |

The [C++ verifier](k2/verify.cpp) reconstructs the domain using an explicit matching recursion and tests the lexicographic convention by permuting masks. It reads to exact exhaustion and checks owner digits, the uniform-item lower bound on markers, every literal deletion against every rival, and every required stronger comparison. Each inequality is affine in the one observer's low price. The verifier checks identical owners at both endpoints with integer prices $(0,1)$ and $(1,2)$.

## Reproduction

From this folder, run

    python3 -B verify.py
    (cd k2 && c++ -O3 -std=c++17 verify.cpp -o verify && ./verify)
    (cd ../close && c++ -O3 -std=c++17 review_struct.cpp -o review_struct && ./review_struct)

The [first verification log](verified.log) and [size-two verification log](k2/verified.log) report the respective domains. The [independent review](../close/REVIEW_STRUCT.md) and third command concern **only the first part**. The size-two verifier uses different matching and orbit tests from the discovery code. All proof tables are included. The common preliminary argument is reproduced above.

To repeat the optional discovery process in a **separate copy**, compile `produce.cpp` as `produce` with C++17 at optimization level 3, run `python3 -B generate.py` and then `sh k2/regenerate.sh`. This rewrites candidate tables in that copy. Run the three verification commands afterward. C++ tie ordering may affect witnesses. Only successful checks are relevant to the proof.

This is a local computational result pending author and specialist review. Neither priority nor publication approval has been established.

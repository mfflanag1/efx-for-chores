# Six agents with a tight set in the cheap-item graph

12 December 2026 · Local computer-assisted proof

**Theorem.** Six additive agents divide a finite inventory. A chore's mask lists the agents for whom it has the lower of two costs. Set aside masks containing five or six agents. In the remaining bipartite graph, let $N(S)$ denote the chores incident to agents of $S$, counting occurrences. Suppose there is a matching giving each agent one cheap chore and
$$
|N(S)|=|S| \quad\text{for some } |S|\ge2.
$$
Then a complete EFX allocation exists for every common positive pair. The result also holds with independent low costs $x_i\in[0,1/2]$ and high costs normalized to one, including every deletion of a free item.

Together with the [deficiency theorem](../../six_agents/struct/README.md), this proves that under full matching every group of at least two agents in a counterexample would need **strict surplus**. An unmatched singleton needs separate treatment. The proof here requires a full matching, including when the tight set is the whole population.

## Reductions

EFX means $c_i(P_i\setminus\{e\})\le c_i(P_j)$ for every own chore $e$ and every rival. With common costs $1,r$ and $1\le r\le2$, start with $m\bmod6$ picks by the first agents, then run complete rounds in that order, taking a cheapest remaining chore each time. Between equal-length pickers, the earlier one's termwise comparison is favorable. Each of the later one's picks except the last costs at most the earlier one's next pick in her view. The excess is at most $r-1\le1$. For a short picker against a long picker the initial pick offsets this bound. A long picker against a short one may discard her initial pick, a cheapest item of her pile, then compare termwise. This is the picking argument in [He and Tao, Section 5](https://arxiv.org/pdf/2606.08872v3).

Otherwise normalize high costs to one. To reinsert a deferred chore, have five cheap agents point to owners of minimum piles in their respective views. On a directed cycle, loops included, give the agents their indicated piles and append the item to one of these piles. Deleting any one item there leaves at most the old minimum cost. Without a cycle, all paths lead to the sixth agent. Append the item to her pile. If she rejects it, give her a minimum pile in the new partition, necessarily elsewhere. Follow the old arrows from its displaced owner to her, reassigning the indicated piles. The final predecessor accepts the enlarged pile by the same deletion argument. Untouched owners face weakly increased comparison costs. This also works at zero. See [Kobayashi, Mahara and Sakamoto, Lemma 4.2](https://arxiv.org/pdf/2305.04168#page=10).

First remove groups of six empty masks, leaving at most five. These chores are high for everyone. Restore them one per pile before the deferred items. Each old comparison increases equally on both sides, and deleting a new item is at least as helpful as deleting an old one. An initially empty owner can delete her new item. This step preserves the graph hypotheses. For at most twelve remaining items use [Kobayashi, Mahara and Sakamoto, Theorem 3.1](https://arxiv.org/pdf/2305.04168#page=7). At zero cost, some allocation for positive approximations recurs infinitely often, and all literal deletion inequalities pass to the limit.

## Extracting batches

Choose a smallest tight $S$ among sets of size at least two. Write $k=|S|$, $T=N(S)$, $L$ for the other $\ell=6-k$ agents and $B$ for the bulk of chores outside $T$. Every full matching uses all $k$ occurrences of $T$ on $S$ and matches $L$ into $B$. For $k=6$ only empty masks are left in the bulk, so there are at most eleven chores. For $3\le k\le5$ every item of $T$ meets at least two members of $S$, since every $(k-1)$-subset of $S$ has at least $k$ neighbors. More generally every subset of $S$ of size $h$ with $2\le h<k$ has at least $h+1$ neighbors in $T$.

Reserve the $\ell$ matched bulk items. A batch consists of six items with an assignment of one per agent giving each a minimum item within the batch. While the bulk contains at least thirteen chores for $\ell=4$, or at least twelve for $\ell\le3$, remove a batch from outside the reservation.

Indeed the unreserved pool has at least nine items and at most four active agents, those seeing some low item there. In general $\max(6,5+u)$ items suffice for $u$ active agents. If Hall fails for a set of $a$ active agents, temporarily discard all their at most $a-1$ neighbors. The new pool has at least $6+u-a$ items and at most $u-a$ active agents. Iterate until a matching exists. **At this last stage**, if there are $v$ active agents, use the matched items and pad with exactly $\min(z,6-v)$ empty masks, where $z$ is the current number of empty masks. None was temporarily discarded or matched. Fill any remaining slots arbitrarily. Unmatched agents see every remaining item as high. All temporarily discarded items stay in the bulk.

Each extraction therefore removes at least $\min(z,k)$ empty masks. The final bulk is of size seven through twelve for $\ell=4$ and six through eleven otherwise. If it started below the respective lower bound the small-inventory theorem already applies. The reserved matching survives. With one exception branch below, the tables supply EFX and the additional protection
$$
c_i(P_i)-x_i\le c_i(P_j)\quad (i\in L,\ j\text{ arbitrary}).
$$
Restoring a batch then preserves protection because each owner gets a minimum increment. The members of $S$ see every bulk item as high and retain ordinary EFX.

## Certificate domain

Number $L$ first, then $S$, starting at zero. A mask has bit $i$ set for each cheap agent $i$. Sort each multiset in increasing mask order. In the indicated size ranges take every bulk multiset on $0,\ldots,2^\ell-1$ with at most five zeros and a matching for $L$, by increasing size then lexicographic order. For $\ell=4$ additionally put agents in nondecreasing order of low counts, keeping only a lexicographically least word among permutations preserving those counts. This includes every orbit.

1. Read one owner digit per chore of the bulk followed by $k$ universally cheap placeholders, or an asterisk. The placeholders go to distinct members of $S$. Replace each by its owner's matched item of $T$. The owner price stays fixed and every comparison cost can only increase.
2. At an asterisk take every sorted $k$-multiset of masks of weight at most four intersecting $S$, admitting a matching for $S$ and satisfying the strict subset tests above. Retain the lexicographically least word under permutations of $S$ alone. Read owners for the bulk followed by this actual $T$. The table handles all possible orientations relative to $L$. Inequalities hold over the whole independent price cube, so the renamings are harmless.
3. **A second asterisk** occurs only for $\ell=4$ with at least three remaining empty masks. If no extraction took place, use an ordinary EFX record in p2. If any extraction took place, there was exactly one and exactly three empty masks remain. Indeed there were at most five initially, and each extraction uses at least two as long as two remain. The specified padding rule forces $v=4$ in this batch. Thus its four nonempty items match all of $L$. For every such case p3 supplies an ordinary EFX record for two additional empty masks at the front, the bulk, $T$, then four placeholders of mask 15 assigned one per member of $L$. Restore each actual matched item at its owner's placeholder. Again owners retain their prices and comparisons only improve. There is no further batch to restore.

The [checker](check.cpp) reconstructs the domains in this order. The first tables for $\ell=1,2,3,4$ are g1, g2, g3, w and the second are ex1, ex2, ex3, extras. Each file must end exactly after its prescribed records. Every individual deletion and every required protection inequality against every pile is checked on identical owners at integer prices $(0,1)$ and $(1,2)$. The normalized inequalities are affine in the single observer's low price. Insertions and the small-inventory branch may depend on the prices.

| k | Bulk keys | First markers | T representatives per marker | Second requests |
|---:|---:|---:|---:|---:|
| 2 | 1,367,931 | 938 | 351 | 329,238 |
| 3 | 69,552 | 314 | 594 | 186,516 |
| 4 | 1,040 | 158 | 2,825 | 446,350 |
| 5 | 36 | 17 | 10,818 | 183,906 |

Of 1,438,559 bulk keys, 1,437,132 take the universal placeholders. The actual-label tables give 1,145,584 protected assignments. The other 426 requests use p2 and 85 also require p3. The [reference verification](verified.log) checks 416,950,452 literal comparisons and 103,546,452 additional comparisons.

Run from this folder with a C++17 compiler.

    c++ -std=c++17 -O3 check.cpp -o check
    ./check

The proof only needs the tables and checker. Search failures denote branches, with no logical implication of impossibility.

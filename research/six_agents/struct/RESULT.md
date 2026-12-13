# Six agents with a deficient cheap-item matching

12 December 2026 · Local computer-assisted theorem

**Theorem.** Let six additive agents have costs in a common positive pair. Set aside chores cheap for five or six agents and consider the remaining cheap-item graph. For each set of agents $S$, write $N(S)$ for the set of chore occurrences cheap for at least one member of $S$. If
$$
d=\max_S (|S|-|N(S)|)>0
$$
and some maximizing set has size at least three, then there is a complete EFX allocation for every finite inventory. The same conclusion holds for independent low prices $x_i\in[0,1/2]$ with each high price normalized to one. A deletion of a free chore counts.

**In particular**, if each pair of rows differs on at least two residual chores and the agents having at least one cheap chore cannot all be matched to distinct cheap chores, the theorem applies. Indeed, a Hall-deficient set of active rows must have size at least four. For $k\le3$, its $k$ distinct nonzero binary rows of length at most $k-1$ cannot have all pairwise distances at least two. For $k=3$ even allowing zero gives at most two such words. The union of this deficient set with all inactive agents has deficiency strictly larger than the number of inactive agents. Any maximizing set must therefore also contain a deficient set of active agents.

## Proof

For a common ratio at most two, use the partial-first-round picking proof in [the five-agent draft, Section 2](../../five_unrestricted/manuscript.tex) with six pickers. The argument depends only on a maximum excess of $r-1\le1$ across equally long pick sequences. Otherwise normalize the high price to one. The minimum insertion argument of the same section restores the set-aside chores by choosing five cheap agents and using the sixth as the possible terminal owner. It works also at zero price. First strip full sets of six uniformly expensive chores. Restoring one item per pile preserves EFX because they raise every pile equally in each view and deleting a new item is at least as helpful as deleting any old item. Neither the maximum deficiency nor the maximizing sets change.

Choose a maximizing $S$ of size $k\ge3$ and let $L$ be the remaining $l=6-k$ agents. Write $T=N(S)$, $t=|T|=k-d<k$ and call the chores outside $T$ the bulk. Two injections follow from maximality.

1. The $t$ items of $T$ can be assigned to distinct agents of $S$ who find them cheap. Otherwise some $Y\subseteq T$ is adjacent to fewer than $|Y|$ agents of $S$. Removing those agents from $S$ raises the deficiency.
2. All $l$ agents of $L$ can be assigned distinct cheap items in the bulk. Otherwise adjoining a deficient set of them to $S$ raises the deficiency.

If fewer than six bulk chores remain, the reduced inventory has at most ten items. Apply [Kobayashi, Mahara and Sakamoto, Theorem 3.1](https://arxiv.org/pdf/2305.04168#page=7) for at most twice as many additive chores as agents. Zero prices also follow by a limit from positive prices, since there are finitely many allocations and every literal EFX inequality is closed. If $l=0$, all bulk chores were uniformly expensive, so this small case already applies.

Otherwise reserve the $l$ matched bulk items. Whenever at least twelve bulk items remain, the unreserved items contain a **batch** of six allowing every agent to get one minimum item within the batch. Indeed only $l\le3$ agents can see any cheap item in this pool. With $u$ active agents, $\max(6,5+u)$ items suffice. Match all active agents and pad if possible. Otherwise discard the at most $a-1$ cheap neighbors of a Hall-deficient group of $a$ active agents temporarily. The remaining at least $6+u-a$ items with at most $u-a$ active agents suffice by induction. Restore the discarded items after selecting the batch. In our application $12-l\ge9$ suffices.

Peeling such batches leaves between six and eleven bulk chores $B$ still admitting the reserved matching. The certificates below give EFX for $B\cup T$ and impose the stronger inequality
$$
c_i(P_i)-x_i\le\min_j c_i(P_j)\qquad(i\in L).
$$
Restoring a batch preserves these stronger inequalities because the owner's own increment is a minimum in her view. Each agent of $S$ sees every added chore as expensive, so her EFX comparisons survive. This proves extension to arbitrary bulk multiplicities.

## Exact finite verification

Label $L$ by $0,\ldots,l-1$, the others by $l,\ldots,5$, and encode each item by the six-bit mask of its cheap agents. [The verifier](verify.py) rebuilds all $l=1,2,3$, sizes $6$ through $11$ and sorted multisets $B$ on $0,\ldots,2^l-1$ with fewer than six empty masks and a matching for $L$, then tests every $0\le t<6-l$.

* The [first table](bulk.txt) has one line per such key. An ordinary line gives the owner digits for sorted $B$ followed by $t$ **universally cheap placeholders** assigned to distinct members of $S$. Permute the members of $S$ to agree with injection 1 and substitute the actual items. This preserves the placeholder solution. Before substitution all members of $S$ have identical tier labels, and the endpoint tests hold for every profile of independent prices. After substitution each owner's own items retain their prices and a rival's items can only become more expensive.
* For each asterisk the [second table](residual.txt) gives every admissible multiset $T$ up to permutations of $S$, followed by the owner digits for $B$ then that multiset. The verifier enumerates all labelled multisets of $t$ masks of size at most four intersecting $S$ and admitting injection 1. It tests orbit coverage by expanding representatives under every permutation of $S$, fixing $L$ pointwise. Ordinary rows and asterisks prescribe a solution path, with no claim of necessity.

All owner digits and every single deletion comparison against the minimum pile, plus every required stronger bound, are checked at prices $(0,1)$ and $(1,2)$. Each comparison against a fixed rival is affine in that observer's normalized price. Thus these two integer checks prove the full independent price cube. The same assignment is used at both endpoints in this step. The small-inventory branch and final insertions may depend on prices.

| Table check | Count |
|---|---:|
| Bulk keys | 212,996 |
| Generic assignments | 212,946 |
| Markers | 50 |
| Actual assignments on residual keys | 91,791 |
| Labelled residual requests after expansion, counting each bulk key separately | 4,767,805 |

Run `python3 -B verify.py` from this directory. The [reference run](verified.log) ends in PASS. Only the two text tables and the verifier are required. To rediscover the assignments in a separate directory use `c++ -O3 -std=c++17 produce.cpp -o produce`, `python3 -B generate.py`, then verify the generated tables. Witness search is outside the proof.

**Limit.** A graph admitting a complete cheap matching, or with every positive maximum realized only by sets of size one or two, is outside this theorem. No unrestricted six-agent, priority or human-review claim is made.

# A hand criterion above twice as many chores as agents

This sufficient condition for any population uses the singleton exchange in [Kobayashi, Mahara and Sakamoto, Theorem 3.1 and Claim 3.2](https://arxiv.org/pdf/2305.04168#page=7). That theorem handles $m\le2n$ for general additive costs. Here we require explicit cheap edges and take $m=2n+s$, $1\le s\le n$.

Each agent has independent nonnegative low and high costs $\ell_i,h_i$ with $h_i\ge2\ell_i$. Fix $s$ agents $P$. Find a partial assignment of distinct chores along cheap edges such that

* each member of $P$ receives three items,
* every other agent receives one or two,
* every item cheap to anyone in $P$ is assigned.

**Then a complete EFX allocation exists.** The final allocation may depend on the prices. The existence conclusion also holds for common positive prices at any ratio, using the earlier picking argument through ratio two. Deletion of a free item counts.

For fixed $P$ these requirements are a flow problem. Give the source-to-item arcs capacity one and lower bound one exactly on the required items. Allow an item to send one unit to each low agent along a separate arc. Bound the agent-to-sink flows by the indicated intervals. Add a return arc from sink to source of capacity $m$ and find a feasible integral circulation. Thus testing this condition is polynomial for fixed $s$ by trying all $P$. Failure of the test leaves EFX undecided.

## Proof

Each agent holds back one of her assigned low items. Place the other two items of each member of $P$ in a pair for her. Each other agent with a second item starts with it as a singleton. Give the unassigned items in any order to the remaining agents, one each. There are exactly $n-s$ singleton piles. A low pair is EFX for its owner against every nonempty pile, and every singleton is EFX.

Process the singleton owners first, starting with those who received two items in the partial assignment. Give each such owner her held item on top of her current singleton. The singleton is low to her, so her new pair is EFX. These operations exhaust every original singleton cheap to a member of $P$, since all initially unassigned items are high to every member of $P$.

For the remaining agents outside $P$, take them one by one. Each still owns a singleton. Choose a minimum-cost pile in her view. Move her to it, adding her held cheap chore, and if necessary transfer her former singleton to the displaced owner. Deleting any one item from the enlarged pile leaves at most the previous minimum cost. The displaced owner accepts the singleton, and other comparisons are against an unchanged multiset of piles with one weak increase. Unprocessed agents outside $P$ still own singletons. No new singleton is created.

Finally process the members of $P$. Each still holds her original low pair or a singleton. In the former case the pair is a minimum. Any pile of length at least two costs at least $2\ell_i$, and any surviving singleton was initially unassigned and costs $h_i\ge2\ell_i$ to her. Add her held item to the pair. In the singleton case perform the same minimum-pile exchange as before. A displaced member of $P$ who has not yet acted receives a singleton. The invariant therefore persists and the final allocation is complete and EFX.

## Consequence at thirteen chores

Consider a six-agent common-pair failure with exactly thirteen remaining chores. By [the single-occurrence result](leaf/RESULT.md) and [earlier neighborhood theorem](../repair/manuscript.tex), every nonempty set of agents has strictly more cheap occurrences than members. For each agent $p$, the flow above with $P=\{p\}$ must fail.

In particular, if $p$ sees exactly three cheap chores then she belongs to a set $S$ with $|N(S)|=|S|+1$. Otherwise Hall's theorem would allow three copies of $p$ and one copy of every other agent to be matched simultaneously. Every set containing $p$ would have two extra neighbors and every set avoiding $p$ would satisfy the usual bound. The three matched chores of $p$ exhaust her low set and give the criterion. The tight-surplus conclusion applies only to degree three.

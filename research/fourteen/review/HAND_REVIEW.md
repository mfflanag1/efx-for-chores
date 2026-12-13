# Hand proofs for the failed mandatory-demand branch

12 December 2026 · Built-in Codex session paperfive

**Verdict.** All three hand arguments pass, including the proposed shorter filler count. Together with the [contraction reduction](../low/RESULT.md) and [local allocation lemma](../local/RESULT.md), they replace the three finite searches in that reduction. The constructions work for the same owners throughout the independent low-price intervals $[0,1/2]$ with high price one. The arguments below are independent of the [earlier computational audit](LOW_REVIEW.md).

## Separated neighborhoods

In [the color construction](../low/SEPARATED.md) with largest neighborhood at most seven, each chosen color has at most five leftover items and five eligible piles. Each unchosen color has at most four, as three colors of size at least five would require fifteen items. Any two or more colors have aggregate cut capacity ten. This verifies every integral flow cut. The initially reserved pairs belong to different colors, so neither triple is monochromatic. No observer sees an entirely cheap rival pile.

An eight-item color forces a five-agent group plus a singleton. Its five rows inherit the degree, row-count and repeated-row hypotheses from the original rows. At $k=5,s=3$ the local construction always uses the released configuration with twelve items, including four empty to the five. Giving the singleton one private and one uniformly high item leaves exactly those resources. Only one of the remaining items is cheap to the singleton. Conversely every local owner sees two high items in the singleton's pair. No preliminary cheap triple for the singleton is needed.

## One outsider

In [the one-outsider construction](../upper/ONE.md), $t\ge5-b$ accounts for all private items needed when $b\le3$, except at $b=3,t=2$. In that exception the singleton's third item is uniformly high. If the outsider cannot take an entirely cheap triple, every remaining item cheap to her lies in the singleton's triple and that triple includes a high item. Both private items are high to all block agents. The four remaining pairs can separate colors since no block supplies more than four items.

With at least four blocks, the two selected singletons can be chosen after the outsider's pair. In the zero-private case five singleton blocks with fewer than three touched by the outsider give at most seven distinct nonempty masks. Thus the outsider can take items from different blocks. The last three pairs can separate colors even after arbitrary triple fillers because each block had at most three items. The singleton owners used all their cheap items. The outsider has a cheap pair.

## Contracted groups

In [the contracted construction](../local/CONTRACT.md), the two reservations come from different contracted columns per owner, avoiding the other selected group's neighborhood. Every other group shares at most one column with the reserving group. Each block sees cheap occurrences in only its own virtual column. Hence an agent outside a chosen group sees a high occurrence in the reserved pair.

For $z\ge1$ the bounds on forbidden edges for $c=0$ are $13,12,12$ and for $c=1$ are $18,20$. With $c=2$, necessarily $D=4$ and every group and untouched block is a singleton. Two separate touched blocks give at most eighteen forbidden edges since at most one group meets both virtual columns. One double block gives at most thirteen edges when touched by one group. If touched by at least two groups, choose two such groups. Their common column is excluded from both reservations, leaving precisely its three expanded items for each chosen group's remaining neighborhood. Counting those three internal edges once and at most seven further edges from each remaining part gives seventeen. The available edges therefore contain $z$ disjoint pairs by the stated star-or-triangle argument, including after removing a first pair when $z=3$.

**Simpler filler count.** Choose any two groups subject to that last tie rule. A chosen group of size $b$ has at most $b+2+c$ items in its expanded neighborhood. Its two reservations reduce this bound to $b+c$. The other $D-1$ groups or untouched blocks each use an agent, disjoint from this group and the $c$ touched agents. Thus $b+c\le7-D$. Of the $6-z$ nonempty fillers still available after choosing the $z$ disjoint pairs, at least
$$
 (6-z)-(7-D)=D-1-z\ge2
$$
lie outside each chosen group's neighborhood. The two fillers can be distinct even when their option sets coincide. This works also when $z=0$ and for singleton groups. Ordering the groups by size is unnecessary. The remaining $4-z$ nonempty occurrences match the $4-z$ empty ones. All rival piles contain a high item and every deletion leaves cost at most $1+x$ in the owner's prices.

## SHA-256

```
3cb2ab3e5733db5252f861332b6965f7103b4f00000d7f5a10d8e79607019493  ../low/SEPARATED.md
20486befcdc91174bc3e3d3f7d9457375fa9ffa823836c53c05aa098c5567f20  ../upper/ONE.md
4f028e2323058686fe9313310ab238b2db4657eb8084cce7af81d9fe5257e47f  ../local/CONTRACT.md
1799f978afbbf070bd795722aac6acca08cddc6836cbedcae11b9872485f2735  ../low/RESULT.md
e7b1229f5aee941113ae6b13f13cd7961d9be762d9b330cb966537763c7f1b33  ../local/RESULT.md
```

# Six agents and twelve nonempty chores

**Proposition AD.** Suppose six agents divide seventeen chores, exactly twelve have nonempty masks and each mask has size at most four. Then $\lambda\ge4$ suffices for complete EFX.

By Theorem AC it remains to handle $\lambda=4$. Take $r\ge2$ by the picking rule. For each proper $Z$, subtraction on the complement gives
$$
                            M(Z)\le |Z|+2. \tag{6}
$$
We first seek one marked pile made entirely from nonempty chores. Each other pile receives one empty chore. The goal is one or two cheap base chores per agent, exactly five receiving two, and one extra chore per pile. If every agent misses at least one item on each rival pile, Section 3 applies.

In each matching argument below first cover one slot per eligible owner, then augment to at most two per owner. Removing up to three chores still permits the first slots since $f\ge4$. To cover all remaining items except at most $b$, it suffices that the number confined to each group of $q$ eligible owners is at most $2q+b$, including $q=0$. This is Hall with $b$ universal spare slots. Equivalently the ordinary maximum matching leaves at most $b$ items uncovered. Augmentations preserve the covered first slots.

## Two disjoint masks

Combine them as in Section 9. If an agent has three private chores, choose one of these and a nonempty chore she misses, which exists since there are disjoint masks. At most one agent has three private chores by (6). Internal counts cannot increase upon compression. The singleton counts are now at most two and all larger sets satisfy the two-slot bound by (6) or the total count. Thus all eleven items fit. Expand the combined item as before.

## Two masks with unique common observer

Suppose every two nonempty masks intersect and two meet in exactly the agent $p$. Reserve such a pair for $p$. We can choose the pair to leave at most one private item of $p$ and at most three items confined to each pair $\{p,i\}$.

If there is a private item of $p$, use it and another private item if available, or any other item otherwise. Every item meets $p$, and (6) suffices. Otherwise at most one pair $\{p,i\}$ can confine four items, since two such sets would confine eight on three agents. In such a pair all four have mask $\{p,i\}$. Indeed a private item of $i$ would force both original marks to meet $i$. Use one of the four together with a member of the original pair missing $i$.

Among the ten remaining items the number confined to $q$ eligible owners after ignoring $p$ is at most $2q+1$. For $q=0,1$ this is the reservation property. For $2\le q<5$ use (6) on $q+1$ agents, and for $q=5$ use the total. Match nine items and give the spare to $p$ with the marked pair.

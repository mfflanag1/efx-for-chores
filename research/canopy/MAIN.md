# A variable number of missing high chores

Let $n$ agents divide $m=2n+s$ labelled indivisible chores. Costs are additive and drawn from a common positive pair, normalized to $1,r$ with $r\ge1$. An agent *sees* her cheap chores. Keep the cheap and high labels at a tie. A chore's mask is the set of agents seeing it. An empty chore is high to everyone.

For a group $A$ let $N(A)$ be the union of its cheap sets. For the population $V$ write
$$
 f(A)=|N(A)|-|A|,\quad \lambda=\min_{A\ne\varnothing} f(A),
 \qquad |N(V)|=n+s+j.
$$
There are $n-j$ empty chores. A complete EFX allocation partitions all chores into piles $X_i$ satisfying $c_i(X_i\setminus\{z\})\le c_i(X_l)$ for each $i\ne l$ and each $z\in X_i$.

**Theorem AG.** Suppose
$$
                5\le s\le n,\qquad \lambda\ge s-1,\qquad 0\le j\le s-2 .
$$
There is a complete EFX allocation for every $r\ge1$. For rational costs and explicit chores the construction takes polynomial time. All cost rows may differ.

When $m=3n$, the inventory condition allows between two and $n$ empty chores, inclusive. With six agents and seventeen chores the theorem covers twelve through fourteen visible chores at minimum surplus four. The result extends the earlier two-inventory argument to unbounded $j$. It leaves lower surpluses and larger visible inventories open here.

## Two ways to use surplus

A graph on owners records simultaneous cheap demands. One extra edge accounts for the drop from $s$ to $s-1$. If even a small starting graph is unavailable, the visible items outside a minimizing group separate into families. We combine chores from distinct families, or send a private chore around a cycle of groups. The proof includes the small-inventory arguments adapted from the preceding note. No finite census is a hypothesis.

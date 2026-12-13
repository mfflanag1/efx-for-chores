# One extra nonempty chore without a root

It remains to handle $j=1$, $t\ge2$, with no root. If two nonempty chores have disjoint masks, combine them into one temporary item seen by the union of the masks. Every group loses at most one neighbor. Give one slot per agent with $t$ increments spread evenly, including owners in two different blocks. Groups needing all $t$ increments were not tight, so Hall holds. Expand the temporary item and add one empty chore to every other pile. The expanded pile contains a cheap base of its assigned size and an item high to its owner. No agent sees the entire pile. Section 3 applies.

Assume henceforth that any two nonempty masks intersect. Each nonempty chore meets at least two blocks. Indeed a chore confined to one block would be disjoint from a nonempty chore missed by that block. Thus there are at least three blocks, since a block misses at least one nonempty chore.

## Choosing the agent who takes two empty chores

Choose one representative $x_B$ from each block $B$. For some $B$ there are two agents $u,v$ in different outside blocks such that
$$
 f(A)\ge t+2\qquad(\{u,v\}\subseteq A\subseteq V\setminus\{x_B\}). \tag{5}
$$
Suppose otherwise. For each $B$, apply Section 5 with $W=V\setminus\{x_B\}$ and all outside blocks designated. Every two lie together in a low group by failure of (5). No low group in $W$ can meet them all, since absorbing them adds all nonempty chores to the neighborhood, giving surplus at least $t+2$. Hence a chore meeting two outside blocks meets every outside block.

Take a chore missed by $B$. It therefore meets all blocks except $B$. With at least four blocks, omit a different block instead. The chore still meets at least two designated blocks yet misses $B$, a contradiction. With three blocks the two designated blocks already cannot lie together in a low group in $W$. This proves (5).

## Preserving two high items

Give $x_B$ two empty chores. For the remaining $k-1$ agents we have the counts of Section 3 with two distinguished owners $u,v$ and $t$ increments. There is room since $t-2h\le k-3$ by (1) and $h\ge2$. A group containing both meets Hall by (5). A group missing either one needs at most $t$ slots above its first slots, since the omitted owner takes at least two of the $t+2$ extra slots.

In the exchange case require each distinguished pile to contain a chore outside $N(B)$, as justified in Section 10. This ensures that the owner of the two empty chores, who leaves $r$, sees each initial distinguished pile at cost at least $r$. The other price cases already have distinguished lengths greater than $r$. Each ordinary pile starts with an empty chore, and the two empty chores cost $2r$ to everyone. The exchange rule therefore applies even if this owner is displaced.

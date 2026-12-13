# Thirteen chores for six agents

12 December 2026 · Local theorem following [Residues and Robust Matchings](../sevenplus/manuscript.tex)

**Theorem.** Six additive agents with a common positive cost pair admit complete EFX if at most thirteen chores remain after deferring those cheap for at least five agents. Consequently a failure in the unrestricted problem must have at least fourteen remaining chores, also after the reductions below. The argument gives existence alone.

A chore's mask is the set of agents who find it cheap. All sets of chores below count occurrences, including repeated copies. Write $N(S)$ for all occurrences whose masks meet the agent set $S$.

## Inputs and reduction

Normalize the costs to $1,r$ with $r\ge1$. Use the [earlier reductions](../six_agents/close/RESULT.md) for $r\le2$, deferred chores and row merges. A merge is allowed if the cheaper row of a group of $a$ agents differs from another row only by being cheaper on at most $a$ occurrences. Each step lifts EFX from the new problem to the old one. Defer and merge until neither applies. The number of chores can only decrease. At most twelve chores are covered by [Kobayashi, Mahara and Sakamoto, Theorem 3.1](https://arxiv.org/pdf/2305.04168#page=7).

Suppose a failure remains. By the [matching supplement](../repair/manuscript.tex), [single-occurrence argument](../sevenplus/leaf/RESULT.md) and the four-row result linked above, we may assume

* $r>2$, thirteen occurrences, at least eight distinct nonempty masks and at least five distinct rows,
* $|N(S)|\ge |S|+1$ for every nonempty set $S$.

We use the [held-item criterion](../sevenplus/HOLD.md) only for one designated agent. In particular, the following argument beyond these inputs is by hand. The multiplicity theorems for nonzero remainders are unnecessary.

## What failure of the test implies

Call an inclusion-maximal nonempty set $B$ with $|N(B)|=|B|+1$ a block. Distinct blocks are disjoint. Indeed the submodular function $|N(S)|-|S|$ has value at least one on every nonempty set, so intersecting minimizers of value one have union of value one. Even their neighborhoods are disjoint. For disjoint blocks sharing an occurrence, the union would again have surplus at most one. Write $L$ for the union of the blocks, $H$ for its complement and $k=|L|$. An occurrence outside $N(L)$ may be high for everyone.

We claim that every nonempty $S\subseteq H$ has
$$
|N(S)\setminus N(L)|\ \ge\ 2|S|+2. \tag{1}
$$

Fix $p\in H$. Give $p$ three slots accepting only her cheap items. Give each other agent a mandatory cheap slot and a second slot accepting her own cheap items or any item high to $p$. A perfect matching would give the held-item criterion by dropping any high items in second slots. Thus some subset of slots violates Hall's condition.

With no second slots present, a set of slots on agents $A$ has at most $|A|$ slots if $p$ is absent and at most $|A|+2$ otherwise. In the latter case $A$ has surplus at least two since $p$ lies outside the blocks. Neither case violates Hall. With a second slot present, inclusion of any slot of $p$ would give all thirteen neighbors. Therefore the violating set uses only agents $A$ other than $p$ and includes a second slot. Its neighborhood is exactly $N(A)$ together with the items high to $p$, and has size at most $2|A|-1$. For $T$ the complement of $A$ there are at least
$$
13-(2|A|-1)=2|T|+2
$$
occurrences cheap to $p$ whose masks lie entirely in $T$.

We can shrink $T$ to $T\cap H$. For a block $B$ meeting $T$, at most $|B\cap T|+1$ of the counted occurrences meet $B$. If the whole block lies in $T$ this is its neighborhood size. Otherwise subtract the at least $|B\setminus T|+1$ neighbors of the rest of the block from $|B|+1$. Thus the loss is at most $2|B\cap T|$ for each touched block. This gives a set $T_p\subseteq H$ containing $p$ and at least $2|T_p|+2$ occurrences cheap to $p$ with masks contained in $T_p$.

To prove (1), start with an empty union. Repeatedly select $p\in S$ outside the union and adjoin $T_p$ until $S$ is covered. Each selected group of occurrences is disjoint from those previously counted because each new occurrence contains the new agent in its mask. The sum of the sizes of the selected sets is at least $|S|$. This proves (1).

In particular $L$ is nonempty, since fourteen occurrences would be needed for $H$ of size six. By Hall, using only items outside $N(L)$ we can give all of $H$ cheap pairs, and if $H$ is nonempty we can instead give any one of them a cheap triple and all others cheap pairs. Even deleting one specified item first is allowed. These statements follow by making the indicated number of copies of each agent in (1).

## Allocations

Every cheap pair is EFX against nonempty piles. A cheap triple is EFX against piles of size at least two, and against a singleton high to its owner. The deletion cost from any pair is at most $r$. Consequently an arbitrary pair is safe for an agent who sees a high item in every rival pile.

We will pair items for agents of $L$ by keeping items of each $N(B)$ apart. In a list of $2t$ items, this is possible whenever no block supplies more than $t$ of them. List each block's items consecutively, with all other items unrestricted, and pair positions $i,i+t$ for $1\le i\le t$. No such pair is all cheap for any agent of $L$. Any pile assigned to $H$ consists entirely of items high to all of $L$.

**Several blocks and nonempty $H$.** Give $H$ cheap pairs and one cheap triple. Each block has at most $k-1$ members and therefore supplies at most $k$ items to the remaining $2k$. Pair these as above for $L$. This gives EFX.

**An agent $p$ of degree two.** Such an agent lies in a block, since her own singleton set has surplus one. Give $H$ cheap pairs. Of the $2k+1$ remaining items, give $p$ both her cheap items and one more. Her block has at most $k-1$ items left after taking her two. If another block supplies $k$ items, take the third from there. Such a block has $k-1$ members, leaving only $p$ outside it in $L$. Otherwise take any item outside the block neighborhood of $p$, which contains at most $k+1$ of the $2k+1$ items. This choice ensures that the triple contains a high item for every other agent of $L$. Those in her block see the third item as high, and those in other blocks see her first two as high.

Every block now supplies at most $k-1$ items. Pair for the other $k-1$ agents of $L$ as above. Every rival pair costs $2r$ to $p$, so deleting any item from her triple suffices. This gives EFX.

**Block sizes when all degrees are at least three.** Every block has size at least two. If $H$ is empty, a single block would give at most seven nonempty masks. A block of two agents would give just one mask on its three items since both agents see all three as cheap and the other blocks have disjoint neighborhoods. The remaining four agents in blocks of size at least two contribute at most six more masks. This also contradicts the eight-mask bound. Hence in this case the split is $3+3$. If $H$ is nonempty only a single block needs consideration. It has size at most four, since a block of size five supplies just six occurrences with at most one nonempty mask outside its neighborhood.

**A block of size three or four.** Within this block there is an inclusion-maximal cheap row that occurs only once. Indeed, if a maximal row is repeated, it has multiplicity two since at least five rows are distinct. No other row in the block can be properly contained in it. Such a row would have at least three cheap items while the repeated row has at most five, making a directed merge possible. Thus another maximal row exists and occurs only once.

Choose such a maximal row of multiplicity one, belonging to $p$. For each other member of the block select one item cheap to $p$ and high to that member. There are at most three choices. Pad their union with further cheap items of $p$ to make a triple. Every other agent of $L$ sees a high item in the triple. Give $H$ cheap pairs. Among the remaining $2(k-1)$ items her block supplies at most $k-2$, and the only possible other block is of size three in the split $3+3$, supplying four. The pairing rule applies and gives EFX.

**A single block of size two.** Both its members see the same three cheap items. Among the ten occurrences outside its neighborhood, some item is high to a member $p$ of $H$. Otherwise all ten have the same mask $H$, giving at most four nonempty masks overall. Give this item as a singleton to one block member and the three cheap items to the other. By (1) the nine remaining items can be assigned as a cheap triple to $p$ and cheap pairs to the other three agents of $H$. The singleton is high to both triple owners. This is EFX and completes the proof. $\square$


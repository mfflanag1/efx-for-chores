# Reading a failed matching

For a graph $G$ let $o(G)$ count odd components and let $\nu(G)$ be maximum matching size. We use the [Tutte-Berge formula, Theorem 2.1 of Goemans's notes](https://math.mit.edu/~goemans/18433S15/matching-nonbip-notes.pdf)
$$
 |V(G)|-2\nu(G)=\max_S\{o(G-S)-|S|\}.
$$
When matching fails, fix a maximizing set with deficiency $\Delta\ge2$.

If some copies of an owner remain, restore any deleted copies of that owner. With a surviving adjacent item, all such neighbors are in one component and each restoration can lose at most one odd component. Without adjacent items, an internal edge or isolated vertex gives the same bound. Thus we can assume only whole owners are deleted. Write $T$ for them, $h=|T|$, and $D$ for the deleted items, $d=|D|$.

All dummies must be deleted. Indeed, if one survives with any items, it joins all those items and adjacent owners into one component. Owners $U$ with no surviving neighbor contribute one odd component each. For $U\ne\varnothing$ we have $d\ge |U|+t$. For $U=\varnothing$ at most one odd component remains. Neither allows deficiency two. With every item deleted the surviving owners and dummies together contribute at most $n+j-s$ odd components, again insufficient.

## The remaining components

Let $I$ count surviving items seen only by $T$, so $I\le3h$. Set these isolated vertices aside. In the remaining incidence graph use one vertex per surviving owner. Include isolated owners as separate components. Each component has owner set $A_i$, item set $B_i$, and integer excess $e_i=|B_i|-|A_i|$. Consequently
$$
 \sum_i e_i=t+1+j+h-d-I . \tag{1}
$$
An ordinary component contributes $e_i\bmod 2$ to the odd count, even for an isolated owner. If the surviving mark lies in a component with items, its contribution is flipped. An isolated mark contributes four instead of one. Call this correction $\mu$, zero when no mark survives. Write $a=1$ if the mark is deleted and zero otherwise.

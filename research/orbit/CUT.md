# The components of a failed matching

When $n=s$ the $3n$ visible items fit three slots each by (C), so suppose $n>s$. We first give the failure analysis assuming at most two private items per owner. Section 11 justifies the reduction. Set $t=s-2\ge3$.

Use the [Tutte-Berge formula](https://math.mit.edu/~goemans/18433S15/matching-nonbip-notes.pdf), which equates the number of unmatched vertices in a maximum matching to the maximum of $o(G-S)-|S|$, where $o$ counts odd connected components. Choose a maximizing deletion set. The graph has even order, so the deficiency $\Delta$ is at least two.

As in AH, if some copies of an owner survive, restore any deleted copies of that owner. Each restoration loses at most one odd component, since all surviving neighbors among items are connected via a surviving copy. Without surviving neighbors the internal edge gives the same bound. Thus owners are deleted whole. Let $T$ be these owners, $h=|T|$, and let $D$ be the deleted items, $d=|D|$.

All dummies are deleted. Otherwise, surviving items form one component together with all their neighbors. The owners $U$ having no surviving item contribute one odd component apiece, and $d\ge |U|+t$ when $U$ is nonempty. This cannot give deficiency two. If no items survive, the surviving owners and dummies contribute at most $n+j-s$ odd components, also insufficient.

## Two counts

There are $I\le3h$ surviving isolated items seen only within $T$. No item of $D$ is confined to $T$, since restoring it would increase deficiency. In the remaining incidence graph let $(A_i,B_i)$ be the owner and item sets of each component, including isolated owners. Put $e_i=|B_i|-|A_i|$. Each contributes $e_i\bmod 2$ odd components, even for an isolated owner. Hence
$$
 \sum_i e_i=s+j+h-d-I,\qquad
 \Delta=I+\sum_i(e_i\bmod2)-3h-d-j+s.\tag{1}
$$
We apply the next two sections to these equalities. If $h=2,I=6$, Section 11 directly removes this tight pair.

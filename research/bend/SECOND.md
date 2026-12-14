# Checking by saturated sets

The standard-library program `second.py` grows the small multisets one item at a time. It orders owners by private count and total incidence, minimizing the sorted word over permutations within each tie. These quantities are intrinsic, so the result depends only on the orbit. Adding every small mask to one representative suffices since the relabelling also permutes the set of possible additions. Again there are 3,293 orbits.

**Saturation.** Guess the family $H$ of all four-sets confining eight visible items. Close under intersections and unions whenever the union is proper. Every set obtained is saturated by (3) and supermodularity. Reject any new four-set outside $H$. This leaves 7,739 families before testing the actual items.

For each small multiset $x$ write $m(Z)$ for its internal counts and $K=15-|x|$. The following necessary conditions suffice.

* All sets of size at most two in the closure must already be saturated. A saturated triple must gain exactly $6-m(Z)$ copies of its mask.
* Every triple $W$ outside all members of $H$ satisfying $m(U)\le |U|$ for every nonempty $U\subseteq W$ in $x$ must gain at least $4-m(W)$ copies of its exact mask. Let $c$ be the sum of these requirements. They cost at least $c$ new items outside $H$. Combine these requirements with the preceding ones by maximum, and reject any resulting excess in counts, length or disjoint pairs.
* Each $Z\in H$ needs $8-m(Z)$ additions inside it. Adding that many copies of $Z$ itself to $x$ must avoid the forbidden disjoint pairs. Enlarging the actual new masks to $Z$ could only destroy disjointness.
* The cost $c$ plus each such deficit cannot exceed $K$. For two distinct members add both deficits to $c$. Only masks of size at least three are still available. If their intersection is a triple $D$, subtract at most $6-m(D)$ for double counting. Otherwise subtract nothing. This lower bound cannot exceed $K$.

Only four small multisets survive up to permutation. In increasing order, the private counts of the five outer owners are all zero, a single one, two ones, or a single two. Each multiset has two center items and exactly two items per outer owner as in Section 11. This proves the lemma independently of the weighted search.

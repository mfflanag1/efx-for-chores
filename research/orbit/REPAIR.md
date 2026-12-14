# Repair by changing one reservation

Let $Z$ be a shortage from Section 7, so $z=2-F_0$ and $M'(Z)=2z+1$. Restore the reservation from a single supplier $C$ disjoint from $Z$. Such a supplier exists since $J\ge4$, with at least three single suppliers even in the double case. Replace it by a pool item confined to $Z$.

Choose this item preserving one stock item per original single supplier and three per double supplier. Each has that much left, since a double supplier has size at least two by (C) and excess at least three. Protect the stated number per class. Only classes meeting $Z$ can protect items confined there, at most four protected items for a pair and one for a singleton. The choice exists.

## Why one change suffices

First slots still fit as $g\ge t-2\ge1$ before the change. Consider a set $W$ gaining an internal item. It cannot contain $Z$ and must meet $C$. Set $a=|W\setminus Z|\ge1$ and $c=|W\cap Z|$. Before the change $M'(W\cap Z)\le2c$ by the singleton bound when $z=2$. If $W\cup Z$ is proper, counting confined items gives
$$
 M'(W)\le M'(W\cup Z)-M'(Z)+M'(W\cap Z)
 \le a+2c+\epsilon,
$$
where $\epsilon$ is the extra unit in (3), possible only for $a+z\ge4$, hence $a\ge2$. Adding one still gives at most $2|W|$.

If $W\cup Z=K$, the owners missing from $W$ form a nonempty subset of $Z$. For a pair shortage each member saw at least three of the five items, and together they retain four. For a singleton shortage the owner retains two. Thus after the change the complement of $W$ has surplus at least one, sufficient since $k>b$ and $|K\setminus W|\le2$. Sets containing $Z$ lose the shortage by one when equal to $Z$. For a second shortage of the same size disjoint from or overlapping $Z$, the same union estimate applies with $a\ge1$ even if it gains nothing. This proves the two-slot bound everywhere.

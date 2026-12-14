# Counting the components

Use a normalized maximizing set for the ordinary graph or the graph with two fours. Write $T,D$ for deleted owners and items and $h,d$ for their sizes. There are $I=M(T)\le3h$ isolated items. Indeed no item confined to $T$ was deleted, as restoring it would increase the deficiency. For the remaining incidence components write $A_i,B_i$ for owners and items and $e_i=|B_i|-|A_i|$. Count each isolated owner separately.

Let $\eta=0$ in the ordinary graph. For two marks subtract one per deleted mark, add three per isolated surviving mark, and for an item component with exactly one mark add one for even excess and subtract one for odd excess. Counting the copies gives
$$
 \sum e_i=2\tau+c+h-d-I,\qquad
 \Delta=I+\sum(e_i\bmod2)+\eta-3h-d. \tag{2}
$$
For an isolated ordinary owner one copy is odd and the other two form an edge.

**At least $\tau$ deleted items.** Write
$$
 N=\sum\max(0,-e_i),\quad \alpha=d-\tau-N,\quad
 F=\sum\lfloor |e_i|/2\rfloor.
$$
The union of the negative components, if nonempty, has surplus at most $d-N$. Thus $\alpha\ge0$. Substituting $\sum e_i+2N-2F$ for the parity sum gives
$$
 \Delta=c+\eta-2(h+\alpha+F),\qquad
 \sum_{e_i>0}e_i=\tau+c+h-I-\alpha. \tag{3}
$$

**Fewer deletions.** Let $p=\tau-d>0$. No owner is isolated. Each nonempty subset in a component sees at least its size plus $p$ items of its stock $B_i$. At least $d+2+3h-I$ components contribute odd components, even ignoring the extra cost of a deleted mark. Bounding the sum below using $e_i\ge p$ gives
$$
 d(p-1)+(p-1)(3h-I)\le c-2h. \tag{4}
$$
Hence $h\le1$. If $p\ge2$ then $h=0$ since a single deleted owner has $I\le2$.

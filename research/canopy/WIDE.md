# Mandatory matching when increments outnumber owners

In the equality case of Section 13 we have $j=l=3$, $b=2$, $q=3a$. If $A\cup B$ is proper then (1) forces its size to be at most two, excluded by the removal of six internal items. If the union is full, (1) on $A$ gives $a\le2$. But $n\ge4$ since $s>n$ and $s+3\le2n$, so $a=2$ and the same removal applies.

## The first two layers

Test $a$ owners with both slots and $b$ more with only second slots, and put $g=n-a-b$. With $a=0$, each agent sees at least $s-j$ ordinary items since she sees at most one original per pair. This suffices unless $b>s-j$, forcing $g\le1$. Then at least $n+s-j-3g$ ordinary items are available. This is at least $b$ since $s-j\ge2$.

For $a>0$, let $q$ ordinary and $l$ temporary items be missing. The former are confined to $g$ owners and all originals of missing items are confined to $g+b$ owners. By (1)
$$
 q\le 3g,\qquad q+2l\le g+b+4.
$$
We need $q+l\le n+s-2a-b$, so it suffices to show $q+l\le2g+b+1$.

* For $g\ge3$ the second bound suffices.
* For $g=2$ it suffices whenever $l\ge1$. Otherwise $q\le6$, with equality possible only for $j=3$, excluded by the six-item removal.
* For $g=1$ the second bound suffices if $l\ge2$. With $l\le1$ use $q\le3$ if $b\ge1$. For $b=0$ all originals lie on one owner, so $l=0$ by disjointness.
* For $g=0$ we have $q=0$. No union mask is a singleton, and for $b\ge2$ we have $l\le3\le b+1$.

This proves the matching claim for any available $j\le3$ pairs in the wide case. Section 12 now completes $j=3$.

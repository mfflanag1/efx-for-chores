# Growing the graph

At $p<j$ consider every fresh $x\notin P$. Let $B_x$ be the largest equality set of (2) containing $x$, or the empty set if none exists. Intersecting equality sets have equality on their union and intersection. If any edge has both ends outside $B_x$, subdivide it at $x$. No equality set contains a new edge. A set containing both new edges also contained the old edge, so it loses only one unit. Integrality proves (2).

If all subdivisions fail, the distinct $B_x$ are disjoint, nonempty and each meets every edge. There are at most two. For a single such $B$, its complement $R$ is nonempty since $D(V)>s-1$ and consists of selected vertices. Counting degrees gives
$$
 M(R)= 3|R|+|R\cap\{u,v\}|+j-p-e(R).
$$
The three-slot cap forces an edge inside $R$, a contradiction.

**Two sides.** The two sets $B,C$ cover $V$, since all selected owners are incident to edges and every edge runs between the sets. Thus $f(B)=f(C)=s-1$. Any group meeting both sides has $D(A)\ge D(V)$, by successively absorbing both equality sets using submodularity. The same holds for $f$. When $j-p\ge2$, add two fresh owners, one per side, with two edges joining them. Every group counting these edges had at least two slack units.

At $p=j-1$ each side has degree sum $j$ and at least one fresh owner. For $j=2q$ each side thus has room for $q$ distinguished owners. Choose these and prioritize one on each side. For $j=2q+1$ each side has room for $q+1$. When $q\ge2$, choose $q$ on one side and $q+1$ on the other, prioritizing two on the smaller selection. Each side takes at least $j+1$ extra slots, hence at most $s-1$ since the total is $s+j$. Groups meeting both sides use $f(A)\ge f(V)$. Thus Hall holds.

At $j=3$, each side has its size plus four items missed by the other. Three disjoint pairs from opposite sides suffice by Sections 10 and 12 to 14 after the local removals. The algorithm tests for this matching before starting the graph.

# Low groups and agents outside tight sets

We use the following terms locally. A **block** is a maximal nonempty set of surplus $s-1$. A **line** is a maximal set of surplus at most $s$. A **plane** is a maximal set of surplus at most $s+1$. Maximality is by inclusion. When an agent is excluded, take maximal sets only in the indicated universe. These names specify families of groups, with no geometric assumptions.

Blocks are disjoint by submodularity. Adjoining any outside agents to a block strictly increases surplus. For two distinct blocks $C,D$,
$$
 |N(C)\cap N(D)|\le s-2,\qquad
 |N(A)\setminus N(C)|\ge |A|+1\quad(\varnothing\ne A\subseteq V\setminus C). \tag{3}
$$
Any group meeting a block may absorb the block without increasing surplus. More generally the slack in submodularity is exactly
$$
 f(A)+f(B)-f(A\cap B)-f(A\cup B)
      =|(N(A)\cap N(B))\setminus N(A\cap B)|. \tag{4}
$$

## Finding two distinguished owners

For $j=2$, if some two agents occur together only in groups of surplus at least $s+2$, use $p=2$ of Section 4 on them directly. Groups containing both have enough slots. Those missing one need at most $s-1$ above their first slots since the omitted owner takes at least three extras, even at $h=2$. Assume from now on that every two agents share a plane.

For $j=1$, choose a member $x$ of a block $H$. We seek two agents $u,v$ outside $H$ such that
$$
          f(A)\ge s+2\qquad(\{u,v\}\subseteq A\subseteq V\setminus\{x\}). \tag{5}
$$
Section 19 will verify their allocation. There are at least two outside agents since $H$ misses a visible item and every mask has size at least two. Suppose this search fails for every such $x$. Thus every two outside agents lie together in some plane in $V\setminus\{x\}$.

## A common reduction

For $j=2$ work on $V$ and consider every agent. For $j=1$ work on $V\setminus\{x\}$ and consider agents outside $H$. We claim each considered agent is in a block. Suppose $u$ is not. At least two distinct planes contain $u$. Otherwise one covers all considered agents by the pair property. For $j=2$ this would give a plane of surplus $s+2$. For $j=1$ every item with a nonempty mask meets the outside of $H$, since $H$ misses some such item and all masks intersect pairwise. A plane covering the outside would thus see every nonempty item while missing $x$, again impossible.

# Growing cycles from a good pair

Let $t,j\ge2$ and suppose there is a good pair. Start with the two opposite directed edges on its members. We maintain a set $P$ of selected agents with one incoming and one outgoing edge each, and no other vertices incident to the edges. The invariant is
$$
            F(A)= f(A)-e(A)\ge t\qquad(\varnothing\ne A\subseteq V). \tag{4}
$$
A good pair gives (4) initially. As in (2), intersecting equality sets have equality on their intersection and union. Aim for $p=|P|=\min(j,t)$.

**Subdivide an edge.** While $p<\min(j,t)$, consider each fresh $x$ outside $P$. Let $B_x$ be the largest equality set in (4) containing $x$, or the empty set if there is none. If some edge $(u,w)$ has both endpoints outside $B_x$, replace it by $(u,x),(x,w)$ and select $x$. No equality set contains either new edge, and on any set counting both, the old edge was also counted. Thus (4) persists.

**Classify a stall.** Suppose subdivision fails for every fresh $x$. All the $B_x$ are nonempty and each meets every edge. Distinct such sets are disjoint, so there are at most two. If there is just one $B$, the nonempty complement $R=V\setminus B$ consists entirely of selected agents, since $F(V)>t$. By the degree count and equality at $B$,
$$
 M(R)=|R|+j-e(B)=3|R|+(j-p)-e(R).
$$
The first cap in (1) forces an edge inside $R$, a contradiction.

Thus there are two sets $B,C$. Every edge runs between them. They cover all vertices, since the unselected agents are covered by definition and the selected agents all have edges. Consequently $p$ is even with $p/2$ selected on each side, and $f(B)=f(C)=t$. This implies $j\le t$ by submodularity. Any group meeting both sides has $F(A)\ge F(V)$ by successively absorbing the two equality sets in (4).

If $j-p\ge2$, add two fresh agents on opposite sides linked by opposite edges. They exist by the definition of the two sets. A group counting both edges had slack at least two, so (4) holds. This does not overshoot as $j\le t$. If $j-p=1$, use Section 8.

**Reaching the target.** Each edge contributes at most one plus its internal indicator to the endpoint count. Thus $2|A\cap P|\le p+e(A)$. By (4) we can demand one cheap chore per owner, two further chores on every member of $P$ and $t-p$ further slots anywhere. For $j\le t$ these include the demands of Section 3. For $j>t$ they yield $t$ triples and singles, as needed for the completion in Section 4.

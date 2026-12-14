# Finding and using a full pair

At most one visible item has mask size at most two. If two such masks intersect, choose separate disjoint partners. If they are disjoint, each must have exactly one partner outside the two and it must be the same item $x$. Thus both masks are mixed pairs, say $\{i,u\},\{k,v\}$ with $i,k$ high. At least four items are jointly missed by $i,k$. Apart from $x$, each contains both $u,v$, or it gives a new partner. Since $u$ sees at most $d-1\le3$ further items, exactly four are jointly missed, including $x$. These four must be confined to a triple, as in Section 15. It includes $u,v$ and $x$ misses both, so $x$ is a singleton mask. It has enough partners to form a second pair alongside the original two items, a contradiction.

## The incidence bound

At $p\le3$ the total number of incidences is at most $9p+d(6-p)$ since each high owner misses at least $d+1$. Even at $p=3$ this falls short of $1+3(L-1)$.

For $p\ge4$ an item with at least three observers including $b$ low ones misses at most $\min(3,p-3+b)$ high owners. Count pairs of high owners missed, using $\sum b\le d(6-p)$.

* At $p=4$ each such item contributes at most $3b/2$. Including one small item gives at most $6+3d\le18$, short of $24$.
* At $p=5$ it contributes at most $1+2b$. The total is at most $10+(L-1)+2d\le31$, short of $40$.
* At $p=6$ use Section 8, giving at most $49$ against $60$.

## Demands

A full high pair therefore exists. Each member has rank at least $d$ by Section 14, and at $d=3$ one has rank at least four by the submodularity argument in Section 7. This handles $h\ge3$. At $h=2$ both take fours. At $d=4$ any two inactive owners can take the extras since a group containing one active and both extras has surplus at least five. At $d=3$ at most one active has rank three. The union of all surplus-three groups through her still has surplus three by submodularity, hence size at most two. Place the extra outside it on an inactive owner. These are all Hall tests, proving AP.

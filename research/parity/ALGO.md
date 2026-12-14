# Side quotas and polynomial construction

For both separated cases it suffices to check that the interval
$$
 [\max(0,s-b,u-b,s-v),\ \min(a,s,u,a+s-v)]
$$
is nonempty. We have $s,j\le n=a+b$ and $u,v\le n$. The latter is immediate except possibly when $j=s=n$. But then the total stock is $3n$, so both sides saturate their three-slot caps. Both excesses are even, contrary to the two odd components required in Section 8. Also $s-1\le u,v\le s+1$, and $a,b\ge1$.

Each lower entry is now at most each upper entry. In particular $s-b\le a+s-v$ uses $v\le n$, $u-b\le a$ uses $u\le n$, and $u-b\le a+s-v$ uses $u+v=s+j\le s+n$. Thus one can choose an integer $x$. Since each side has surplus at least $t$, all first slots fit. The proper internal bounds of Section 11 ensure that augmenting on the first side reaches at least $\min(2a,a+u)$ slots, and likewise on the second. This finishes the upper inventory lemma and Theorem AH.

## Extracting the obstruction

For a graph $G$ write $\delta(G)=|V(G)|-2\nu(G)$. Compute a maximum matching. If the empty set does not attain the formula in Section 6, some nonempty maximizing set exists. Deleting any vertex of that set raises $\delta$ by one, by testing the remaining set and observing that a single deletion decreases matching size by at most one. Find such a vertex by trying all vertices with polynomial maximum matching. Repeat until the empty set attains the formula. The vertices deleted together form a maximizing set of the original graph.

The internal maximizations reduce by complementation to minimizing $|N(A)|-c|A|$. Take source arcs of capacity $c$ to owners, large arcs to their visible items and unit arcs from items to the sink. The source-side owners minimize the objective up to a constant. Scaling finite capacities by $n+1$ and increasing owner rewards by one selects a largest minimizer. This also gives the restrictions of Section 9 at $c=1$. All remaining matching and transfer steps take polynomial time.

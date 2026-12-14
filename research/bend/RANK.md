# Which long piles fit

For a nonempty group $P$ define $\rho(P)=\min_{A\supseteq P}f(A)$. Call $P$ full if $\rho(P)=s+j$. Equivalently no $Z\subseteq V\setminus P$ confines more items than its size. This follows by taking complements.

At $j=1$ a full singleton suffices. Groups containing it can afford all $s+1$ extras above first slots, and the others need only $e\le s-2$.

## Two active owners

At $j=2$ a full pair suffices. When $s=5$, at least one member has rank at least four. Otherwise groups of surplus three through the two owners have union of surplus at most six by submodularity and nonnegative surplus of the intersection, contradicting fullness. At $s=6$ both have rank at least four.

For $h\ge3$ the demands are lengths five and four at $s=5$, putting the five on the higher rank, or two fives at $s=6$. Hall follows immediately. At $h=2$ give both length four. There are one or two further extras respectively. Only groups of surplus exactly $s-2$ containing one active owner and all further extras can be short.

The maximal groups of surplus $s-2$ are disjoint, since intersecting ones have union of the same surplus. None contains both active owners. Each has size at most $n-4$ by (3) on its complement. At $s=5$ at most one contains an active owner, so place the extra outside it. At $s=6$ choose two distinct inactive owners, avoiding placing both inside any such group meeting the active pair. If two groups meet the pair and both have inactive members, take one in each. Otherwise avoid the sole restrictive group with at least one choice. This proves Hall.

## Three active owners

This case has $s=n=6$. The demand is three fours and three singles for every $h\ge2$. For an active triple $P$ the exact Hall condition by complementation is
$$
        M(Z)\le |Z|+3|Z\cap P|\qquad (Z\subseteq V). \tag{4}
$$
Sections 12 and 13 certify a finite lemma for this case.

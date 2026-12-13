# Completing the allocation once cheap demands fit

Work in the core of Section 2. A cheap slot for an owner accepts any chore she sees. We specify the number of slots, then use Hall's theorem on the copies of the owners. With unrestricted cheap slots this only requires that each group has at least as many neighbors as its total demand.

**Balanced bases.** For $j=0$ assign the $k+t$ nonempty chores cheaply with lengths differing by at most one. The demands are one per owner and $t$ further slots, feasible since $f\ge t$ on nonempty groups. Each length is at most three by (1). Add an empty chore to each pile.

We use the same final comparison whenever we can give everyone a cheap base of length $b$ or $b+1$, $b\in\{1,2\}$, and one additional item per pile such that every agent misses some item on every rival pile. If $t=2k$, take all bases of length three. Every rival costs at least $r+b$ and each own deletion leaves at most $r+b\le2r$.

**Singleton exchange.** In a partial EFX allocation give each waiting agent a singleton and reserve one distinct cheap item for her. In turn she takes a minimum pile in her view, trading her singleton for it if needed, and adds her reserved item. Her worst deletion leaves the old minimum, at most $r$. A displaced owner leaves zero. Everybody else faces the same rival piles up to permutation and one increase. Other waiting agents keep singletons.

## Distinguished owners for $1\le j\le t$

Select $j$ distinguished agents. Prescribe one cheap slot per owner, a second on each distinguished owner and $t$ further increments. Put $e=\max(0,t-hj)$. Give one increment to $e$ distinct ordinary agents and balance the remaining increments among the distinguished owners. There is room by (1). Each distinguished owner gets at least one increment. The demands consume all nonempty items. Assuming they fit, finish as follows.

* If $t\le(h-1)j$, the distinguished piles differ in length by at most one and leave at most $1+\lceil t/j\rceil\le r$. Reserve each ordinary owner's cheap chore and start her with an empty singleton. This is EFX. Finish by singleton exchange.
* If $(h-1)j<t\le hj$, the distinguished lengths are $h+1$ or $h+2$. Each ordinary owner gets one cheap and one empty chore. She leaves $r$ and sees every distinguished pile at cost at least $h+1$. Distinguished owners pass by balance since each ordinary pile costs at least $r+1$.
* If $t>hj$, all distinguished piles have length $h+2$. Give each ordinary owner one empty chore in addition to her cheap slots. Every pile costs at least $r+1$ and every deletion leaves at most $r+1$.

Only the first case can end with singletons.

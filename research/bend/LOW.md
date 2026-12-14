# One less unit of surplus

**Theorem AP.** Suppose $n=6$, $s=5,6$ and $j=2$. Assume only the proper group cap (3). Then the conclusion (1) holds with a polynomial construction.

Write $d=s-2$ and $L=d+10$. The cap says exactly
$$
               |N(A)|\ge 2|A|+d-2\quad(A\ne\varnothing).
$$
Thus $\lambda\ge d-1$, with equality possible only on a singleton. Call owners seeing exactly $d$ items low and the others high. As before take $r\ge2$. Two disjoint-mask pairs suffice by Section 6. First slots fit since $\lambda\ge2$, and in the only possible total shortage at $L=14$ the additional owners would see at most two items. Assume henceforth there are no such pairs.

## Few high owners

When $d=4$ and at most two are high, choose two owners including every high one. Match three cheap items to each chosen owner and two to each other owner, by the displayed inequality. Append empties to the four pairs. Each unchosen owner sees at most two items outside her own pile. Thus each rival costs at least $r+2$ and she leaves at most $r+1$. Chosen owners leave two.

When $d=3$ there must be a high owner. Otherwise the eighteen incidences on thirteen items give at least eight singleton masks, easily yielding two disjoint pairs. Suppose there is just one high owner $c$. Any visible item she misses has at least two disjoint partners. Its $t$ low observers see at most $1+2t\le11$ items in all. Two such missed items would give two separate pairs. If disjoint, one has at most two observers and hence at least eight partners, so the partners can still be chosen outside both. Thus $c$ misses at most one.

**A protected pair.** At least eleven items meet the five low owners by (3). Their fifteen incidences leave at least seven items meeting just one low owner. Some low owner $w$ can take two such items. Match two cheap items to each of the other four low owners, unaffected by that reservation. If $c$ misses an unmatched visible item, replace one item of a low observer by it. If this observer must be $w$, the replacement meets her alone. In either case the three remaining visible items are cheap to $c$. Append empties to the four pairs other than $w$'s. Each of these four owners sees at most one item outside her pile and neither item at $w$, so she passes. The others leave at most two.

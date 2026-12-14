# The strengthened five-agent problem

For AK let $L=11+l$ be the visible count. There are $5-l$ empty items. Surplus four implies $-2\le l\le3$ and
$$
           M(Z)\le |Z|+l+2\qquad(Z\subsetneq V). \tag{5}
$$
Assume $r\ge2$ throughout. This restriction matters because at equal prices some four-item pile must leave at least three.

**A final round.** For $l\le0$ set aside five empty items, to be appended one per pile at the end. Use the following cheap demands before the final round.
$$
\begin{array}{c|c|c}
 l&\text{demands}&\text{empty items left before the round}\\\hline
 -2&3,2,2,1,1&2\\
 -1&3,2,2,2,1&1\\
 0&3,2,2,2,2&0
\end{array}
$$
At $l=-2$ there are only four extras above first slots, so Hall holds by surplus. At $l=-1$ choose the single owner with at most one private item. Two owners cannot each have two private items by (5). Only a group containing all four nonsingle owners could need more than four extras, and it sees enough by the choice of single. At zero, (5) gives the three-slot cap and any four owners see at least eight items. Smaller nonempty sets also have twice their size in neighbors. Match two slots per owner and augment to all visible items.

Replace the cheap singles by empty items and use singleton exchange. Before exchange deletions leave at most two against piles costing at least two. Afterwards all deletions cost at most $r$. The final round preserves all comparisons, since the new item is as expensive as any old item and all piles rise equally. Thus deletions cost at most $2r$ and all piles have length at least two.

## Positive indices

For $l=1,2,3$ the next step removes small groups with many internal items. When that is impossible, Sections 13 to 15 use mixed piles, long cheap piles or one of four finite exceptions.

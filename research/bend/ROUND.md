# A final round of empty items

For $T=\varnothing$ take $a=w=d=0$, $l=j\le0$. Otherwise use Section 3 with $a\le3,l\le0$. Write $b=s+l$. The $k$ remaining owners have $k+b$ visible items and $k-l-d$ empty ones. Their surplus is unchanged on every group. Each proper set of size $z$ confines at most $z+2+l$ residual visible items by (2).

**No surplus empty items.** Suppose $-l-d=0$. Match all visible items on cheap slots with base lengths differing by at most one. For $b\le k$ use one or two slots. First slots fit by surplus. The upper bound follows for $z\ge2$ by the preceding estimate. Singletons are safe for $l<0$ or $T=\varnothing$. Otherwise $l=0$ and $w=j+a>2a$. With $b\le k$ and $a>0$ this requires $a=1,j=2,w=3$, since $j=3$ requires $n=s=6$. Use the failed enlargement.

For $b>k$ match two or three slots. Each proper group has size at most $s-2$, so the lower bound holds by surplus. The upper bound holds by $z+2\le3z$ and $b\le2k$. Append one empty item to each pile. With shortest base length $q$ each deletion leaves at most $q+r\le2r$, and rivals cost at least $q+r$.

## When empty items remain

Put $c=-l-d>0$. For $T$ empty, $k-b\ge c$. Otherwise $l=-2,d=1,c=1$. If $k-b\ge c$ match one or two as above. Choose $c$ singles. In all other cases $k\le s-2$ and $k\ge3$. Use lengths $3,2,1$ or $3,3,1$ at $k=3$ for $s=5,6$ respectively, and $3,2,2,1$ at $k=4,s=6$. Surplus covers all $b=s-2$ extras. Choose the single.

Replace the chosen singles with the $c$ extra empty items. Exchange as in Section 5 and append the final round. All returned pairs or triples leave at most two against piles of size at least two and cost at least $2r$ to the residual owners.

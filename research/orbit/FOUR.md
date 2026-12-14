# Four remaining owners and one missing empty item

At $l=1$ necessarily $a=2,j=6,M(T)=7$. Start by giving internal pairs to $T$. The remaining four owners have $5+s$ visible items, three empty items and surplus at least $s-2$. A proper set of size $z$ confines at most $\min(3z,z+3)$ visible items.

**Universal observer.** Suppose one owner sees every visible item. Put $H=\lfloor r\rfloor$ and $e=\max(0,s-H)$. If $e\le3$, give that owner $2+s-e$ cheap items and the others one cheap item each plus a second on $e$ distinct owners. This fits by surplus on sets of the latter owners. Give each of them an empty item, except when $s\le H-1$, when we replace their cheap singles by empty items and use singleton exchange. These are the long pile rules of AG Section 4. In the direct case the long pile leaves at most $r+1$, the short piles cost at least $r+1$, and the long pile costs at least $r+1$ to them. In the exchange case the initial long pile leaves at most $r$.

If $e>3$ then $s=6$ and $2\le r<3$. Give one owner of $T$ a third internal item. On the remaining four owners match cheap demands $4,4,2,1$ with the universal owner first. Without her at most four extras are needed. Add an empty item to each of the last two piles. All deletions cost at most $r+1$ and all piles cost at least $r+1$. Both returning owners face piles of size at least two.

## Disjoint masks

If two visible masks are disjoint, compress that pair into its union. The resulting $4+s$ items fit two or three slots per owner, with the union allowed only at first slots. For item-side Hall, ordinary items reaching $a$ owners number at most $3a$. A shortage involving the union would need saturation and no additional owner, contradicting the original cap with both originals counted.

For the first two slots test $a$ owners with both and $b$ more with second slots only. With $a=0$ each sees at least three ordinary items and all four together see all ordinary items. Otherwise put $g=4-a-b$. Missing ordinary items number $q\le\min(3g,g+3)$. If the union also misses these slots put $w=1$, else $w=0$. Then $q+2w\le g+b+3$ by the original bound, so $q+w\le2g+b+1$ for $g\ge2$. At $g=1$ use $q\le3$ and $w=0$ if $b=0$. At $g=0$ use $q=0$. This proves Hall. Expand the union and add empty items to all other piles.

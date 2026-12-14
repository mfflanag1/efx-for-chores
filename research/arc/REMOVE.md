# Small groups and the two allocation rules

For $l>0$ test, in order, a singleton confining at least four items, a pair confining at least six, and a triple confining at least eight. Let $T$ be the first successful group and $a=|T|$. By (5),
$$
       l_0=l+a-M(T)\in[-2,0],\qquad d=\min(a,-l_0).
$$
Give $d$ members cheap triples and the rest cheap pairs. These demands fit. For $a=2$ each member sees at least three internal items. For $a=3$ each member sees at least $8-5=3$ and each pair at least $8-3=5$. To give two members triples, choose those two with at least six neighbors. Such a pair exists since otherwise every member has three private items, exceeding eight in total.

On $k=5-a$ owners the index is $l_0+d$ and the increment is $6-d$. Surplus stays at least four. If the index is zero, match two or three cheap slots per owner and append an empty item to each. Indeed the visible count is $k+6-d$, between $2k$ and $3k$ in the listed cases. Every proper group sees twice its size and confines at most its size plus $2-d$ items, enough for both Hall tests. If the index is negative, $k=4,d=1,l_0=-2$. Match $3,2,2,1$ on the eight visible items by surplus. Use one empty item for singleton exchange and the last four as a final round. All residual piles have length at least two. Returning piles leave at most two and cost at least $2r$.

## When no group was removed

All proper internal counts are bounded by both (5) and $2|Z|+1$. We will use two sufficient rules.

* Mixed piles have size three or four. Each has at most one item high to its owner and at least one item high to each rival. Thus deletions leave at most $r+2$ against piles costing at least $r+2$.
* Long cheap piles use $l$ distinguished owners and one empty item for each other owner. Section 14 gives the exact demands, including the exchange step for large prices.

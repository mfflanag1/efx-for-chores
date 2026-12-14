# Two ways to use the visible items

Assume (2), (3) and $j>0$. If all piles have length two or three, each with at most one high item for its owner and at least one high item in every rival's view, each deletion leaves at most $r+1$ against rivals worth at least $r+1$. This is the mixed completion.

**Disjoint pairs.** Suppose $j$ pairs use distinct items and the two masks within each pair are disjoint. Replace each pair by one temporary item seen by the union. Match the resulting $n+s$ items cheaply with one or two slots per owner. Only first slots accept temporary items. First slots fit since surplus drops by at most $j\le s-2$.

For item-side Hall let $q$ ordinary items reach $a$ owners and $u$ temporary items reach $b$ additional owners. A shortage requires $q+u>2a+b$, hence $a<n$. By (3), $q\le2a$, so $u>b$. The $q+2u$ originals then exceed $2(a+b)$, implying $a+b=n$. Here $b>0$ and $q+2u\ge2n+2$. If these counts fit, $n=s=6,j=2$ or $3$, with at most one other visible item. Each additional owner sees at most $u+1\le4$ visible items, too few. Expand each pair and append empty items on all other piles. The mixed completion applies.

## Long cheap piles

Let $h=\lfloor r\rfloor$. Choose $j$ active owners. Give everyone one cheap slot and each active one more. Allocate $s$ further slots, with $e=\max(0,s-hj)$ going to distinct inactive owners and the rest balanced among active owners. Assuming the demands fit, finish as follows.

* If $s\le(h-1)j$, replace inactive singles with empty items. The balanced long piles leave at most $1+\lceil s/j\rceil\le r$. Apply singleton exchange.
* Otherwise append an empty item per inactive pile. When $e=0$, long lengths are $h+1$ or $h+2$, so inactive owners leave $r$ safely. For $e>0$ the long length is $h+2$ and inactive owners leave at most $r+1$. In both cases the long piles pass by balance and the minimum cost $r+1$ of inactive piles.

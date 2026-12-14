# Removing an overloaded group

Choose a smallest proper group $T$ with $M(T)>2|T|$. If none exists, for $j\le0$ go directly to Section 4 with $T$ empty and for $j>0$ go to Section 6. Let $a=|T|$, $k=n-a$, $w=M(T)$. Then $a\le j+1$ and
$$
           -2\le l=j+a-w\le j-a-1 .
$$
If $a=1$, $w=3$ and $j\ge2$, enlarge $T$ to a pair confining $j+4$ items if possible. Recompute $a,k,w,l$ after enlargement. Here $l=-2$. If $a=4$ use Section 5.

**Internal demands.** Inside a smallest group each nonempty subset of size $z$ touches at least $2z+1$ internal items. Subtract the count confined to its complement in $T$. Thus for $l\le0$ give every member a cheap internal pair, and
$$
                       d=\min(-l,a,w-2a)
$$
of them a third item. To see this, first fill two slots per owner, then augment up to three. Every proper subset confines at most twice its size. Only the total can limit the matching. In the enlargement case give both owners triples. The original owner has three private items, the second sees all $w-3\ge3$ others, and those six slots fit.

## The only positive index

If $l>0$ then $n=s=6,j=3,a=1,w=3,l=1$. Give this owner her three private items. The remaining five owners have fifteen chores, twelve visible, surplus at least four and increment five. Apply the AG core lemma with index two. No singleton confines four by the failed enlargement. For proper sets of size $z\ge2$ the residual internal count is at most $z+3\le3z$ by subtraction in (2). The full cap and room inequality hold.

In this range the AG constructions end with piles of size at least two or singletons containing empty items. In particular its small group removal at index two leads to a final round, and the other possible singletons arise in singleton exchange. No item became empty here. The restored triple leaves two safely and costs $3r$ to the others.

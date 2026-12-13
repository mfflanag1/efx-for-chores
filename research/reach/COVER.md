# The last two transfer cases

Let $e=2$ or $3$, so $a=4$. Continue with four internal pairs and the spare $b$.

**A pair of outside chores seen by at most one owner in $T$ in total.** Call these items $x,y$. If there is such an observer $v$, order them so that she sees $x$. Otherwise choose any $v$ in $T$. Append $x$ to her pair and an empty item to each other pair. Match all remaining outside items cheaply in $R$ with lengths one or two. There are three or four items for two owners, or six for three. Proper groups of size $z$ see at least $z+s-4$ remaining items, enough for these lengths. Append $b$ to the pile containing $y$ and an empty item to each other pile in $R$.

Every owner leaves at most $r+1$. Every rival pile costs at least $r+1$ except possibly in the view of $v$, who then sees $x$ and leaves two. In particular the pile with $b$ has $y$ and the pile of $v$ has $x$.

## When no such pair exists

By the bipartite matching and vertex cover theorem there is a cover of at most $e-1$ vertices. With at most one owner in the cover, at least two items outside the cover would be seen in $T$ only by that owner, if any. Therefore $e=3$ and the cover consists of two owners $v,w$. There are five outside items and $k=2$. Each of $v,w$ misses at most one of the five, as two misses would give the preceding case.

Each member of $R$ also misses at most one. Choose $g$ in $R$ who either sees all five or whose missed item is seen in $T$. This is possible because at most one item is missed by both $v,w$, and it is seen in $R$. Match two items to $v,w$ including the one missed by $g$ if necessary. They each see at least four. Append the matched items to their pairs and empties to the other two pairs. Give $g$ the remaining three visible items and one empty. The last owner receives $b$ and the last empty.

Owner $g$ leaves $r+2\le2r$ against piles costing at least $2r$. The last owner leaves $r$. Owners $v,w$ leave two. The other two in $T$ leave $r+1$ and miss at least one item on every rival pile, as needed.

# How many singletons can survive

Now let $l_0>0$, $u\ge2$. This requires $s\ge7$. Assume
$$
                 (\lceil r\rceil-2)(s-5)\le n+1 . \tag{5}
$$
Give every member of $T$ an internal cheap triple. The residual parameters are $k=n-a$, $b=s-a$, $l=l_0+a=b-2-u$, so $2\le l\le b-4$ and $6\le b\le k$. If $a\ge2$, apply AC with increment $b$. Its two caps hold by Section 13 and $M'(Z)\le |Z|+l_0+2\le|Z|+l$ on proper sets. If $a=1$, use AG at surplus $b-1$.

Only singleton exchange can leave a singleton. Indeed the other completions use mixed piles of length at least two or direct long piles with an empty item on each ordinary pile. In AG Section 13 the small local removals here lead to index zero, since no owner has three private items. The exchange starts with $p=l$ long piles, except in AG Section 22 with $l=2$, $p=3$ and one omitted owner receiving two empties. There are $k-p$ waiting owners, one fewer in that exception.

## Counting transfers, including repeated transfers

Favor keeping one's singleton at a tie. Each departure from a singleton for a different pile must take a pile costing less than $r$, necessarily consisting of visible items only. Its length increases by one. An initial long pile of length $d$ can therefore receive at most $\max(0,\lceil r\rceil-d)$ such transfers in its entire history. All final singletons are residual empty items and their number is at most the total number of transfers. Since the initial lengths are balanced and sum to $2p+b$, this bound is
$$
                \max(0,(\lceil r\rceil-2)p-b).
$$

For $p=l$ and $r>2$ the expression inside the maximum is at most $(\lceil r\rceil-2)(s-5)-(s-1)$, using $a\ge1,u\ge2$. At $r=2$ the bound is zero. For the exception $a=1,p=3$, the same estimate holds if $s\ge8$. At $s=7$ there are only $k-4=n-5$ waiters.

Thus there are at most $n-s+2$ singletons. Permute the residual empty items so each singleton is globally empty. All residual costs stay unchanged and returning owners leave two safely. Their triples cost $3r$ to the rest.

# Matching under the proper group cap

Assume $M(Z)\le2|Z|$ for proper groups and $j=1,2$. We give two general constructions. At six agents and $j=2$ the cap alone suffices by Theorem AP in Sections 14 to 16 of *Chore EFX at six and seven agents*. That hand argument uses the matching rules here and a separate count on owners seeing more than the minimum.

**Disjoint pairs.** Suppose $j$ pairs use distinct items and the two masks in each pair are disjoint. Replace each pair by one temporary item seen by the union of its masks. Match the resulting $n+s$ items cheaply to one or two slots per owner, restricting temporary items to first slots. Mandatory first slots fit since the loss of surplus is at most $j\le s-3$.

For item Hall suppose $q$ ordinary items reach $a$ owners and $u$ temporary ones reach $b$ additional owners. A shortage requires $q+u>2a+b$, so $a<n$. Then $q\le2a$, $u>b$ and $q+2u>2(a+b)$. Thus $a+b=n$ and $b>0$, giving $q+2u\ge2n+2$. This requires $s=n,j=2$ and all visible items. The $b$ additional owners each see at most two, fewer than $s-2$.

Expand the pairs and append one empty item per remaining owner. All lengths are two or three. Each owner has at most one high item and misses at least one on every rival pile. This proves (1).

## Long piles at bounded prices

Write $p=\lceil r\rceil$ and suppose $jp\le s+j-4$. Choose $j$ active owners, requiring $p+1$ cheap items each and one cheap item for every other owner. At $j=1$ the mandatory slots fit since $p\le s-3$. At $j=2$, choose a pair contained in no group of surplus exactly $s-3$. Maximal such groups are disjoint by submodularity of $f$ and none is the whole population. A group with one active owner can afford $p$ extras, and one containing both can afford $2p\le s-2$.

# An agent outside all tight groups

A nonempty group is tight if $f(A)=t$. A root is an agent in no tight group. Throughout this section suppose there is a root $a$ and $j>0$. For a list of directed edges write $e(A)$ for the number with both endpoints in $A$. We maintain
$$
 F(A)= f(A)-\mathbf 1_{\{a\in A\}}-e(A)\ge t \qquad(A\ne\varnothing). \tag{2}
$$
Neighborhood size is submodular, the root term is modular and each internal edge indicator is supermodular. Thus $F$ is submodular. Two intersecting sets attaining equality have union and intersection also attaining equality.

Start with $P=\{a\}$, tip $v=a$ and no edges. Maintain distinct tails $P\setminus\{a\}$ and distinct heads $P\setminus\{v\}$. Grow to $p=\min(t,j-1)$ edges. At any earlier count $l$ there is a fresh vertex outside $P$ and the full set has slack $\sigma=j-1-l>0$ in (2). Let $B$ be the largest equality set containing $v$, or the empty set if there is none.

If a fresh $x$ is outside $B$, add $(x,v)$. No equality set loses slack. Otherwise $R=V\setminus B$ consists of selected heads, and is nonempty. Counting crossing edges by $e_\times$ gives
$$
 \mathbf 1_{\{a\in R\}}+2e(R)+e_\times=2|R|,\qquad
 M(R)=|R|+j-\mathbf 1_{\{a\in B\}}-e(B)=3|R|+\sigma-e(R).
$$
Hence (1) supplies an internal edge $(u,w)$ of $R$. Replace it by $(u,v),(x,w)$ for a fresh $x$ in $B$. Neither new edge lies in an equality set, since none can cross $B$. Any set counting both new edges also counted the old one, so the net increase is at most one. Integrality proves (2). In either move add $x$ to $P$ as the new tip.

**Slots.** The endpoint count gives
$$
 |P\cap A|+|(P\setminus\{v\})\cap A|
 \le\mathbf 1_{\{a\in A\}}+e(A)+p.
$$
By (2), assign one cheap chore per owner, another on $P$, one more on $P\setminus\{v\}$ and $t-p$ further slots anywhere. When $j\le t$ the demands in Section 3 qualify since each distinguished owner gets an increment. When $j>t$ we have $t$ triples, one pair and singles.

## Filling unused slots when $j>t$

The same completion works with $t$ triples and only singles elsewhere. Augment up to three cheap slots per agent to cover all nonempty items. The first cap in (1) is Hall on the item side, and augmentations preserve matched slots. While more than $t$ triples remain, start from all triple owners and follow held chores to agents seeing them. If no single is reached, the reached group $Z$ holds at least $2|Z|+t+1$ internal items, contradicting (1). Transfer along a shortest path to a single. This replaces one triple and one single by two pairs. Stop at $t$ triples, $j-t$ pairs and $k-j$ singles. Reserve the singles and put empty singletons in their place. Every cheap pile leaves at most two. Finish by singleton exchange.

# Reducing internal concentrations

Take $j\ge0$. If the maximum of $M(T)-2|T|$ exceeds $s$, take a smallest maximizer and put $c=2$. Otherwise if the maximum of $M(T)-3|T|$ is positive take a smallest maximizer and put $c=3$. Neither strict test can select $V$. If neither succeeds take $T=\varnothing$ and $c=3$.

Let $a=|T|$, $k=n-a$ and $l_0=j+a-M(T)$. The complement sees $k+s+l_0$ items, so $l_0\ge-1$. By comparing with $T\setminus A$, each nonempty $A\subseteq T$ touches at least $c|A|+1$ internal chores. Give every member a cheap internal pair and $d$ distinct owners a third item, where
$$
 d=\begin{cases}
 1&l_0=-1,\\
 0&l_0=0,\\
 \max(0,\lceil(s-k-(H-1)l_0)/H\rceil)&l_0>0.
 \end{cases}
$$
Residual internal counts are $M(T\cup Z)-M(T)\le c|Z|$. Thus at $c=2$ we have $s+l_0\le k$ and $d\le1$. At $c=3$, $s+l_0\le2k$, $d\le a$ and the failed first test gives the additional bound $2|Z|+s-a$. Hall therefore supplies the removed piles. On the complement $b=s-d$, $l=l_0+d$ and the remaining $2k+b$ chores include $k+b+l$ visible ones. This implies $l\le k$. The room condition of Section 2 follows from the ceiling.

**If $d>0$**, surplus is at least $b$ and both AC caps hold. For $l_0>0$, $s-k>(H-1)l_0$, so $H\le k$ and $b-(H-1)l>k-H\ge0$ with $l\ge2$. Otherwise $l=0$. AC gives no singletons, protecting the returning triples.

**If $d=0$**, when $l\le s-2$ use the repaired AG core lemma (in particular, when $l=1$ and residual surplus satisfies $\lambda\ge s$, either AC applies directly since $M'(Z)\le |Z|+1\le 2|Z|+s$ for proper $Z$ and $k+s+1\le 2k+s$ for the full set, or the three-case $j=1$ construction of repaired AG §15 applies across all price regimes). Otherwise $s+l\le2k$ implies $k\ge s$. Apply the new lemma below. Returning pairs need only nonempty piles. Each restored pile costs at least $2r$ to remaining agents.

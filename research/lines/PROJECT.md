# Removing groups with excess internal chores

For a set $Z$ let $M(Z)$ count nonempty masks contained in $Z$, with multiplicity. Thus $M(Z)=|N([n])|-|N([n]\setminus Z)|$. We first specify the smaller problem.

**Core lemma.** On $k$ agents $V$ and $2k+t$ chores assume $t\ge1$, $f(A)\ge t$ for all nonempty $A$, and
$$
\begin{aligned}
 |N(V)|&=k+t+j,\qquad 0\le j\le k,\qquad t-hj\le k-j\ \text{if }j>0,\\
 M(Z)&\le3|Z|,\qquad M(Z)\le2|Z|+t \quad (Z\subseteq V).
\end{aligned}\tag{1}
$$
Then EFX exists with nonempty piles and all own deletions costing at most $2r$. If $f(A)>t$ on every nonempty group and $t>(h-1)j$, every pile can have size at least two. Here $t$ may exceed $k$.

## Reduction to the lemma

In the original instance maximize $M(T)-2|T|$. If the maximum exceeds $s$, take a maximizer and put $c=2$. Otherwise maximize $M(T)-3|T|$. If positive, take a maximizer with $c=3$. In all other cases use $T=\varnothing$. The full set cannot pass either strict test. Put $V=[n]\setminus T$, $k=|V|$ and $|N(V)|=k+s+j_0$, where $j_0\ge0$.

Comparison with $T\setminus A$ shows each $A\subseteq T$ touches at least $c|A|$ items internal to $T$. Hall gives up to $c$ cheap internal chores apiece. On $V$, the internal count after restricting the masks is $M'(Z)=M(T\cup Z)-M(T)$, unchanged by removing chores internal to $T$. If $c=2$, then $M'(Z)\le2|Z|$, so $s+j_0\le k$. For $c=3$, we have $M'(Z)\le3|Z|$ and the failed first test gives $M'(Z)\le2|Z|+s-|T|$.

Give everyone in $T$ a cheap pair and $d$ distinct such owners a cheap third. Take $d=0$ if $j_0=0$. Otherwise set
$$
 d=\max\left(0,\left\lceil\frac{s-k-(h-1)j_0}{h}\right\rceil\right).
$$
Put $t=s-d$ and $j=j_0+d$. Positive $d$ requires $c=3$ and $d\le s-k\le|T|$. Thus $t\ge1$ and the two caps hold, also when $T$ is empty. The $2k+t$ remaining chores include $k+t+j$ nonempty ones. Thus $j\le k$ and the ceiling gives (1). No member of $V$ loses a cheap chore.

If $d>0$ then $s+j_0\le2k$ and $s-k>(h-1)j_0$, so $h\le k$. The ceiling also gives $t-(h-1)j>k-h\ge0$. Surplus on $V$ is at least $s>t$, so the lemma supplies piles of length at least two. This protects returning triples. Returning pairs need only nonempty piles. All restored piles cost at least $2r$ to every member of $V$.

# Reduction to a problem with three slots per owner

For $r<2$ the first $s$ agents pick once, followed by two rounds of all agents in order, each choosing a cheapest remaining item. Among owners with equal counts the earlier one wins termwise. The later owner compares all but her last pick to the next picks of the earlier one. The excess is at most $r-1\le1$. The two full rounds give the same bound for a short owner against a long one. A long owner can delete her first pick, a cheapest one, and compare termwise against a short owner.

Henceforth $h=\lfloor r\rfloor\ge2$. Define $M(Z)$ to count nonempty masks contained in $Z$, with multiplicity. We use the following assertion, reusing $n,s,j$ locally.

**Core lemma.** Assume $m=2n+s$, $\lambda\ge s-1$, $M(Z)\le3|Z|$ for all $Z$, and
$$
  0\le j\le\min(n,s-2),\qquad s\ge5,\qquad s-(h-1)j\le n\ \text{if }j>0.
$$
Then EFX exists with nonempty piles and all deletions costing at most $2r$. We allow $s>n$. If $s>n$, $\lambda\ge s$ and $s>(h-1)j$, the output has no singletons. We also allow $s=4$ at $j=0$ or at $j=2$ with $\lambda\ge s$ and $n\ge s$.

## Removing internal piles

In the theorem maximize $M(T)-3|T|$. If the maximum is zero apply the lemma directly. Otherwise take a maximizer $T$ of size $a$ and put $k=n-a$. The full population cannot be chosen. Comparison with $T\setminus A$ shows that $A\subseteq T$ touches at least $3|A|$ internal items. Thus any demands up to three per owner in $T$ fit by Hall's theorem. Put
$$
 j_0=j+a-M(T),\qquad -1\le j_0\le j-2a-1 .
$$
The lower bound follows from the surplus on the complement. After restricting to that complement the internal count is $M(T\cup Z)-M(T)\le3|Z|$. Its visible stock is $k+s+j_0$, so $s+j_0\le2k$.

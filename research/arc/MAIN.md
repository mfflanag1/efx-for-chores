# Two extensions at the surplus boundary

There are $n$ agents and $m=2n+s$ labelled chores. Costs are additive from a common pair $1,r$ with $r\ge1$. The cheap label is retained at a tie. A group $A$ sees the union $N(A)$ of its members' cheap items. Let $V$ be the population. Write
$$
 f(A)=|N(A)|-|A|,\quad \lambda=\min_{A\ne\varnothing} f(A),\qquad
 |N(V)|=n+s+j .
$$
Items in $N(V)$ are visible, the other $n-j$ are empty. Let $M(Z)$ count visible items whose observers all belong to $Z$. A complete allocation partitions all chores into piles $X_i$. We prove EFX with an additional bound on deletion costs, namely
$$
 c_i(X_i\setminus\{z\})\le\min(c_l^{\,i},2r)
 \quad(i\ne l,\ z\in X_i),\qquad c_l^{\,i}=c_i(X_l). \tag{1}
$$

**Theorem AJ.** Suppose $5\le s\le n$, $j=s-1$, $\lambda\ge s-2$ and $M(Z)\le3|Z|$ for every $Z\subseteq V$. There is an allocation satisfying (1) for every $r\ge1$. It can be found in polynomial time for explicit items and rational costs.

**Theorem AK.** For five agents and sixteen items, suppose $\lambda\ge4$ and at least two items are empty. There is an allocation satisfying (1) for every $r\ge2$.

**Six-agent corollary.** At seventeen chores it suffices that at least fifteen are visible and $\lambda\ge3$. At eighteen it suffices that at least seventeen are visible and $\lambda\ge4$. No other group cap is required. Both conclusions hold for every $r\ge1$.

AJ is a hand argument extending the ordinary matching range of AI by one visible item. The main difficulty is that every choice of owner for a four-item pile can fail. We show that in the difficult case two possible transfers per triple are enough to join all triples in a group. AK uses a finite classification. Section 16 gives the corollary, including the dependence on previous results.

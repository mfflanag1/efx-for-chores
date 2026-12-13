# A surplus theorem for low visible counts

There are $n\ge6$ owners and $m=2n+s$ labelled indivisible chores, with $5\le s\le n$. Each owner's costs are additive and take values in a common pair $1,r$ with $r\ge1$. An owner sees the items labelled cheap to her, retaining the labels at a tie. A mask lists the observers of a chore. Visible chores have nonempty masks. The others will be called empty.

For the population $V$, let $N(A)$ denote the union seen by $A$ and $M(Z)$ count visible items whose observers all belong to $Z$. Write
$$
 f(A)=|N(A)|-|A|,\qquad \lambda=\min_{A\ne\varnothing}f(A),
 \qquad L=|N(V)|=n+s+j .
$$

**Theorem AQ.** Assume $\lambda\ge s-3$. There is a complete EFX allocation with
$$
 c_i(X_i\setminus\{z\})\le\min\{c_i(X_h),2r\}
 \qquad(i\ne h,\ z\in X_i) \tag{1}
$$
whenever one of the following holds.

* $j\le0$.
* $j=1$ and $n\le7$, or $j=2$ and $n=6$.
* $j\in\{1,2\}$ and some proper group $Z$ has $M(Z)>2|Z|$.
* $j\in\{1,2\}$ and either $r\le2$ or $j\lceil r\rceil\le s+j-4$.

The construction takes polynomial time for explicit items and rational prices. There is no restriction on the number of different rows. In particular, six agents are covered at seventeen chores with $L\le13$ and $\lambda\ge2$, or eighteen chores with $L\le14$ and $\lambda\ge3$. The proof uses no finite classification. The earlier hand proof AP is included in the archive.

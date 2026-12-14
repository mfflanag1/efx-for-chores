# The surplus criterion

There are $n$ owners and $m=2n+s$ labelled indivisible chores. Costs are additive, with each entry either $1$ or $r$, where $r\ge1$ is common. An owner sees her cheap items. Keep the labels at a tie. A mask lists the observers of an item. A visible item has a nonempty mask. An empty item has cost $r$ to everyone.

For a group $A$ of owners let $N(A)$ be the union of their cheap sets. For the population $V$, write
$$
 f(A)=|N(A)|-|A|,\quad \lambda=\min_{A\ne\varnothing} f(A),
 \qquad L=|N(V)|=n+s+j .
$$
There are $n-j$ empty items. The quantity $M(Z)$ counts visible items with mask contained in $Z$.

**Theorem AO.** Suppose $s\in\{5,6\}$ and $\lambda\ge s-2$. A complete EFX allocation exists in either case below.

* There are six owners, with no restriction on the visible count.
* There are seven owners and either $j\le2$ or $j=s-2$.

The piles form a partition and satisfy the stronger conclusion
$$
 c_i(X_i\setminus\{z\})\le\min\{c_i(X_h),2r\}
 \qquad(i\ne h,\ z\in X_i). \tag{1}
$$
The construction is polynomial for explicit chores and rational costs. Cost rows may all differ.

For six owners the hypothesis means every nonempty group sees at least three more items than its size at seventeen chores, or at least four more at eighteen. The proof completes the lower visible counts. In that range only the case of fifteen visible among eighteen uses a finite computation. The earlier results used at larger visible counts have their own computational dependencies.

**Theorem AP.** For six owners with thirteen visible items among seventeen or fourteen among eighteen, it also suffices that every proper group confines at most twice its size in visible items. This permits one less unit of surplus. Sections 14 to 16 give a hand proof.

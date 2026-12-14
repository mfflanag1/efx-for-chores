# A lower surplus threshold for many visible chores

There are $n$ agents and $m=2n+s$ labelled chores with additive costs in a common pair $1,r$, $r\ge1$. An agent sees the items labelled cheap for her. Keep the labels at a tie. Write $N(A)$ for the union seen by a group $A$. A visible item belongs to $N(V)$ for the whole population $V$. All other items are called empty. Put
$$
 f(A)=|N(A)|-|A|,\qquad \lambda=\min_{A\ne\varnothing} f(A),\qquad
 |N(V)|=n+s+j.
$$
Let $M(Z)$ count visible items seen only within $Z$. There are $n-j$ empty items.

**Theorem AI.** Suppose $5\le s\le j\le n$ and $\lambda\ge s-2$. A complete EFX allocation exists under any of the following conditions.

1. For all $Z\subseteq V$,
   $$ M(Z)\le\min(3|Z|,2|Z|+s). \tag{C} $$
2. There are six agents and seventeen chores.
3. There are six agents and eighteen chores and each agent has at most three private items, those seen by that agent alone.

The allocation partitions the items into nonempty piles $X_i$, with
$$
 c_i(X_i\setminus\{z\})\le \min(c_i(X_l),2r)
 \qquad(i\ne l,\ z\in X_i).
$$
The algorithm is polynomial for explicit items and rational prices. Part 2 uses the earlier computer-assisted five-agent result in one branch.

The earlier Theorem AH required $\lambda\ge s-1$ and allowed any visible count. Here the gain is one unit of surplus in the range with at least $n+2s$ visible items. In particular, at six agents with sixteen or seventeen visible items among seventeen, every nonempty group need only see three more items than members.

# The second drop in the visible count

There are $n$ owners of $m=2n+s$ labelled indivisible chores. Costs are additive from a common pair $1,r$, with $r\ge1$. An owner sees the chores cheap to her. Retain the labels at equality. For a group $A$ let $N(A)$ be the union of its members' cheap sets. For the population $V$ write
$$
 f(A)=|N(A)|-|A|,\quad \lambda=\min_{A\ne\varnothing} f(A),\quad
 L=|N(V)|=n+s+j.
$$
A chore in $N(V)$ is visible. The other $n-j$ chores are called empty. Let $M(Z)$ count visible items all of whose observers belong to $Z$.

**Theorem AL.** Suppose $5\le s\le n$, $j=s-2$, and $\lambda\ge s-2$. Put
$$
 u=\max_Z (M(Z)-3|Z|),\qquad
 a=\max\{|Z|: M(Z)-3|Z|=u\}.
$$
If any one of the following holds,
$$
 u\le1,\quad 2a+u\ge s-2,\quad n\le7,
 \quad (\lceil r\rceil-2)(s-5)\le n+1,
$$
there is a complete EFX allocation with
$$
 c_i(X_i\setminus\{z\})\le\min\bigl(c_i(X_h),2r\bigr)
 \qquad (i\ne h,\ z\in X_i). \tag{1}
$$
It can be found in polynomial time for rational prices and explicit items.

**In particular**, for every population with $s=5$ or $6$ there is no additional condition on $M$. Indeed $u\ge2$ implies $2a+u\ge4$. At six agents this covers fourteen visible among seventeen at surplus three, and sixteen visible among eighteen at surplus four. At seven agents with twenty-one items this covers nineteen visible at surplus five. At $r\le3$ there is no concentration restriction for any $s$.

A cheap assignment with two fours can fail. The main construction makes two pairs instead. The final transfer always has a recipient, even when the owners of the triples change along the way. Section 18 allows several such transfers under matching hypotheses.

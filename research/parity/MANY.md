# Deleting at least the surplus threshold

Write $u=\max(0,j-s)$ for the number of dummies. The normalized deletion in Section 6 gives
$$
 2\le\Delta=I+\sum_i(e_i\bmod 2)+\mu-3h-a-d-u. \tag{2}
$$
Here a negative odd integer also has residue one. Suppose $d\ge t$ and put
$$
 N=\sum_i\max(0,-e_i),\quad
 \alpha=d-t-N,\qquad F=\sum_i\lfloor |e_i|/2\rfloor .
$$
Then $\alpha\ge0$. If $N>0$, the union of owners of negative components has surplus at most $d-N$, since it sees only its surviving stock and possibly the deleted items. Otherwise use $d\ge t$.

By (1) the sum of the positive excesses is $j+1+h-I-\alpha$. Replacing the residue sum by $\sum_i e_i+2N-2F$ in (2) gives
$$
 \Delta=\begin{cases}
 2-2(h+\alpha+F)&\text{ordinary},\\
 1+\mu-a-2(h+\alpha+F)&\text{marked}.
 \end{cases} \tag{3}
$$

* In the ordinary case $h=\alpha=F=0$. There are $j+1$ positive components, all of excess one.
* In the marked case $\mu\le3$, so $h+\alpha+F\le1$. If $h=1$, the mark is isolated, all positive excesses equal one and their number is $j+2-I$. If $h=0$ there are at least $j$ positive components, except when one has excess three and all other positive excesses are one. In that exception there are $j-1$ positive components and the isolated mark lies outside them.

## Keeping a matching in each stock

In the positive components choose a subset of owners minimizing the number of neighbors within $B_i$ minus its size, allowing the empty set. The sum of these minima is at least $-\alpha$. Indeed combine all chosen subsets with every negative component and repeat the neighborhood bound using $d$ deleted items. If the union is empty the claim holds immediately. Section 9 explains the resulting restriction of the stocks.

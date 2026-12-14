# How many third chores to remove

Give each member of $T$ two cheap internal chores, and $d$ of these owners a third. Choose
$$
 d=\begin{cases}
 1&j_0=-1,\\
 0&j_0=0,\\
 \max(0,\lceil(s-k-(h-1)j_0)/h\rceil)&j_0>0.
 \end{cases}
$$
For positive $j_0$ we have $d\le\max(0,s-k)\le a$. The remaining parameters are $k$, $t=s-d$, $l=j_0+d$ with $2k+t$ items. Surplus on each remaining group is unchanged. The new visible count is $k+t+l$, with $0\le l\le k$ by the number of items and $l\le t-2$ by $j_0\le j-2a-1$. The room condition at $l>0$ holds by the ceiling. Since $2a\le j\le s-2$, we have $t\ge4$. Equality at four requires checking the small cases. If $j_0>0$ and $d>0$ then $s\ge 2a+4$, so $t\ge5$. Thus only $l=0$ can need the exception here.

If $d>0$ and $j_0>0$, then $s-k>(h-1)j_0$ and $s+j_0\le2k$, whence $h\le k$. The ceiling gives
$$
 t-(h-1)l>k-h\ge0 .
$$
Also $d<s-k$ and hence $t>k$. The strengthened no-singleton conclusion applies since residual surplus is at least $s-1\ge t$. At $l=0$ the construction always gives piles of length at least two.

**Return.** Each removed pair or triple costs at least $2r$ to each remaining agent. In the opposite direction a pair leaves one, a triple leaves two, and in the latter case the other piles all have length at least two. Thus the lemma suffices.

For the rest of the proof use the local parameters of the lemma. Complementation gives the additional bound
$$
 M(Z)=|N(V)|-|N(V\setminus Z)|\le |Z|+j+1\quad(Z\subsetneq V). \tag{1}
$$

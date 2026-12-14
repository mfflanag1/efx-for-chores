# Many groups after item deletions

Suppose first that $d\ge t$. Define
$$
 N=\sum_i\max(0,-e_i),\qquad \alpha=d-t-N,\qquad
 F=\sum_i\lfloor |e_i|/2\rfloor .
$$
Then $\alpha\ge0$, since the union of all negative components, if nonempty, has surplus at most $d-N$. In (1) replace the residue sum by $\sum_i e_i+2N-2F$. This gives
$$
 \Delta=4-2(h+\alpha+F),\qquad
 \sum_{e_i>0}e_i=j+2+h-I-\alpha.
$$
Thus $h+\alpha+F\le1$. For $h=0$ there are at least $j$ positive components, since replacing each positive excess by one loses at most $2F$. For $h=1$ all positive excesses are one and their count is $j+3-I$.

**Trimming.** Inside each positive component choose a largest subset minimizing its surplus computed only in $B_i$, allowing the empty set. All these minima sum to at least $-\alpha$. Indeed combine these subsets with the negative components and bound their union's surplus above by $d-N$ plus that sum. If the union is empty all minima are zero.

Discard the minimizing subset and the items it sees from this component's stock. The remaining class is nonempty by the positive excess. Every nonempty subset of the class sees at least its size plus one remaining stock item, since otherwise adjoining it would contradict minimality or the largest choice. Its stock is seen only within this class and possibly by $T$. Discarded owners and items still participate in the allocation.

## One fewer deletion

For $d=t-1$ every nonempty subset of every component already has this one extra stock neighbor. All components are classes. Their excesses sum to $j+3+h-I$, and at least $j-1+3h-I$ are odd, by (1). Thus $h\le2$. When $h=2$ all excesses are one, with $j+5-I$ classes. For $h=1$ there are at least $j+2-I$ classes. For $h=0$ there are at least $j-1$. In the case of exactly $j-1$, all are odd, with either one five or two threes and the rest ones.

# The two ranges of deletions

First work with $s\ge5$, $n>s$ and at most two private items per owner. Section 10 handles exceptions. Use one normalized maximizing certificate per failed test. If a marked test fails with a nonisolated mark, including a deleted mark, use the count below and the assignments through the first part of Section 6. These also work for a failed dummy test. Otherwise we can use a paired assignment and every mark is isolated in its own certificate.

**At least $t$ deletions of items.** Put
$$
 N=\sum\max(0,-e_i),\quad \alpha=d-t-N,\quad F=\sum\lfloor |e_i|/2\rfloor .
$$
We have $\alpha\ge0$ by applying surplus to the union of negative components, if nonempty. Replacing the parity sum in (2) by $\sum e_i+2N-2F$ gives
$$
 \Delta=3+\eta-2(h+\alpha+F),\qquad
 \sum_{e_i>0}e_i=j+2+h-I-\alpha . \tag{3}
$$
When $\eta\le1$ we have $h+\alpha+F\le1$. At $h=0$ the number of positive components is at least $j$, since replacing positive excesses by ones loses at most $2F$. At $h=1$ there are $j+3-I$ unit components.

**Fewer deletions.** Put $p=t-d>0$. Every nonempty subset of a component sees at least its size plus $p$ items in its stock $B_i$. There is no isolated mark. At least $d+2+3h-I$ components must contribute odd components, by counting the deletion cost. The dummy or deleted mark would require one more. Bounding the excess sum below by $p(d+2+3h-I)$ gives
$$
 d(p-1)+(p-1)(3h-I)\le3-2h. \tag{4}
$$
Thus $h\le1$. For $p=1$ there are at least $j+3h-I$ classes. At $p\ge2$ we must have $h=0$. Indeed $h=1$ gives $I\le2$ and forces $p=2,d=0$, contrary to $t\ge3$.

# Deleting fewer items than the surplus threshold

Let $p=t-d>0$. Every nonempty subset of a component sees at least its size plus $p$ items in its stock $B_i$, by the surplus assumption. Hence each $e_i\ge p$. In particular no mark is isolated. Let $q$ count components contributing one to the odd count, after any parity flip.

**Marked case.** By (2), $q\ge d+2+3h-I$. Bounding the sum (1) below by $pq$ and using $I\le3h$ gives
$$
              p(d+2)\le 2t+1-d-2h,\qquad d(p-1)\le1-2h .
$$
Thus $h=0$. Since $t\ge4$, $1\le d\le t-2$ would give $d(t-1-d)\ge t-2>1$. At $d=0$ there are exactly two components of excesses $t,t+1$ by (1). At $d=t-1$ there are at least $t+1$ components.

**Ordinary case.** Let $v$ be the smallest odd integer at least $p$. Now $q\ge j+1-p+3h-I$. Every contributing component costs at least $v$ units of excess, so
$$
 v(j+1-p)\le j+1+p-2h . \tag{4}
$$
At $p=1$ this gives $h\le1$. With $h=0$ there are at least $j$ components. With $h=1$ equality forces exactly $j+3-I$ components, all with excess one.

For even $p\ge2$, (4) implies $p(j+1-p)\le2p-2h$. Since $j\ge t+1\ge p+1$, necessarily $h=0$, $d=0$, $j=t+1$. For odd $p\ge3$, (4) gives $j\le p+1+(2-2h)/(p-1)$. If $h=1$, equality forces $I=3$ in the bound using $I\le3h$, excluded by the singleton cap. Thus $h=0$. Either $d=0,j=t+1$ or $p=3,t=4,j=5,d=1$. The latter gives three groups of excess three. At $d=0$ the sum $2t+2$ allows exactly two groups, since at least two contribute and $3t>2t+2$.

# Separated sides and the short list of failures

If the original incidence graph is disconnected there are exactly two components since $3\tau>2\tau+c$. Their sizes $a_1,a_2$ and excesses $e_1,e_2$ obey $\tau\le e_i\le s$ and $2a_i\ge e_i$ by the cap. Choose $q_1+q_2=j$ with
$$
             \max(0,e_i-a_i)\le q_i\le\min(e_i,n-a_i).
$$
The intervals are nonempty by $e_i\le n$. The upper endpoints sum to at least $j$ since an untruncated excess alone suffices. Either lower endpoint alone is at most $\lfloor s/2\rfloor\le j$. If both are positive their sum is $s+j-n\le j$.

Match one cheap slot per owner on each side. Augment to cover all but $q_i$ items using at most two slots each. Indeed a proper group of size $z$ confines at most $z+e_i-\tau\le z+2$ by surplus on the complement in that side, and singletons confine at most two. Hall on the items now follows, allowing $q_i$ universal spare slots. Send the spares to distinct owners on the opposite side. Add one empty item to each other pile. Each cross pile contains items from both sides, so Section 2 applies, also when such a pile has size two.

## Ordinary graph failure on a connected instance

If $d\ge\tau$, (3) forces $c=2$ and $h=\alpha=F=0$. There are $j+2$ positive components of unit excess. For $p=1$ there are at least $\tau+1+3h-I$ components. With $h=1$ equality is forced, $c=2$ and all excesses are one.

Otherwise $p\ge2,d>0,h=0$. At least $d+2$ odd excesses sum to at most $2p+c+d$. If $p$ is even this requires $dp+2\le c$, impossible. For odd $p$ it requires $d(p-1)\le c$. Thus $p=3,d=1,s=6$ and there are three threes. Section 6 covers these three groups and the many unit stocks.

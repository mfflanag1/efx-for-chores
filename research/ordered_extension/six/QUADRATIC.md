# Quadratic stock is necessary and sufficient for fixed equal-size compensation

12 December 2026 · Hand proof for every population $n\ge3$

A **column** records which agents consider an occurrence low. Fix distinct columns on which each row has both high and low entries and at least three restricted rows are distinct. Repetitions of restricted rows are allowed. A fixed reserve chooses a count from each column **before** seeing a vector $s\in\{0,1\}^n$. For each such vector the same reserve must admit a partition into $n$ equal-size piles $Q_i$ satisfying
$$
 H_i(Q_i)-H_i(Q_j)\le s_j-s_i\quad (i,j\in N),
$$
where $H_i$ counts high items in agent $i$'s view. Let $B(n)$ be the smallest integer such that every such family has a fixed reserve using at most $B(n)$ copies of each column, allowing a count of zero. Then
$$
 (n-2)(\lfloor n/2\rfloor+1)+1\le B(n)\le 7n^2.
$$
In particular $B(n)=\Theta(n^2)$. The [separate finite certificate](README.md) gives the exact value $B(6)=17$. The lower bound concerns this compensation requirement alone. It does not give nonexistence of EFX below any multiplicity.

The upper bound yields a single complete EFX allocation for all independent nonnegative low and high prices whenever the columns occurring at least $7n^2$ times meet the hypotheses. Indeed, allocate all items outside the reserve by the binary matching procedure in [the six-agent proof](README.md), using $n$ picks per round and fewer than $n$ dummies. Its proof by cycles and paths is independent of population. The resulting piles differ in size by at most one and have high-count excess at most $s_i-s_j$. Adding the reserve makes every own high count a minimum, preserving the size bound. This proves protection at normalized low prices zero and one, hence throughout the independent cube.

## Upper bound

First shrink the family of columns to an inclusion-minimal subset preserving both hypotheses. Let $k$ denote its size and $b$ its number of distinct rows. We use
$$
 k\le4\quad(b=3,4),\qquad k\le b\quad(b\ge5).
$$
Indeed, $k\ge3$ as two columns allow only two mixed words. Call a coordinate collapsing if deleting it leaves at most two different words. Each noncollapsing coordinate must cause some row to become constant on deletion. At length at least three each mixed word can witness that event for at most one coordinate. If $b\ge5$ there are no collapsing coordinates since each projected word has at most two preimages.

For $b=3$ a collapsing coordinate requires an edge in its direction between two words of Hamming distance one. For $b=4$ it requires two disjoint such edges. The cube is bipartite so three words span at most two edges and four words span at most four. In either case there are at most two collapsing coordinates. If there is one, fix it and suppose $k\ge4$. Group the words by deleting this coordinate. There are two groups of size one or two. Each group can witness at most one noncollapsing coordinate. In a two-word group, if one word is constant except at a noncollapsing coordinate, its mate differs from that constant at exactly two positions. Both symbols appear at least twice in the mate, so it cannot witness any such coordinate. Thus at most two noncollapsing coordinates are possible here. With no collapsing coordinate the earlier count $k\le b$ already suffices.

Write $G_i$ for the high coordinates of agent $i$ and $p_i=|G_i|$. For each $i$ choose a donor $j$ whose row is neither equal nor complementary to hers. There are at least $b-2$ eligible individual donors. For such $j$ choose $u_i\in G_i$ and $v_i\notin G_i$ which $j$ labels alike. If no pair existed, the labels of $j$ would be constant on each side of this cut and opposite across it, contradicting eligibility.

Assign the donors one requester at a time, choosing an eligible agent with the fewest previous assignments. Immediately before any choice the sum of all loads is at most $n-1$. Hence after the choice the selected donor's load is at most
$$
 1+\left\lfloor\frac{n-1}{b-2}\right\rfloor
 =\left\lceil\frac n{b-2}\right\rceil.
$$
No one can be her own donor. Counting also one's own request, each pile participates in at most
$$
 L=\min\{n,1+\lceil n/(b-2)\rceil\}
$$
exchanges.

Initially give agent $i$ exactly $L(k+p_i-k\mathbf1_{u\in G_i})$ copies of each coordinate $u$. These counts lie between $L$ and $(2k-1)L$, and each pile has size $Lk^2$. For any different restricted rows $i,j$, agent $i$ counts at least $L$ more high items in $j$'s initial pile than in her own. The difference equals
$$
 L\big((k-p_i)|G_i\setminus G_j|+p_i|G_j\setminus G_i|\big).
$$
Now for each $s_i=1$ exchange one $u_i$ in $i$'s initial pile for one $v_i$ in her donor's initial pile. All outgoing copies can be designated disjointly before exchanging since each initial coordinate count is at least $L$. Every owner's own high count falls by exactly $s_i$, since acting as donor leaves it unchanged. For identical rows the required difference is now exactly $s_j-s_i$. For different rows a rival's pile can have lost at most $L$ high items in the observer's view, leaving the observer's excess at most $-s_i\le s_j-s_i$. Sizes remain equal.

The stock per column is at most $n(2k-1)L$. For $b=3,4$ this is at most $7n^2$ since $k\le4$. For $b\ge5$, use $n\ge b$ to obtain
$$
 \frac{(2k-1)L}{n}
 \le \frac{2b-1}{b-2}+\frac{2(2b-1)}b
 =6+\frac3{b-2}-\frac2b\le7.
$$

## Lower bound

Put $m=n-2\ge1$. On three columns $a,b,c$ take $m$ agents of type $A$ low only on $a$, one $B$ low only on $b$, and one $C$ low on $b,c$. Let the reserve contain $a_0$ copies of $a$. Set $s_B=0$, $s_C=1$, and vary the number $p$ of subsidized type $A$ agents from zero to $m$.

For each $p$, equal pile sizes and the two directed comparisons within type $A$ force its pile counts of $a$ to be $T+s_i$ for a common integer $T$, possibly depending on $p$. This parametrization also works for a single $A$. Write $u,v$ for the counts of $a$ in the piles of $B,C$. The comparisons of $A$ against $B$ and $C$ against $B$ give $v+1\le u\le T$. Thus $T\ge1$ and
$$
 a_0-p=mT+u+v\in I_T=[mT+1,(m+2)T-1].
$$
The union of these integer intervals must contain all $m+1$ consecutive integers from $a_0-m$ through $a_0$.

Let $T_0=\lfloor m/2\rfloor+1$. Every earlier interval contains $2T-1<m+1$ integers, and its successor starts $m-2T+2\ge2$ above its end. Hence no earlier interval can meet the required run. For even $m$ the last of these differences is two and for odd $m\ge3$ it is three. For $m=1$ there are no earlier intervals and the first starts at two. In all cases
$$
 a_0-m\ge mT_0+1,
 \qquad a_0\ge m(\lfloor m/2\rfloor+2)+1
 =(n-2)(\lfloor n/2\rfloor+1)+1.
$$
This proves the bound, including $a_0\ge3$ at $n=3$.

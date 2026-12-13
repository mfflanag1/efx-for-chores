# Fixed populations on the common-ratio diagonal

Proof proposal, 12 December 2026. This note uses the common-pair scan and notation in Section 5 of the local manuscript. The proof and code are new and require independent review.

## Statement

Let $a\ge b\ge2$ count the two types. Call $r$ compatible if **every** inventory on the common pair $\{1,r\}$ admits an EFX and fractionally Pareto optimal allocation. Write
$$
F_b(t)=\frac{t(t-3)+1}{t-2-\lfloor(t-3)/b\rfloor}\qquad(t\in\mathbb Z,\ t\ge4).
$$

**Proposed theorem.** The incompatible ratios are exactly
$$
(a+1,\infty)\quad\cup\quad
\bigcup_{\substack{4\le t\le a+1\\F_b(t)>a}} (t-1,t).
$$
In particular every integer $r\le a+1$ is compatible. The singleton case $b=1$ is already known to be compatible at every ratio. The same classification applies to integral Pareto optimality by the manuscript's structure lemma.

For a band $(t-1,t)$ with $4\le t\le a+1$, put
$$
c_*=t-3,\quad s_*=a-c_*,\quad X_*=s_*t-1,\quad J=\lfloor X_*/a\rfloor .
$$
Here $J\ge2$ since $X_*-2a=(t-2)(a-t+1)+1$. The band test is equivalently
$$
F_b(t)>a\quad\Longleftrightarrow\quad
J\le 1+\lfloor c_*/b\rfloor\quad\Longleftrightarrow\quad b+c_*\ge bJ. \tag{1}
$$
Indeed $J=t-\lceil(t(t-3)+1)/a\rceil$. In particular a failing band has $c_*\ge b$ and $t\ge b+3$.

## Failure

Ratios above $a+1$ are excluded by Proposition 15 of the manuscript. We will prove a sharper inventory statement as well. Let $3<r<t=\lceil r\rceil\le a+1$, so $r$ is noninteger. A **reduced inventory** has $D=0$ and $h=H<a+b$. Write $x=X$ and $y=Y$. The reduced inventories admitting no EFX and fPO allocation are precisely
$$
\begin{gathered}
c=h-b,\qquad 1\le c\le t-3,\qquad s=a-c,\\
c+2+(s-1)t\le x<st,\qquad b+1\le y<\min(2b,t),\\
h\ge b\lfloor x/a\rfloor .
\end{gathered}\tag{C}
$$
Furthermore, every failure at these ratios reduces to one of (C) by deleting all D and $\lfloor H/(a+b)\rfloor$ complete H rounds. This implication need not reverse upon restoring items. To witness a failing band in (1), take $(h,x,y)=(b+c_*,s_*t-1,b+1)$, which satisfies (C).

To prove impossibility in (C), note that $r>b+1$, $y<r$ and $y<2b$. An efficient allocation has one of the three forms in Lemma 13 of the manuscript.

First suppose B holds only Y, or the allocation is separated and some B pile has no H. In the first case some B pile has at most one item. In the second case one pure Y pile costs B less than $r$, forcing every H in B to be a singleton. If there is no H in B we are back in the first case. Thus in both cases some B pile has size at most one, and at most $b-1$ H are in B. All A trims are at most $r$, and A has at least $c+1$ expensive items.

Each A pile with an expensive item holds at most one X, and each pure X pile has at most $t$ items because $r<t$. There are at most $s-1$ pure X piles. Indeed if all expensive items are singletons this follows by counting. Otherwise some trim reaches $r$, forcing every pure X pile to have at least $t$ items, and $x<st$. Hence total X capacity is at most $(s-1)t+c+1<x$.

Next suppose the allocation is separated and every B pile has H. Some B pile has at least two Y, so its trim is at least $r+1$. Every A pile has size at least two. At most $c$ H remain in A, so at least $s$ piles are pure X. If A retains any H, its owner trims to at least $r$ and each pure X pile needs $t$ items. This again contradicts $x<st$.

It remains to consider A holding only X. Write $j=\lfloor x/a\rfloor$. Some A pile has size at most $j$, so every B trim is at most $jr$. At least $bj$ expensive items are in B. If any pile has more than $j$ such items, its trim reaches $jr$, forcing every B pile to cost at least $jr$. Even all Y together cost B less than $r$, so every B pile must have at least $j$ expensive items. If no pile exceeds $j$ expensive items, counting gives the same conclusion. The pile with at least two Y now trims above $jr$, impossible.

## Construction

The manuscript handles $r\le3$. Suppose $3<r\le a+1$ and put $t=\lceil r\rceil$. Use the manuscript's search over H transfers with D reserved, including its endpoint procedures and its final insertion of D. The only unresolved case is a transition where both groups exhibit a jump. Explicitly, each group has a lower-H schedule and a higher-H schedule differing by one H. Both lower schedules have the same minimum size $K$, and for each group the higher schedule has maximum trim above $Kr$. These facts follow from the water-level argument in Section 5. The actual inventory pairs one lower schedule with the other higher schedule.

### What a jump forces

Consider one group with $g$ agents, $w$ native unit items, and $qg+c$ H in its lower schedule, $0\le c<g$. Suppress $q$ whole H rounds from both schedules. They shift minimum size by $q$ and trim by at most $qr$, so the reduced higher trim must still exceed $kr$ for reduced lower minimum size $k=K-q$. The reduced lower schedule starts with $c$ seeds of one H and $s=g-c$ empty piles.

A shortest unseeded pile would bound all sizes by $k+1$ by internal EFX. After adding H there would be at most $g(k+1)$ items. The strict higher trim would force every new pile to have at least $k+1$ items by internal EFX, hence exactly $k+1$, contradicting the strict trim. Thus $c\ge1$ and a shortest seed has $k-1$ units. Other seeds have at most $k$ units. Unseeded piles have at most $k+t-1$ units, since the shortest seed costs at most $r+k-1\le k+t-1$ throughout unit placements and wins ties.

If $k\ge2$, every new seed needs at least $(t-1)(k-1)+1$ units and every remaining nonseed at least $(t-1)k+1$, because each new load exceeds $kr$ and $r>t-1$. Each unchanged seed or nonseed then needs at least one additional unit compared with its old upper bound, the shortest seed needs at least two more, and the new seed can save at most one. This contradicts the fixed inventory of units. Thus $k=1$, $q=K-1$, and
$$
c+2+(s-1)(\lfloor r\rfloor+1)\le w\le c-1+st. \tag{2}
$$
For the lower bound each of the $c+1$ new seeds needs a unit and each nonseed needs $\lfloor r\rfloor+1$. Equality at this sum would put every trim at most $r$, so one more unit is necessary.

Both groups have the **same** $q$. Suppress these common rounds simultaneously. Write the two sets of parameters as $(a,c,s,x)$ and $(b,e,d,y)$, where $d$ here denotes the number of unseeded B piles. The reduced H total is $h=c+e+1<a+b$, so $q=\lfloor H/(a+b)\rfloor$. Both reduced lower schedules have minimum size one and maximum trim at most $r$ by internal EFX. It suffices to find a separated EFX allocation at the reduced counts. Restoring $q$ full H rounds and then all D preserves EFX and separation by the manuscript's full-round and insertion arguments.

### Repairs with maximum trim at most r

If $w\ge st$ for either group, give that group its higher H count by forming one HH, $c-1$ single H and $s$ pure piles of $t$ native items, here using the generic letters of (2). By the upper bound in (2), the surplus units fit singly on the single H piles. Each pile has cost at least $r$ and trim at most $r$. Keep the other group's lower schedule. All piles have size at least one, and every item across the divide costs $r$ to the observer. Thus both cross tests hold.

For **integer** $r=t$, the A lower bound in (2) is $c+2+(s-1)(t+1)=a+1+(s-1)t\ge st$. Thus the repair always works.

### The remaining noninteger cases

Assume $x<st$ and $y<dt$. By (2), $c,e\le t-3$. We have
$$
j=\lfloor x/a\rfloor\ge J\ge2,
$$
because $x\ge a+1+(a-c-1)(t-1)\ge s_*t-1$.

If $y\ge 2b$, give all reduced H to A and balance the Y in B. The B trim is at most $t-1<r$ since $y<dt\le bt$, and every A pile is nonempty since $x\ge a+1$. Schedule A greedily. Since $h=c+e+1\le c+a=2a-s$, each pile has at most two H and at least $s$ piles have at most one. A trim above $2r$ would force every A load above $2r$, requiring $t$ X on each of those $s$ piles. This contradicts $x<st$. As every B pile has size at least two, the comparisons hold.

If $h\le bj-d$, instead give all reduced H to B and balance X in A. A has maximum trim $\lceil x/a\rceil-1\le t-1<r$ since $x<st\le at$. Every B pile is nonempty by $y\ge b+1$. In the greedy B schedule every pile has at most $j$ H, and at least $d$ piles have at most $j-1$ H. Indeed if $h\le b(j-1)$ all piles do, and otherwise exactly $bj-h$ do. If B's maximum trim exceeded $jr$, internal EFX would force every B pile to cost more than $jr$. Those $d$ piles would each need at least $t$ Y, contradicting $y<dt$.

If neither repair applies, $h=c+b-d+1>bj-d$ gives $c\ge b(j-1)\ge b$. In particular $t\ge b+3$. Now $y<2b$ forces $d=1$ by (2), since $d\ge2$ would require $y\ge b+t$. Thus $h=b+c\ge bj$ and $y<t$. Together these are exactly (C), establishing the reduced inventory characterization. Furthermore $b+c_*\ge b+c\ge bj\ge bJ$, so (1) must hold. This completes the proof of the universal classification.

## Consequences

For fixed $b\ge2$ the function $F_b(t)$ is strictly increasing on integer $t\ge4$. Its denominator increases by either zero or one and is at least $(t-1)/2$. The numerator increment $2t-2$ times the current denominator is at least $(t-1)^2>t(t-3)+1$. Thus the failing bands form a suffix separated by compatible integers.

If $a\le b+1$, compatibility holds through $a+1$ because $t\le b+2$ throughout. If $a\ge b+2$, let $t_0$ be the first integer $4\le t\le a+1$ with $F_b(t)>a$, which exists by taking $t=a+1$ and $J=2$. The largest interval of compatibility starting at one ends at $t_0-1$. For fixed $b$ and growing $a$, $F_b(t)=bt/(b-1)+O_b(1)$, so the number of open failing bands below $a+1$ is $a/b+O_b(1)$.

The last two bands make the distinction concrete. The band $(a,a+1)$ recovers Proposition 16 when $a\ge b+2$. The band $(a-1,a)$ fails too whenever $a\ge b+3$, with inventory $(H,X,Y,D)=(a+b-3,3a-1,b+1,0)$. At $(a,b)=(5,2)$ this gives $(4,14,3,0)$, failing on $(4,5)$ and compatible at both endpoints.

**One inventory versus one population.** A fixed inventory's failures below $a+1$, if any, all lie in a single unit interval. Its reduction fixes $c,s,x$. The lower bound on $x$ from (C) at $t+1$ is
$$
c+2+(s-1)(t+1)=st+a+1-t,
$$
whereas at $t$ the upper bound is $x<st$. The ranges cannot overlap. For a reduced inventory the failure set below $a+1$ is therefore either empty or a single entire open band. The population-wide sequence of bands uses different inventories.

The reduction need not reverse. At $(a,b)=(5,2)$ and $r=9/2$ the core $(4,14,3,0)$ fails. With one D added, A can use one HH, two piles of five X, one pile of four X and D, and one singleton H. B can use one H and one pile of three Y. These piles are separated and EFX.

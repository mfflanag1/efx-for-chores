# The remaining integer ratios for fixed populations

Local proof proposal, 12 December 2026. This fills the integer case left over from [the fixed-population extension](../phase_audit/EXTENSION.md) and [its audit and noninteger obstruction](../zero/REVIEW_EXTENSION.md). All notation refers to two positive additive types. A has a agents and B has b. The costs of (H,X,Y,D) are (u,1,u,1) and (v,v,1,1), respectively. Compatibility means that **every** inventory admits an allocation that is both EFX and fractionally Pareto optimal. The argument below is for the remaining strip only.

## Proposed theorem

Suppose
$$
u>v>2,\quad t=\lceil v\rceil,\quad 2\le b\le t-2,\qquad
t\le u\le a+1,\qquad u\in\mathbb Z.
$$
Set $p=\lceil 1/(u-v)\rceil-1$, the largest nonnegative integer with $p(u-v)<1$. Compatibility holds exactly when
$$
b\ge p+1\quad\text{and}\quad a\ge(p+1)u-b-2. \tag{I}
$$
In particular if $u-v\ge1$ these extra tests always hold. Equality $K(u-v)=1$ is on the compatible side of the test for K.

## Obstruction

If (I) fails then $p\ge1$. Choose $K=p$ or any integer $1\le K\le p$ violating one of the tests in (I) with K in place of p. In particular $vK>uK-1$, $v>b+1$, $u=t$. Take
$$
H=bK+K-1,\quad Y=b+1,\quad D=auK+a+1-uK,\quad X=0.
$$
The fractional cut in [the base note](../PHASE_NOTE.md) forces all D into A whenever A gets an H, and all Y into B whenever B gets an H.

**At least K copies of H in A.** B has at most $bK-1$ H and at most $b+1$ Y. Some B pile has size at most K. Otherwise all have size $K+1$ and exactly $b+1$ Y in total. One has at least two Y and costs B at most $v(K-1)+2$. Another has at most one Y and trims to $vK$, violating internal EFX. Consequently every A trim is at most $uK$. Let z be the number of A expensive chores in A, including any Y, so $z\ge K$. A pile has cost at most $uK+1$ unless it consists solely of $K+1$ expensive chores. If there are j such piles, then $j\le z-K$ (immediate for zero, otherwise $z\ge j(K+1)$). Total A cost is at most $a(uK+1)+(u-1)(z-K)$, yet actually equals $a(uK+1)+1+u(z-K)$.

**Between one and K−1 copies of H in A.** B has at least $bK$ H and all Y. Its maximum trim is at least $vK$, since some pile has more than K copies of H or every pile has K and one also holds Y. A B pile with fewer than K copies of H would cost at most $v(K-1)+b+1<vK$. Thus every B pile has at least K copies. One also has at least two Y, so the maximum trim is at least $vK+1>uK$. Every A load in its own view must exceed $uK$ since A costs dominate B costs on H and D. Total A cost is at most $auK+a+1-u$, impossible.

**No H in A.** Again the B maximum trim is at least $vK$. Thus every A pile has at least $uK$ D, and some has exactly that many since $D<a(uK+1)$. The B maximum trim is at most $uK$. This permits at most $K+1$ H per B pile, only with no unit if there are $K+1$, and at most one unit with K copies since $vK+1>uK$. There are $b+1$ Y. Some B pile must therefore have fewer than K copies of H. Such a pile needs at least $\lceil v\rceil=u$ units by internal EFX. To account for $bK+K-1$ H, at least K other piles must contain $K+1$ copies. Hence $b\ge K+1$ and $u\le b+1+(D-auK)=b+2+a-uK$. These are exactly the two tests assumed to fail in at least one coordinate.

## Construction

Assume (I). Scan in the order Y,H,D,X from A to B as in [the base note](../PHASE_NOTE.md). Use the ordinary greedy schedules throughout, with extra H seeds winning ties for units. Stop at the **first** state satisfying the A inequalities. Only if needed, replace this final allocation as specified below. No earlier B schedule is modified. The cut is always respected. Immediate success and transfers of Y,D,X are covered by the base note, whose proofs of those cases only use $u\ge v>1$. For an H step let K be the previous minimum size of any B pile. Prior rejection gives $T_A^{old}>uK$. By the A-side lemma in [the extension](../phase_audit/EXTENSION.md), every current A pile costs B at least $vK$. Thus the only outstanding case is a new B maximum trim strictly above $vK$.

Write the old B counts as $qb+c$ H, $0\le c<b$, and y Y. The greedy calculation through (2) of the extension uses no lower bound on b beyond the existence of a partial round in this case. It gives $c\ge1$, $K=q+1$ and
$$
c+2+(b-c-1)t\le y\le c-1+(b-c)t.\tag{2'}
$$
For the lower bound use $\lfloor v\rfloor+1\ge t$. For the upper bound one old seed has no unit. Every other seed has at most one. An unseeded pile cannot receive unit $t+1$ since the bare seed is no more expensive and wins ties. Write N for the old H count in A and w for its units X,D.

### Many Y, $y\ge2b$

At the earlier state with exactly $qb$ H in B, its minimum size was at least $K+1$ (at least $K+2$ if $y\ge3b$). A rejected there. Its minimum load has since dropped by at most u, since $c+1\le b\le a$ H were removed and the sorted greedy unit placements preserve this bound. Thus the current minimum exceeds $uK$, giving every A pile B cost at least $vK+1$ by the stronger A observation of the extension. If $y\ge3b$ it even exceeds $u(K+1)$ and every pile costs B at least $v(K+1)+1$. This suffices, since the new B trim is at most the average B load by internal EFX, and by (2') the excess of this average over $vK$ is at most
$$
\frac{c-1+(b-c)t-(b-c-1)v}{b}\le\frac{t+b-2}{b}<v+1.
$$

Take $2b\le y<3b$. If $c\le b-2$, a new B trim above $vK+1$ requires at least two units on each new seed and at least $t+1$ on each nonseed. This requires at least $2b+t-1>3b$ units. So only $c=b-1$ needs consideration. Then B has $bK$ H and the greedy maximum trim is at most $vK+2$.

If the current A minimum is at least $uK+2$ every pile costs B at least $vK+2$, and we are done. Otherwise set $s=a(K+1)-(N-1)$. We claim
$$
1\le s\le b,\qquad w<2s,\qquad a<2b.
$$
Indeed $s\le0$ would put at least $K+1$ H in every pile. At the earlier $qb$ state rejection implies every A load was at least $u(K+1)+1$, by integrality. Its total H count was $N-1+b$, so $w\ge a+u(s-b)$. When $s>b$, this is at least $2s$ since $a\ge u-1$ and $u\ge b+2$. If $s\le a$, there are s piles with K copies and $a-s$ with $K+1$. With $2s$ units all reach $uK+2$. If $s>a$, every current H count is at most K. Now $w\ge a+u(s-b)\ge 2a+u(s-a)$ since $a\ge b+1$, using $u(a-b)\ge a$ for $a\ge b+1$, $u\ge b+2$. This is enough to fill all loads to $uK+2$. Thus $s\le b$ and $w<2s$. At the earlier state $b-s$ piles had $K+2$ H and the other $a-b+s$ piles had $K+1$. Each of those latter piles needed a unit. Therefore $w\ge a-b+s$ and $a<b+s\le2b$.

Now move **another** $x=t+b-2-y$ H to B. By (2') and $y\ge2b$, $0\le x\le t-b-2\le b-2$, using $t\le u\le a+1\le2b$. Also $s+x\le t-2\le a$. Allocate B one pile with $K-1$ H and t Y, $x+1$ piles of $K+1$ H, and $b-x-2$ piles with K H and one Y. B has its prescribed inventory, minimum size at least $K+1$, minimum cost at least $vK$ and maximum trim at most $vK$. In A give $a-s-x$ piles $K+1$ H and $s+x$ piles K H. Distribute w units evenly over the latter, at most two each. The A piles are internally EFX because the unit counts on the lower piles differ by at most one and the pure higher piles trim to $uK$. The A maximum trim is at most $uK+1$, and every A pile costs B at least $vK$. The cross comparisons follow.

### Few Y, $y<2b$

Equation (2') forces $c=b-1$, since $c\le b-2$ would require at least $b+t$ units. Thus $b+1\le y<2b$. Now B has K H in every pile and maximum trim $vK+1$. A current minimum above $uK$ suffices.

If $N>aK$, put $j=N-aK$. For $j>a$ the minimum after removal is at least $u(K+1)$. For $1\le j\le a$, rejection requires $w\ge a-j+1$, since otherwise only the $a-j$ lower piles receive at most one unit each and $T_A^{old}\le uK$. This fills all $a-j+1$ new lower piles at least once, as desired.

Suppose $N\le aK$. Put $L=uN+w-auK$. Every old A load was at least $uK+1$. All have a unit since no old H count exceeds K, and at least one load reached $uK+2$. Hence $L\ge a+1\ge u$. If $L\ge a+u$, greedy filling after removing one H gives every pile at least $uK+1$. We may therefore take
$$
a+1\le L\le a+u-1.
$$

* If $N\ge K+1$, go back to the previous B allocation. Its bare seed of size K bounds its maximum trim by $vK$ and its minimum size is K. Give A one pure pile of $K+1$ H and distribute all remaining H with at most K per pile. Fill the other piles to $uK$ using units, with the remaining $L-u\in[0,a-1]$ units placed singly. This is internally EFX, with maximum trim at most $uK$ and minimum cost to B at least $vK$.

* Suppose $1\le N\le K$. Put all $N-1$ remaining H on one A pile, and fill all A piles to $uK$, with $L-u\in[0,a-1]$ units placed singly afterwards. This is internally EFX with maximum trim at most $uK$. It gives B the required lower bound on each pile if $u-v\ge1$, since each pile contains at most $K-1$ H and a full $uK$ pile with h H is worth $vK+(K-h)(u-v)$ to B even pricing every X at one. For $u-v<1$, (I) implies $a\ge2u-b-2\ge u$, so there is at least one extra unit. If $K(u-v)\ge1$, give one extra to the pile holding all H. The other piles already suffice.

It remains to handle $N\le K\le p$. In particular $u=t$, $b\ge N+1$ and $a\ge(N+1)u-b-2$. Keep the last A construction if there are at least $a-(L-u)$ copies of X, placing one on each pile without an extra. Each has room since it holds at most $K-1$ H. This adds $v-1>1$ to the lower bound in B's view. In all remaining cases there are fewer than a copies of X.

If $y\ge u$, retain the constructed A piles, requiring only their weaker lower bound $vK$. In B take one pile with $K+1$ H, one with $K-1$ H and u Y, and $b-2$ with K H. Give the remaining $y-u$ Y singly to the last group, possible because $u\ge b+2$. B now has minimum size at least K, minimum load at least $vK$, and maximum trim at most $vK$.

If $y<u$, give **all** H to B along with $u-y$ copies of D. This is possible since
$$
w-auK=L-uN\ge a+1-uN\ge u-b-1\ge u-y
$$
and fewer than a units are X. B receives N pure piles with $K+1$ H, one with $K-1$ H and all y Y plus $u-y$ D, and $b-N-1$ with K H. Its minimum cost to A is at least $uK$, its minimum own cost at least $vK$ and its maximum trim at most $vK$. There remain between $auK$ and $auK+a$ units for A by the bounds on L and $N\ge1$. Balance them by count. The A maximum trim is at most $uK$, while its minimum cost to B is at least $uK$. This proves the desired comparisons. Every repair respects the fractional cut since all Y remain in B, all X in A, and D goes to B only when no H remains in A.

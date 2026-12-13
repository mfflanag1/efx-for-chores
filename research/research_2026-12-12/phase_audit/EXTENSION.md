# Fixed populations above two

Proposed extension, 12 December 2026. This is new work by the reviewer and needs a separate adversarial audit. The notation and the unaltered parts of the transfer scan are those of the parent PHASE_NOTE.md. All statements below concern distinct ratios $u>v>2$. Write $t=\lceil v\rceil$, $g=\lfloor v\rfloor$. The population of the higher-ratio group is $a$.

**Claim.** For $b=1$ or $b\ge t-1$, every inventory has EFX and fPO exactly when
$$
a\ge t-1, \qquad u\ge t.
$$
This covers every split for $2<v\le3$. For $2\le b<t-1$ the same two necessary conditions hold, and $u\le a+1$ is also necessary. Sufficiency in that remaining strip is open here.

## Obstructions

1. If $u<t$, give $b+1$ H and $at-1$ D. With all H in B, some B trim is at least $v$ and some A cost to B is at most $t-1<v$. Otherwise A gets all D and some B pile has at most one H. Thus A trim is bounded by $u$, permitting at most $t$ D per pure D pile and at most one D on any pile holding H. Capacity is at most $(a-1)t+1<at-1$.

2. If $a<t-1$, take $a+b-1$ H, one Y and $a+1$ D. With at most $a-1$ H in A, all Y are in B and B holds at least $b$ H. Some B trim is at least $v$, but some A pile has only D, worth at most $a+1<v$. With at least $a$ H in A, all D are in A and B has a pile of size at most one. Hence $T_A\le u$. No A pile can have two expensive chores. Such a pile would force all A loads to be at least $u$, impossible since another pile would have no expensive chore and $a+1<u$. For the last assertion, if the total number of expensive chores in A exceeds $a$, some B pile is empty, which forces $T_A=0$ and is impossible. So every A pile has one H and room for just one D.

3. If $2\le b<t-1$ and $u>a+1$, use $a+b-1$ H, $b+1$ Y and $a+1$ D. If A has no H it has no Y and some A pile is worth at most two to B, but $T_B\ge v$. If A has between one and $a-1$ H, B has all Y and at least $b$ H, and A has all D. No B pile can be pure Y, since a double H elsewhere would have trim at least $v>b+1$. Hence one B pile has H and at least two Y, giving $T_B\ge v+1$. For $s\ge1$ pure D piles in A, at least $a-s-(s-1)$ A piles have exactly one H. Reaching $v+1$ in B's view requires at least $s(t+1)+a-2s+1>a+1$ D. Finally, with at least $a$ H in A, B holds at most $b-1$ H and at most $b+1$ Y. If all its piles have size at least two, all must be pairs with some YY and some H-bearing pair. This violates internal EFX since $v>2$. Thus $T_A\le u$. Any doubled expensive pile forces every A pile to contain an expensive chore because $u>a+1$. If there is no doubled pile the same conclusion follows by counting H. Each pile can then have at most one D, impossible.

## Sufficiency

Assume $u\ge t$, $a\ge t-1$ and $b=1$ or $b\ge t-1$. As in PHASE_NOTE, transfer Y, H, D, X in order. At each state use the usual greedy A schedule. Stop when $T_A$ is at most B's minimum cost to A. Use the ordinary B schedule for Y. At H use the schedules specified below. At D append units greedily to the chosen B schedule, preserving internal EFX. At X recompute the ordinary B schedule. For this last step the previous B minimum $m_B$ gives a bound independent of how the former schedule was formed. Internal EFX bounds each old pile by $m_B+v$, so after adding one X the average is at most $m_B+v$. The old B pile worth less than $Q$ to A in the note has at most $Q-1$ items, so $m_B+v\le vQ$. The Y and D proofs otherwise carry over verbatim. The price cut is unchanged.

### A's side of an H step

Suppose the preceding rejection gives $T_A^{\rm old}>uK$ for an integer $K\ge0$. Every new A pile costs B at least $vK$. To prove this, follow lines 49–59 of the note with $N,h,L,s,C,E,w$ as there. For $N>aK$ the assertion follows immediately. Otherwise use
$$w\ge(a-s)C+sE+1.$$
A deficient low pile would have $z\le t(L+1)-1\le C+t-2$ units. Other low piles have at most $z+1\le E-1$ and high piles at most $tL\le C-1$, by internal EFX. Thus the excess over $(a-s)C+sE$ is at most $t-2-(a-1)\le0$. A deficient high pile requires $L\ge1$ and $z\le tL-1\le C-2$. Other high piles have at most $C-1$. Each low pile has at most
$$z+1+\lfloor u\rfloor\le tL+\lfloor u\rfloor\le\min(E-1,C+t-1),$$
using $(\lfloor u\rfloor-t)L\ge\lfloor u\rfloor-t$. Pair the deficient high with one low. The excess is at most $-2+(t-1)-(a-2)\le0$, again a contradiction.

We will also use the stronger observation that if the **new** minimum A load exceeds $uK$, every new A pile costs B at least $vK+1$. A pile with $K-d$ H for $d\ge0$ has at least $td+1$ units, and more than $K$ H suffices alone.

### B's side of an H step

Let the old B inventory consist of $qb+c$ H, $0\le c<b$, and $y$ Y. For the moment assume the old B schedule was greedy. It has $q$ complete H rounds and $c$ piles seeded with one further H. Denote its minimum size by $K$. Let $G$ be the new greedy B schedule with $c+1$ seeds, allowing $c+1=b$. If its trim is at most $vK$, use it. Otherwise every pile of $G$ costs strictly more than $vK$ by internal EFX.

A shortest old unseeded pile would force all old sizes at most $K+1$ by internal EFX after subtracting the $q$ full rounds. This is impossible by the total-size argument of PHASE_NOTE line 47. In particular $c>0$ and $b\ge2$. A shortest old seed has $Q=K-q-1$ units. Old seeds have at most $Q+1$ units, old nonseeds at most $g+Q+1$. New seeds need at least $\lfloor vQ\rfloor+1$ units, nonseeds at least $\lfloor v(Q+1)\rfloor+1$. For $Q\ge1$, every unchanged position needs at least one extra unit, the shortest seed at least two extra, and the changed nonseed can save at most one. This is impossible. Thus $K=q+1$ and
$$c+2+(b-c-1)(g+1)\le y\le c-1+(b-c)(g+1). \tag{2}$$
The lower bound uses the new minima just given and one more unit because equality at the sum of those minima gives trim at most $vK$.

* If $y\ge c-1+(b-c)t$, replace $G$ by a schedule with one pile of $q+2$ H, $c-1$ piles of $q+1$ H and one Y, and $b-c$ piles of $q$ H with between $t$ and $g+1$ Y. Such a distribution exists by (2). Minimum cost to B is at least $vK$, trim at most $vK$, and minimum size at least $K+1$.

* Otherwise $G$ has trim at most $vK+1$. Indeed a larger trim would force every new seed to have at least two units and every new nonseed at least $g+2$. The required sum $2(c+1)+(b-c-1)(g+2)$ is at least $c-1+(b-c)t$ because $b\ge t-1$. If $y\ge(b-c)t$ and $T_A^{\rm new}\le uK$, use the preceding replacement with exactly $t$ Y on the nonseeds and the remaining Y placed singly on seeds. Its minimum size is at least $K$, so the scan stops. If $T_A^{\rm new}>uK$, internal EFX gives the stronger A minimum observation above and $G$ works for the B inequalities.

* The only outstanding case is $y<(b-c)t$. By (2), $c\le t-3$ and $y\ge b+1+(b-c-1)(t-1)\ge2b+1$, using $b\ge t-1$. Consider the earlier state with exactly $qb$ H in B. Its B schedule was greedy, since a replacement on reaching that state would require $y\le b+g-1\le2b$ by (2) applied with $c=b-1$. Its minimum size was at least $q+2$. A therefore rejected with all its loads above $u(q+2)$. Removing $c+1\le a$ H from A decreases the final minimum by at most $u$. Indeed the sorted H loads change by at most one H coordinatewise, and the unit placements preserve that bound as in PHASE_NOTE line 37. The stronger A minimum observation applies, so use $G$.

If the preceding schedule was itself a replacement, its partial variant already stopped. For a full replacement from old parameters $q,c$ in (2), the next greedy schedule has trim at most $v(q+2)$. If $c+2\le b$, a larger trim requires at least $b(g+1)$ Y, contradicting (2). If $c=b-1$, a larger trim requires at least $1+(b-1)(g+1)>b+g-1$ Y, again impossible. Thus after any continuing replacement use the greedy schedule on the very next H step. The A-side bound with $K=q+2$ is sufficient there. This exhausts the possible steps.

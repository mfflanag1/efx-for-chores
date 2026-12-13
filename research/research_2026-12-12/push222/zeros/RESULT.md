# Strong EFX at any common positive ratio in a restricted two-type family

Let $a,b\ge1$, $n=a+b$ and $r\ge1$. Each type's costs lie in $\{0,1,r\}$. Among chores positive for both types write H, X, Y, D for columns $(r,r),(1,r),(r,1),(1,1)$, with counts $H,x,y,d$. The five remaining columns have at least one zero. Write $h=H\bmod n$. An owner receiving a zero must be envy-free under strong EFX.

**Theorem.** If $h=0$, a strong EFX allocation exists for arbitrary $x,y,d$ and arbitrary counts in **all five** zero columns. The construction is polynomial in the explicit inventory and the bit length of a rational ratio. It also proves existence when $h>0$ under either of the following sufficient tests.

1. Split the $h$ common expensive chores between A and B, giving A all X and B all Y. Some split, scheduled greedily within each group, has an envy-free owner in both groups.
2. With all $h$ chores on B and all X on A as above, A's least own load exceeds A's least cost of a B pile. Or the transposed test holds.

When $h=0$ the tests exhaust possibilities because there is a single split. When $h>0$ these tests do not cover everything. For example neither test passes at $(a,b,r,h,x,y)=(2,2,4,3,3,3)$. This is a limitation of the tests.

## Proof

Set aside complete H rounds. Their restoration adds the same amount to all piles in each view and cannot reduce a nonempty owner's minimum item cost. Set aside common zeros until the end. An envy-free agent can receive them all. If none exists, each type finds its cheapest piles in the other group, so exchanging two such piles makes both recipients envy-free without affecting any other owner.

An **anchor** is an owner whose bundle is globally cheapest in its own view. Schedule each group by decreasing own cost, breaking ties consistently, each time appending to a least-loaded pile. This gives internal EFX since each owner's last placement was a cheapest item and was placed at the group's then-minimum. Appending one unit to a least-loaded pile preserves internal EFX. Recomputing a schedule with one more expensive item raises the minimum by at most $r$. Indeed, before units are appended the sorted expensive loads grow coordinatewise by at most $r$, and appending a unit to the smallest load and sorting preserves coordinatewise comparisons and commutes with uniform shifts.

### A separated allocation with two anchors

Suppose that each group is internally EFX, both have anchors, and every pile costs its owner no more than it costs the opposite type. This applies to test 1. Let $Z_A$ denote the items free only for A and $Z_B$ those free only for B, either set possibly empty. With no D remaining, give each group its own free items on an anchor. Neither recipient's own load grows, and comparisons only improve.

With $d$ remaining D, try $p=0,\ldots,d$ units on A and $d-p$ on B, appending greedily in a fixed order within each group. If both have anchors at any split, finish as above. Otherwise B lacks an anchor at $p=0$ and has one at $p=d$, because the opposite property holds for A at those endpoints. Consider the first step at which B has an anchor. Denote the two A minima before and after by $A_0,A_1$ and the two B minima by $B_1,B_0$, respectively. In the step, one unit is removed from B's last recipient and added to A's next recipient. Then
$$
A_0<B_1\le B_0+1,\qquad B_0<A_1\le A_0+1.
$$
The strict comparisons follow from the missing anchors and the fact that each pile costs its owner weakly less. Before the step A has an anchor, and after it B does. After the step B's last recipient is at load $B_0$ and every other B pile costs at least $B_1$ in either view. The analogous observation before the step applies to A's next recipient.

If only $Z_B$ is nonempty, use the later split and give it to B's last recipient. Every B pile now costs A at least $B_1$, while all A trims are at most $A_0$ by the last append. The earlier split works symmetrically if only $Z_A$ is nonempty. If both are nonempty, use the later split when $A_1\le B_1$ and the earlier otherwise. The same assignment now supplies an anchor for the opposite group too, which can receive its own free items. If both sets are empty, use the later split when $A_0\le B_0$ and the earlier otherwise, again comparing the post-append trims to the old minimum. This proves the first case.

### One group begins with only native units and lacks an anchor

Use test 2 in the stated orientation. A starts with $x$ items X. B starts with $h$ items H and $y$ items Y. Put $\alpha=\lfloor x/a\rfloor$. Append D one by one to B's cheapest pile until A gains an anchor or the D are exhausted. If a step gives A its first anchor, immediately before it some B pile cost A less than $\alpha$, so B's own minimum was below $\alpha$ as well. More precisely the pile had at most $\alpha-1$ items, so B's minimum was at most $r(\alpha-1)$. After appending the unit it is at most $r\alpha$, and B has an anchor. Apply the preceding construction to the remaining D.

Otherwise transfer X from A to B one at a time, recomputing both schedules after each step. With $z$ X left on A the A minimum is $\lfloor z/a\rfloor$ and all A trims are at most $\max(0,\lceil z/a\rceil-1)$. All A piles consist only of X.

* **Some item of $Z_A$ costs B exactly $r$.** Stop at the first state where A has an anchor. Just before the last transfer, A's minimum was $q>0$ and some B pile cost A less than $q$. This pile had at most $q-1$ chores and the new B minimum is therefore at most $rq$ by the schedule bound. Every new A pile has at least $q$ X except possibly one with $q-1$ X. Assign all of $Z_A$ to a smallest A pile. It is an anchor and the possible deficient pile is now worth at least $rq$ to B. Thus B also has an anchor, which can receive $Z_B$.
* **All items of $Z_A$ cost B one, or $Z_A$ is empty.** Stop as soon as A's trim bound is no larger than A's least cost of a B pile, including the initial state. At a positive transfer let $z$ be the pretransfer X count on A and $q=\lceil z/a\rceil-1$. As above, B's new minimum is at most $rq$ and the new A piles each have at least $\lfloor(z-1)/a\rfloor=q$ X. At immediate success a B pile costs A less than $\alpha$ by hypothesis after the D stage, so B's minimum is already at most $r\alpha$. Either way the positive allocation is EFX and B has an anchor.

In the second case, if A already has an anchor, assign the free items to their respective anchors. Otherwise give the items of $Z_A$ one by one to a B anchor while B has one. All B-owned items have positive B cost, so the appended unit preserves EFX. A's entire cost vector is unchanged. If B loses its anchor, both groups now find their cheapest piles in the opposite group. Exchange one pair of such piles, yielding two anchors. All remaining free items can now be assigned directly. If B never loses its anchor it receives $Z_B$ after all of $Z_A$ has been placed. This completes the proof.

## Independent positive ratios

**Corollary.** The conclusion for $h=0$ holds for independent ratios $r_A,r_B\ge1$ after normalizing each type's own positive minimum to one. Here the columns H, X and Y mean $(r_A,r_B),(1,r_B),(r_A,1)$ respectively, with analogous columns when one row costs zero.

Indeed, the complete H rounds add a uniform maximum in each row. The residual separated piles contain just the owner's native items and D, all costing one to the owner and at least one across the groups. Thus the two-anchor argument is unchanged. In the second test with A overloaded, every appearance of $r$ in the transfer estimates refers to B's costs of X or an item of $Z_A$, or the effect on B's schedule. Use $r_B$ throughout those estimates. The A-side step needs only the fact that every positive item costs A at least one. Transpose the argument when B is overloaded.

## Exact computational checks

Run `python3 -B extension.py` with assertions enabled. The implementation omits common zeros, which are covered by the final insertion argument. It checks inventory and every literal single-chore deletion with integer-scaled costs. The deterministic grid uses four splits, five ratios, $0\le x,y<8$, $0\le d<4$, one full H round and five zero-column profiles. All 25,600 passed. Of 12,000 additional seeded trials with residual H allowed, 11,810 satisfied a sufficient test and passed. The remaining 190 cases were outside the algorithm's scope. A further 6,000 seeded trials of the independent-ratio corollary passed. Branch counts are in `extension.log`. This is a regression check by the author, without an independent audit.

The separate exploratory `anchor.cpp` searches for a positive EFX allocation with an A anchor. Its partial `anchor.log` records 775,515 successful searches through the completed block $n=9,m=31$. The search was stopped before its planned larger blocks. No claim about all positive instances follows from this run, and the proof does not use the search.

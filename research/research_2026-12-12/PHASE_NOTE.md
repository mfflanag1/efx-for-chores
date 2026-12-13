# A candidate classification for EFX and fractional efficiency

Research note, 12 December 2026. **Provisional.** This is a proof proposal with local exact checks, separate from the reviewed JAAMAS manuscript and the submitted TCS note. It needs independent adversarial review and a priority check. No conclusion here transfers an earlier audit to these new arguments.

## Quantifiers and statement

Write $u=r_A>v=r_B\ge1$ after relabelling the types. Do not assume a size ordering. There are $a,b\ge1$ agents and any finite nonnegative inventory $(H,X,Y,D)$, with cost rows $(u,1,u,1)$ and $(v,v,1,1)$. Call a pair **universally compatible** if every such instance, over all populations and inventories, has an EFX and fractionally Pareto optimal allocation.

**Proposed theorem.** For distinct ratios, universal compatibility holds exactly when
\[
 [v,u]\cap\{1+1/j:j=1,2,\ldots\}\ne\varnothing .
\]
On the diagonal, the separate manuscript's Theorem 19 and Proposition 15 give universal compatibility exactly through three. For unequal ratios with $u\le2$, the criterion above is exact even for each fixed positive split $(a,b)$. When both unequal ratios exceed two the universal statement is negative. We do not classify every fixed split there.

For example, at $u=19/10,v=9/5$ give two agents three H and three D to divide. If A takes an H, fPO forces it to take all three D. Its trimmed cost is at least $u+2>2u$. If A takes no H, B's trimmed cost is at least $2v>3$. Both choices violate EFX. This uses only two chore classes. In contrast, a pair straddling $3/2$, such as $(8/5,7/5)$, satisfies the proposed universal criterion.

## Efficiency and the negative direction

For a chore $e$ put $\rho(e)=c_A(e)/c_B(e)$. An allocation is fPO exactly when the largest ratio held by A is at most the smallest held by B, with empty sides imposing no bound. Indeed, an inversion permits exchanging sufficiently small fractions of two chores to keep one owner's cost fixed and strictly reduce the other's. Conversely a positive cut $\lambda$ between the two sets gives weights $1,\lambda$ on A and B. Assigning each item to a type minimizing its weighted cost minimizes the total weighted cost even among fractional allocations.

The ratios of X, D, H, Y in that order are $1/v,1,u/v,u$. This argument only characterizes fractional efficiency. In particular an inversion can admit a fractional improvement without an integral improvement.

If the interval misses all the stated points, choose $k\ge1$ so that
\[
 kv>k+1,\qquad (k-1)u<k.
\]
For $v>2$ use $k=1$. Otherwise the interval lies strictly between consecutive points $1+1/k$ and $1+1/(k-1)$. In either case use one agent per type and $k+1$ copies each of H and D. If A takes no H, B's trimmed cost is at least $kv$, above A's cost to B. If A takes an H, A must take all D by the cut condition. Its trimmed cost is at least $u+k>ku$, above B's cost to A. This proves impossibility.

**Fixed splits for $k\ge2$.** Take $bk+1$ copies of H and $a(k+2)-1$ of D. If A takes no H, some B owner has at least $k+1$ H and some A bundle has at most $k+1$ D. This again violates EFX. Otherwise all D are in A, and some B bundle has at most $k$ H. Thus every A trimmed cost is at most $ku$. A pure D bundle has size at most $k+2$ because $ku<k+2$. A bundle with any H has at most $k$ D since $(k-1)u<k$. Total capacity for D is at most $a(k+2)-2$, one short. This proves failure for every split in each open band below two.

## Positive direction

Fix $t=1+1/j$ with $v\le t\le u$. In particular $v\le2$. Start with all chores in A and move them one at a time to B in the order Y, H, D, X. The cut condition holds throughout, even for equal item ratios. At every state, recompute each group's own schedule by assigning expensive chores first, then cheap chores, always to a least-cost pile. Use H before the unit chores in case of a cost tie, and prefer a pile with more H when assigning units in the H segment.

Write $T_G$ for the largest trimmed own cost in group $G$. Stop at the first state with $T_A\le\min_{P\in B} c_A(P)$, certainly reached by the end. Here $P\in B$ denotes a bundle held by a B agent. At state zero B has zero cost, so immediate success is safe. Otherwise consider the last step. We must prove $T_B\le\min_{P\in A}c_B(P)$.

Two elementary properties are used throughout. First, each group's schedule is internally EFX, since the last item entering each nonempty pile is cheapest and that pile had minimum load just before it entered. Second, adding one item of cost $p$ increases a group's final minimum by at most $p$. For a unit placement added last this is direct. For an extra expensive placement the sorted initial loads before the unit phase are bounded above by the old sorted loads plus $p$ in every coordinate. Each unit placement adds one to the first sorted coordinate and sorts again, preserving order between vectors and commuting with uniform shifts.

**Last transfer is Y.** If B previously held $z$ copies of Y, put $K=\lfloor z/b\rfloor$. B's new largest trimmed cost is $K$. The preceding rejection implies that every A load exceeded $uK$. After deleting the Y, every A load exceeds $u(K-1)$ by the minimum bound. Thus every A bundle has at least $K$ chores, as needed.

**Last transfer is D or X.** A previously held only unit chores in its own view. For its previous item count $z$, put $Q=\lceil z/a\rceil-1$. Rejection means some old B bundle cost A less than $Q$, so $Q>0$. After the transfer every A bundle has at least $\lfloor(z-1)/a\rfloor=Q$ items.

For D, B previously had only Y, H and D, each costing B at most what it costs A. Its previous minimum was therefore less than $Q$. Appending a unit at a minimum pile makes its trimmed cost the previous minimum and leaves other trimmed costs unchanged. Thus $T_B<Q$ and all A bundles cost B at least $Q$.

For X, the old B bundle costing A less than $Q$ had at most $Q-1$ items. The new B minimum is at most $v(Q-1)+v$. This suffices since every remaining A item is X.

**Last transfer is H.** B has H and Y. Let $K$ be its previous minimum bundle size. Its new largest trimmed cost is at most $vK$. To see this, the old greedy schedule has sizes differing by at most one. Indeed remove whole H rounds, then compare seeded (one H) and unseeded piles. A shortest unseeded pile of size $k$ bounds every size by $k+1$ through internal EFX. If a shortest pile is seeded, its cost is $v+k-1$. Each other seed has at most $k$ units by internal EFX. An unseeded pile cannot receive unit $k+2$ from load $k+1\ge v+k-1$ because a seed wins ties. The case $k=0$ is included by the unseeded argument. Restoring whole rounds preserves sizes up to a common shift. So the new total is at most $b(K+1)$. A new trimmed cost strictly above $vK$ would force every new pile to have at least $K+1$ items, hence exactly $K+1$. Every removal would then leave cost at most $vK$, a contradiction.

It remains to prove that every new A bundle costs B at least $vK$. A has only H and unit chores X,D. We may lower B's cost of every X to one for this lower bound. Before the step $T_A>uK$, because all B chores cost A exactly $u$. Let $N$ be the old number of H in A. If $N>aK$ every new A pile has at least $K$ H already. Otherwise let
\[
 h=\lceil N/a\rceil,\quad L=K-h,\quad s=ah-N,\quad
 C=\lfloor uL\rfloor+1,\quad E=\lfloor u(L+1)\rfloor+1 .
\]
There were $a-s$ high piles with $h$ H, and $s$ low piles with $h-1$ H. There are now $a-s-1$ high and $s+1$ low piles, also when $s=a-1$.

Each old A load exceeded $uK$, so each high pile had at least $C$ units and each low pile at least $E$. Each had a unit, and some trimmed cost exceeded $uK$, so the number $w$ of units satisfies
\[
 w\ge (a-s)C+sE+1. \tag{1}
\]

A deficient new low pile with $z$ units would have $z<v(L+1)$. Thus
\[
 z+1\le \lceil v(L+1)\rceil\le\min(E,C+1).
\]
The second bound follows from
$\lceil t(L+1)\rceil=\lfloor tL\rfloor+2$
for integral $L$ and $t=1+1/j$, together with $v\le t\le u$. Internal EFX bounds each other low pile by $z+1\le E$ units and each high pile by $z+1-u\le C$ units whenever it has a unit. The deficient pile itself has at most $C$. Summing contradicts (1).

A deficient new high pile would have $z<vL$, so $L\ge1$ and $z+1\le C$. Each other high pile has at most $C$ units. By internal EFX each low pile has at most $z+1+\lfloor u\rfloor$ units. This is at most $E$ since $z\le\lfloor uL\rfloor$, and at most $C+1$ as well. For $u<2$ the latter follows from $z+1\le C$. For $u\ge2$ use $v\le2$, so $z\le2L-1$ and
\[
 z+1+\lfloor u\rfloor\le 2L+\lfloor u\rfloor
 \le L\lfloor u\rfloor+2\le C+1 .
\]
The deficient high pile has at most $C-1$ units. Pair it with one low pile for a total of at most $2C$. The remaining $s$ low piles and $a-s-2$ high piles then give the same contradiction to (1). This finishes the H step and the proof proposal. The procedure checks at most $m+1$ states with two polynomial-time greedy schedules per state.

## Decision and reconstruction for an individual instance

For any rational ratios, equal or unequal, use the four columns above. Guess a cut among the column ratios, allowing ties on either side. Guess each observer's minimum cost $M_A,M_B$ among the costs of possible bundle count vectors. There are at most $(m+1)^4$ vectors and at most $(m+1)^2$ distinct costs per type. For an owner of type $G$ permit precisely the bundles that respect the cut, cost every observer $i$ at least $M_i$ and have $\tau_G\le M_G$.

Use a dynamic program on the next agent and the total count vector already allocated. Start at the zero vector, add any permitted bundle without exceeding inventory, and accept exactly when the final total equals inventory. Back pointers reconstruct an allocation. Soundness follows from the cut and the two minimum tests. Completeness follows by choosing any supporting cut and the actual minima of a solution. Even a direct implementation uses at most $O(n(m+1)^{12})$ vector transitions, with polynomial bit complexity per transition. This is for explicitly listed chores and agents. No strongly polynomial or succinct-input claim is intended.

For fixed numbers of agent and item types, the same minima method decides EFX alone without a cut. An additional observation for two types is that each EFX comparison is affine in its observer's ratio. The efficiency ordering changes only across the diagonal or at one. Hence the finite instance compatibility region can also be recovered in polynomial time by testing representatives of all cells, including lower-dimensional cells, of the vertical and horizontal comparison lines and the diagonal. Coefficients are bounded by the item count. This is a different question from a guarantee for every inventory.

## Test record and priority

Run `python3 -B phase.py`, `python3 -B transition.py` and `python3 -B decide.py` here, with assertions enabled. The matching JSON files are the local run outputs.

- 114,830 grid and 15,000 random positive tests passed direct removal and weighted-cost checks. The grid used ordered splits through five agents, at most $2n+2$ chores and ten specified pairs. The family tests exhausted 554,680 two-agent count assignments across 160 profiles, with no compatible allocation.
- 99,620 arithmetic checks covered the deficient-pile bounds. A separate capacity computation checked 1,472 fixed-split profiles in the open bands below two.
- The decision procedure agreed with direct labelled enumeration for 3,150 small instances. The comparison shares the efficiency and removal predicates from the test module. Two additional checks used the $(2,2)$ diagonal threshold example.

The runs are finite and by the same authoring session. They are not an independent proof audit. The negative phenomenon in general is known. [Aziz et al., Section 4](https://arxiv.org/pdf/2211.00879) already give incompatibility with two chore types. [Davidiuk, Dementiev and Ignatiev](https://arxiv.org/abs/2612.15762) study integral PO with two chore types. [He and Tao](https://arxiv.org/pdf/2606.08872) treat the common pair and more general costs. A dedicated literature search for antecedents to the precise ratio classification and the dynamic program remains necessary.

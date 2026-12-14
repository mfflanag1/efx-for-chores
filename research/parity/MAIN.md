# The inventory restriction disappears

Let $n$ agents divide $m=2n+s$ labelled indivisible chores. Costs are additive and drawn from the same positive pair, normalized to $1,r$ with $r\ge1$. An agent sees her cheap chores. Keep the cheap and high labels at a tie. Call an item visible if at least one agent sees it, and empty otherwise. For a group $A$ let $N(A)$ be the union of its cheap sets. Write
$$
 f(A)=|N(A)|-|A|,\qquad \lambda=\min_{A\ne\varnothing} f(A),\qquad
 |N(V)|=n+s+j
$$
for population $V$. The number of empty items is $n-j$.

**Theorem AH.** Assume $5\le s\le n$ and $\lambda\ge s-1$. For every $r\ge1$ there is a complete EFX allocation, meaning a partition into piles $X_i$ such that
$$
 c_i(X_i\setminus\{z\})\le c_i(X_l)\qquad
 (i\ne l,\ z\in X_i).
$$
There is a polynomial algorithm for rational prices and explicitly listed items. The agents may all have different cost rows.

The condition permits every feasible $j$, from $-1$ through $n$. With six agents and seventeen chores it suffices that every nonempty group collectively sees at least four more chores than members. Lower surpluses remain open here.

## The proof strategy

The earlier note AG stopped at $j=s-2$. The next value requires one four-item cheap pile and several triples in the previous construction. We instead select all the owners simultaneously by a matching in a general graph. If no perfect matching exists, the odd components of a maximizing deletion set reveal groups with enough private items to exchange across groups. The same argument covers the case of still more visible chores.

Sections 2 and 3 give the reductions and specify the earlier hand proofs used. Sections 4 to 11 prove the new matching and exchange result. The final section reports computational checks. No finite census enters the proof.

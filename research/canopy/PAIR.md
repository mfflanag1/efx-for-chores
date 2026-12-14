# Completing the one-item case

Suppose $j=1$ and the earlier search for (5) failed. By Section 18, take blocks $C,D$ in no common line with $f(C\cup D)>s+1$. The full population has surplus $s+1$. Among all groups containing $C\cup D$, the minimum is exactly $s+1$ since there is no common line. The minimizing groups are closed under intersection by submodularity. Their intersection $K$ is therefore a minimizer, strictly larger than $C\cup D$.

Take $x$ in $K\setminus(C\cup D)$, and let $H$ be her block. Choose any $u\in C,v\in D$. A group avoiding $x$ and containing $u,v$ can absorb $C,D$ without increasing surplus and still avoids $x$. It cannot then have surplus $s+1$ or less by the definition of $K$. This gives (5), contradicting the failed search.

## Verifying the two-owner construction

Take any $H,x,u,v$ satisfying the search in Section 17, whether obtained directly or via the contradiction. Start $x$ with two empty chores. Every nonempty item still has an observer among the participants. Apply Section 4 with $p=2$. If exactly one of the two agents lies outside every block, give that agent priority for the longer pile. The ordinary Hall inequalities hold by (5) and the same count as in Section 17 for groups missing a distinguished owner.

When $s\le2(h-1)$, restrict one slot of each distinguished agent to items outside $N(H)$. This protects $x$. We check Hall on an arbitrary subset of slots. Let $A$ contain exactly the owners with some unrestricted slot in the subset. We may include all their other slots without changing the neighborhood. Apart from these, there are at most two restricted slots of owners outside $A$.

* Each restricted slot has at least two choices by (3). Thus they fit by themselves. If $A$ is nonempty with neither owner, the surplus covers both. If both belong to $A$, use (5).
* If just one belongs to $A$, the extras including the other restricted slot number at most $2+\lceil s/2\rceil$. For $s\ge6$ this is at most $s-1$.

At $s=5$ the only possible shortage has $A$ tight and containing the longer owner $u$. The other owner $v$ then belongs to a block by the priority rule. By (5), adjoining $v$ to $A$ supplies at least four new neighbors. Her block shares at most three chores with $H$ by (3). Hence at least one new neighbor qualifies for her restriction, supplying the missing unit. This proves all required inequalities and closes $j=1$.

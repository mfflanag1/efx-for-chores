# Hall with two restricted slots

Continue Section 9 in the exchange case, so the ordinary agents receive no increments. In the slot matching, restrict one slot of each of $u,v$ to chores outside $N(B)$. Each of these slots has at least two eligible neighbors by (3).

Consider an arbitrary subset of slots. Let $A$ consist of owners with an unrestricted slot present in the subset. We may include all their other slots without changing the neighborhood because each of those owners already supplies her entire cheap set. Apart from these owners, the subset can contain only restricted slots of $u$ or $v$ outside $A$.

* If $A$ is empty, the two restricted slots fit by their individual neighborhood sizes.
* If $A$ is nonempty and contains neither distinguished owner, it needs at most $|A|+2$ slots including the two restrictions. This follows from $f(A)\ge t\ge2$.
* If both are in $A$, use (5).
* Suppose only $u$ is in $A$. Above the $|A|$ first slots the owner $u$ needs at most $1+\lceil t/2\rceil$ extra slots, plus at most one more slot from $v$. This fits for $t\ge4$, and also for $t=2,3$ if $A$ is not tight.

In the outstanding case $t\in\{2,3\}$ and $A$ is tight. It lies in the block of $u$. By (5) the set $A\cup\{v\}$ has at least three more neighbors than $A$. The block containing $v$ shares at most $t-1\le2$ chores with $B$ by (3). Thus at least one new neighbor is available to the restricted slot of $v$. It supplies the one potentially missing position. The same proof works with the two agents interchanged.

This proves Hall for the required matching. Every nonempty chore survives the omission of $x_B$ because each meets at least two blocks. Hence all nonempty chores are used. Each restricted slot is a chore missed by $x_B$. This completes Section 9.

## Proof of the core lemma

Section 3 treats $j=0$ and Section 4 treats a root at any positive $j$. Without a root, Section 6 covers $t=1$. For $t,j\ge2$ use Sections 5 and 6 if there is no good pair and Sections 7 and 8 otherwise. Sections 9 and 10 cover the remaining $j=1$ case. All piles are nonempty and the deletion bound in Section 2 holds throughout. Strict surplus guarantees a root when $j>0$. If also $t>(h-1)j$, then $t>j$, and Section 4 leads to a construction with no singleton exchange. This proves the lemma and Theorem AC.

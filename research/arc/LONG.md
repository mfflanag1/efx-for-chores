# Long piles and a single visible mark

For $l=2,3$ test for one cheap item per owner plus $6/l+1$ extras on each of $l$ active owners $A$, namely two fives or three fours. Equivalently test
$$
              M(Z)\le |Z|+(1+6/l)|Z\cap A|\qquad (Z\subseteq V). \tag{6}
$$
This is Hall by complementation. At $l=1$ use a universal observer as active. Put $H=\lfloor r\rfloor$. Apply the long pile rules of AG Section 4 with six increments. If $6>Hl$, move $6-Hl$ increments from the long piles, retaining length $H+2$ there, to distinct ordinary owners. With one universal observer Hall holds since at most four extras remain outside her. With two active owners this shift occurs only for $H=2$. A set with no active owner now needs at most two extras. A set with one needs at most five, and if it needs five it has at least three members. For size three it sees at least $13-5=8$ items and for size four at least ten. A set with both uses the original bound.

When $6\le(H-1)l$, replace ordinary singles by empty items and use singleton exchange. Long piles leave at most $r$. Otherwise append an empty item to each ordinary pile. In this direct case the integer $H$ is at most $6/l$, and without a shift equals $6/l$. Long piles therefore have length $H+2$ throughout. All deletions cost at most $r+1$ against piles worth at least $r+1$.

## Intersecting masks without a universal observer at index one

If two masks intersect only in $v$, choose them to leave at most four items confined to each $\{v,w\}$. No singleton mask exists. Only one such pair of owners can confine five by (5). If present use that mask and one original item missing $w$. Reserve the two items for $v$. The other four owners match two or three cheap slots each, leaving one spare to complete the triple at $v$. One or two owners retain twice their size in neighbors. Three see at least six by the choice of pair and all four see ten. One owner confines at most four and two at most six, sufficient with one spare. Finish with an empty item on each of the four other piles. Only the designated owner sees both reserved items, so the mixed rule applies.

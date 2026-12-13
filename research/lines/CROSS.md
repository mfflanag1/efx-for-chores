# Using private chores as the extra items

Suppose $j\ge2$ and there is no good pair. By Section 5 the $j+1$ blocks have $t-1$ common chores and one more private chore per block than members. Here common means seen by someone in each block. Within a block the rows can differ.

Set aside one private chore in each of $j$ blocks, leaving one block $B_0$ untouched. We claim that the remaining $k+t$ nonempty chores give balanced cheap bases, with one slot per agent and $t$ increments spread as evenly as possible. Choose the order so at least one increment lies in $B_0$.

**Hall check.** Every nonempty subset of one block touches at least one more private chore than its size, since there are at most $t-1$ common chores. Hence an agent group $A$ meeting $q$ blocks has surplus at least $t+q-1$ before setting anything aside. Count all neighbors supplied by its first block, then just private neighbors supplied by each further block. It loses at most $q$ neighbors, or $q-1$ if it meets $B_0$. In the former case it needs at most $t-1$ increments, and in the latter at most $t$. This proves the claim.

**Crossing the blocks.** In each of the $j$ blocks used for the reservations, some pile contains a private chore of that block. Indeed at least one remains, and all are assigned cheaply. Send the $j$ reserved chores around a cycle of these blocks, to one such pile per destination. Each of those piles contains private chores of two different blocks, so no agent sees the entire pile. Complete the other $k-j$ piles with one empty item each. Section 3 proves EFX. In particular, the argument works when $t>k$ and some bases have three chores.

If $t=1$, (3) makes block neighborhoods disjoint. Their sizes imply there are $j+1$ blocks. For $j\ge2$ there is no good pair, since any two blocks together have surplus two. When $j=1$ there are two blocks. Combine one private chore of each into one temporary item seen by the union of their observers. Every tight group is in one block and loses no neighbor. All other nonempty groups lose at most one. Thus one slot per agent and a second for any one agent fit. Expand the combined item and add one empty item per other pile. The expanded pile has its required cheap base and cannot be entirely cheap to anyone.

## The three private pairs

Take three agents, two chores cheap to everyone, a private cheap pair for each agent and one empty chore. Here $t=3$ and $j=2$. Two owners together see only six chores, whereas two cheap pairs plus all three increments would require seven. Set aside one chore each of owners 1 and 2. Give those owners one private and one common chore each, then the other's reserved chore. Owner 3 takes her private pair and the empty chore. This works simultaneously for all prices.

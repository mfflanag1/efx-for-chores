# Three missing empty chores

For $j=3$ the algorithm first handles the removals of Section 13, then tries any three disjoint pairs using Sections 10 and 13. Here we prove that if no such pairs exist then a graph starts. Section 6 rules out a final stall in this case.

Suppose no graph starts. If some singleton has rank $s$, or if there is no pair of rank $s+1$, Section 7 gives at least three groups. Take two items from each of three groups and pair them cyclically. We may therefore assume every singleton has rank $s-1$. Moreover each owner belongs to a pair of rank $s+1$, since otherwise Section 7 at that owner gives four groups.

Start at any pair of rank $s+1$. The two groups of Section 7 yield three pairs immediately if each has three or more private items. Otherwise one consists of a single agent $y$ with two private items. Take a pair of rank $s+1$ containing $y$ and repeat. We get another singleton $z\ne y$ with two private items since $y$ is in the new minimizing set.

Each of $y,z$ is tight by herself. Indeed removing an owner with two private items from a larger tight set would violate the minimum surplus bound. Thus each sees exactly $s$ chores and misses $n+3$ visible chores. Pair one private item of $y$ with one of $z$. Pair each remaining private item with a different visible item missed by its owner, avoiding the four private items throughout. This gives the required three pairs.

## Zero missing chores

At $j=0$, assign a cheap base of one slot per owner and $s$ further slots spread evenly, then an empty item per pile. Lengths before the empty item are at most three by the cap. If $s\ge n$ only the whole population needs all $s$ increments and $f(V)=s$. Otherwise choose two increment recipients not together in any tight set. This is possible since intersecting tight sets have tight union and the whole population is not tight. Any set needing all $s$ increments then has sufficient surplus. The remaining sets use $f\ge s-1$. Section 4 applies.

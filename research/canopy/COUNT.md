# Counting where the remaining items can be seen

Take two distinct planes through the uncovered $u$ of Section 17. Their union has surplus at least $s+2$ and their intersection at least $s$. By (4) equality holds throughout. The neighborhood intersection equals the neighborhood of the intersection. All plane intersections through $u$ lie in a single largest group $F$ of surplus $s$ through $u$, since such groups are closed under union. Each plane through $u$ contains $F$ by absorption at $u$.

Consequently each plane through $u$ has at least two items outside $N(F)$, and none of these items occurs in the neighborhood of a different plane through $u$. For $j=2$, items from two different such planes have disjoint masks, since a common observer belongs to some plane through $u$. Two items from each yield the two compressions of Section 13. For $j=1$, choose one item from each and a third missed by $H$. The first two can have no common observer outside $H$, contradicting the triple property of Section 16. This proves the claim. In either problem the blocks now partition $V$.

## A count around one block

Fix a block $C$. Partition the remaining agents into classes as follows.

* Each line through $C$ that extends $C$ gives the class consisting of its members outside $C$. Its surplus is $s$ and it is a union of blocks. Two such lines intersect exactly in $C$, since (4) forces their intersection to be tight.
* Each remaining block $D$ forms a class by itself. Every set containing $C,D$ has surplus at least $s+1$.

Suppose each class of the second kind satisfies $f(C\cup D)\le s+1$. Let $k=n-|C|$. There are $k+j+1$ nonempty items outside $N(C)$. In this inventory a line class $S$ sees $|S|+1$ items and a class of the second kind sees $|S|+2$. These counts follow by subtracting $|N(C)|$. In total there are at most $3k$ incidences between classes and these items.

For $j=1$, no item can touch only one or two classes. In fact, adjoining either class to $C$ leaves a proper group of surplus at most $s+1$, so it misses a nonempty item. The group is proper since two blocks cannot cover the agents, by pairwise intersection of masks and the fact that each block misses an item. A line is proper as well. Take one missed item for each class. Together with the original item they have no common observer. If fewer than three distinct items are used, the contradiction already holds for a pair. This would give at least $3(k+2)$ incidences, impossible.

Thus for $j=1$ some two blocks $C,D$ in no common line have $f(C\cup D)>s+1$. Section 19 treats this outcome. Section 20 gives the corresponding count for $j=2$.

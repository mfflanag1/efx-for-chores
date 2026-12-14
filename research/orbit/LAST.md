# Intersecting masks and algorithmic details

In the nonuniversal cases seek one pile made of visible items and three others with one empty item each. All piles have at least two cheap items for the owner, at most one high item, and size three or four. Each rival misses an item on each pile. Every deletion therefore leaves at most $r+2$ against piles worth at least $r+2$.

Assume every pair of visible items has a common observer and no observer sees all. Hence no visible mask is a singleton.

**Unique intersection.** Suppose two masks meet only at $v$. Choose such a pair to leave at most four items confined to each $\{v,w\}$. At most one of these sets confines five, since two would confine ten on three owners. If one does, take a copy of that mask and one of the original pair missing $w$.

Set the selected pair aside. On the three other owners match two or three cheap slots each, leaving one spare. A single owner retains at least two neighbors. Any two see all but at most four of the $s+3$ remaining items and all three see every remaining item. For item-side capacity one owner confines at most four and two confine at most six, allowing one spare. Give the spare to $v$ with the selected pair.

**Larger intersections.** Otherwise every pair meets twice. Every mask has at least three observers, since a two-element mask would force universal observers. All four possible three-element masks occur, as each owner is missed. Three distinct such masks have a unique common observer. Give her this triple. On the remaining owners every item reaches at least two, so any two owners see all $s+2$ remaining items. Each individual retains at least two neighbors for $s=6$. For $s=5$ she loses only two of the selected items, so also retains two. Any two confine at most six by the three-owner cap. Match all with two or three slots. Finish both cases with the three empty items.

**Running time.** Matching, augmentation, extraction of a maximizing barrier and selection of largest minimizing groups are polynomial by AH Section 12. Section 10 allows direct enumeration of at most three spares per group in at most four groups. The five-agent call can enumerate partitions on fifteen items, a fixed bound. All prices can be compared exactly.

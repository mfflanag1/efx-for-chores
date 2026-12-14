# Two graphs for the marked inventory

For AJ and the corollary at $r<2$ use the picking order in Section 2 of AH. In increasing order the first $s$ owners pick once, then everyone picks twice in two rounds, always taking a cheapest remaining item. The comparison there gives EFX and the pile size bound gives (1). Hereafter $r\ge2$.

**Singleton exchange.** Starting from partial EFX, a waiting owner has a singleton and a reserved cheap item. She trades her singleton for a cheapest pile in her view, possibly her own, then adds her cheap item. She leaves at most the previous minimum, at most $r$. A displaced owner has a singleton. Other owners see a permutation and one increase. Waiting owners still hold singletons.

**Mixed completion.** Another way to finish is to give some owners fixed cheap triples. All other piles have size two or three. Each has at most one high item for its owner. Require each of these owners to see at least one high item in every rival pile, including fixed triples. Then she leaves at most $r+1$ and every rival pile costs at least $r+1$. Fixed owners leave two. We use this comparison in Sections 5, 6 and 9.

## Two matching tests

At $j=s-1$ there are $n+2s-1$ visible items. Create one vertex for each, with no vertices for empty items. Each ordinary owner has three copies adjacent to all items she sees. Join the last two copies by an edge. Thus in a perfect matching she gets one or three cheap items.

* In a marked test give one nominated owner four copies without internal edges. A perfect matching gives her four items and gives $s-2$ others triples. Exactly $n-j$ owners have cheap singles. At $2\le r<3$ append one empty item to each single. These owners leave $r$ and the long piles cost at least three. Long piles leave at most three against piles costing at least three. At $r\ge3$ replace each single by an empty item and restore the singles by singleton exchange. Initial deletions leave at most three. This proves (1).
* In the second test keep everyone ordinary and add one dummy adjacent to every visible item. A perfect matching gives $j$ triples and one spare item matched to the dummy. Give the spare to anyone seeing it. A triple would become a successful marked test. Otherwise we have a **paired assignment**, consisting of one cheap pair, $j$ cheap triples and cheap singles elsewhere.

If any marked test succeeds we are done. A failed test has a useful deletion certificate. We will call a mark isolated when all its copies survive as isolated vertices of the chosen certificate.

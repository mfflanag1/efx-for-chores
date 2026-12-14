# Grouping the triples

In the certificate for $w$ the two missed copies are isolated. Every other odd component receives one crossing edge, every even one none. A deleted owner must hold a triple, since a single would require an edge between two deleted copies. Each of her items is isolated or comes from a distinct component. Hence no owner outside $T$ sees her entire pile. Keep all these triples fixed.

Every other triple contains at least two stock items of its own component. Indeed it can hold at most one deleted item. Each component has at most one deleted item assigned anywhere in it. If there are $b$ triples in a component other than the isolated $w$, the number of items assigned to its members is $|A_i|+2b$. At most one item crosses its boundary, so
$$
                 2b\le e_i+1 .
$$
As $w$ is isolated we have $d\ge t$, and (3) gives $h+\alpha+F=2$. Thus no component has more than $3-h$ triples. There are $j-h>3-h$ unfixed triples, so at least two components have triples.

## A change of holder

Think of the $j-h$ unfixed triples as positions. Each position has a current holder and three cheap items. At a position one can give two items to a single owner seeing both. She keeps her own item as the third. The previous holder keeps the remaining item as a single. The pair and fixed triples do not change. Any two of the three include stock, so the new holder belongs to the same component. In every new assignment the same saturation count still holds.

Different positions can be treated independently. To see this, start each from the original assignment and consider the owners reachable at that position by successive changes there alone. These sets are disjoint. Otherwise take paths to a common owner minimizing total length. An original triple owner cannot be reached by another position acting alone. Up to their final changes the paths use disjoint owners and therefore disjoint items, so the two prefixes can run together. The common single then sees two items at both positions. Changing her into a triple owner at one position contradicts Section 6 at the other.

In particular, local states attained individually at different positions can all be realized together. Each change affects only the original items of its participating owners.

# Three choices of graph

Make one vertex per visible item. An ordinary owner has three copies, all adjacent to every item she sees, with one internal edge joining the last two copies. In a perfect matching she takes one or three items. A marked owner has the specified number of copies and no internal edge. The graphs all have even order.

| Marked owners | Cheap piles in a perfect matching, besides singles |
|---|---|
| None | $s-1$ triples |
| One with five copies | One five and $s-3$ triples |
| Two with four copies each | Two fours and $s-4$ triples |

In the last row there are exactly $n-j$ singles. At $2\le r<3$ append one empty item to each. Every owner leaves at most three against piles costing at least three. At $r\ge3$ start the singles with empty items in place of their cheap items. Each long pile leaves at most three against piles costing at least three. Finish by singleton exchange.

## How a failure constrains other assignments

Use the [Tutte–Berge formula, Theorem 2.1 in Goemans's notes](https://math.mit.edu/~goemans/18433S15/matching-nonbip-notes.pdf). The number of vertices missed by a maximum matching is
$$
             \Delta=\max_S\{o(G-S)-|S|\},
$$
where $o$ counts odd components. On failure $\Delta\ge2$. In a maximizing set restore any partially deleted owner one copy at a time. If any neighboring item survives, all surviving neighbors are connected via a remaining copy. Otherwise the restored copy meets at most one vertex. Each restoration loses at most one odd component, preserving optimality.

**Saturation.** For any maximizing set and any maximum matching, each deleted vertex is matched into a different odd component. Those components are then fully covered. Every other odd component has just one missed vertex, and every even component is fully matched internally. These are the equality conditions in the lower bound on missed vertices. In particular, a component with a missed vertex cannot have any matching edge to the deleted set.

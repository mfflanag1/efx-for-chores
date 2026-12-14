# Deletion certificates

Use the [Tutte-Berge formula, Theorem 2.1 in Goemans's notes](https://math.mit.edu/~goemans/18433S15/matching-nonbip-notes.pdf). The number of vertices missed by a maximum matching equals the maximum of $o(G-S)-|S|$, where $o$ counts odd components. Both graphs have even order, so a failure has maximum deficiency $\Delta\ge2$.

Take a maximizing deletion. Normalize it to delete whole owners by restoring partial deletions. If any adjacent item survives, all such neighbors are connected via a surviving copy. Otherwise a restored copy meets at most one other copy. Each restoration costs at most one odd component. Write $T$ for the deleted owners, $h=|T|$, and $D$ for the deleted items, $d=|D|$.

The dummy, if present, must be deleted. Otherwise all surviving items and their neighbors are connected. The ordinary owners $U$ without surviving neighbors contribute one odd component apiece and $d\ge |U|+s-2$ if $U$ is nonempty. Even allowing another odd component gives deficiency below two.

**Saturation.** In any maximum matching, each deleted vertex is matched into a different odd component. Such components are covered completely. Every other odd component has one missed vertex and even components are fully covered. Indeed these are the equality conditions in the count giving the deficiency lower bound.

## Component counts

Put $t=s-2$. Set aside $I\le3h$ isolated items confined to $T$. No deleted item is confined to $T$, since its restoration would increase deficiency. In the remaining incidence graph let $(A_i,B_i)$ be the owner and item sets per component, counting an isolated owner as one component. Put $e_i=|B_i|-|A_i|$. Then
$$
 \sum e_i=2t+3+h-d-I,\qquad
 \Delta=I+\sum(e_i\bmod2)+\eta-3h-d. \tag{2}
$$
Here $\eta=-1$ for the dummy test or a deleted mark. A surviving mark contributes $\eta=3$ when isolated, and otherwise $\eta=1$ for even excess in its component or $-1$ for odd excess. These corrections follow by counting copies, including the ordinary isolated owner's single vertex and separate edge.

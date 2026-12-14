# Finishing a perfect matching

In the ordinary case retain the matched cheap slots and offer up to three per agent. We may augment the matching to cover every visible item since $M(Z)\le3|Z|$ is precisely the required item-side Hall bound. Each augmentation preserves previously covered slots. There are now at least $s$ triples.

While there are more than $s$ triples, start from all triple owners. Follow held items to agents who see them, using all reachable owners. If no single is reached, the reached owners $Z$ hold at least $2|Z|+s+1$ items, all internal to $Z$. This violates the other cap. Transfer along a shortest path to a single, moving one cheap item along each edge. The intermediate sizes are unchanged. One triple and one single have become two pairs. Stop with exactly $s$ triples, $j-s$ pairs and $n-j$ singles.

## Empty items and the price

In the ordinary case reserve each singleton's cheap item and replace it with one empty chore. Every cheap pile leaves at most two, and every rival pile costs at least two. Restore the reserved items by singleton exchange. In the marked case the same proof works for $r\ge3$, with three in place of two. This handles all the empty chores.

In the marked case at $2\le r<3$, simply add an empty item to each cheap singleton. Each such owner leaves at most $r$ and sees all cheap triples or quadruples at cost at least three. Each owner of a cheap triple or quadruple leaves at most three, and the short piles cost at least $r+1$. This gives EFX.

## A comparison for the rest of the proof

A different sufficient condition is to start with one or two cheap chores per owner and add one item to every pile, ensuring that every other agent misses some item there. Every deletion then leaves at most $r+1$, while every rival pile costs at least $r+1$. This also works for a wholly cheap triple whose owner alone sees all three. We call these mixed allocations.

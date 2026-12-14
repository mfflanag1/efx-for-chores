# Where the last item goes

Call a position eligible if some original single sees two of its items. If any position is eligible, choose it last. In the ordinary template start with any different triple. Offer two choices from it, retaining the other two items in each plan. In the five template start instead with $Q$, retaining four. Its first offer to a triple works with any retained pair. No active owner sees an item of $Q$, and no single seeing two on the triple sees an item of $Q$ either.

Order the other triples between the start and the chosen last triple. Use Section 10 to propagate two choices through each intermediate triple. At the last position choose the initial third item to be one seen by the witnessing single. Run just one walk.

* Without a change, give the third item to that single. She is reachable at the last position, hence unused elsewhere.
* After a change the outgoing item is the preceding key, since $p,k_i$ were transferred and the new key is the old single. Give that item to the immediately preceding holder. She now holds a single and sees the outgoing item.

Trace the selected plans backwards. No owner participates at two positions. The ordinary construction gives two cheap pairs and $j$ mixed triples. In the five case it gives one four, one cheap pair and $j-1$ mixed triples. Append an empty item to each remaining single and each pair.

The owner of a four leaves three against piles of size three or singles with an empty item. Mixed triple owners and the final pair holder miss the original five entirely, since each held a triple or could take one. They leave at most $r+1$. Unchanged or displaced singles with an empty item leave $r$. If $r\le4$ this suffices against the four. At $r>4$ the preliminary price rule below is necessary.

## Preliminary price rule

If the five's owner misses an item on every triple and $r\ge4$, start ordinary singles with empty items and use singleton exchange directly. The five leaves four, and triples cost at least $r+2$ to that owner. Otherwise, when $r>4$, the five's owner sees a whole triple. No single sees three of the five. Giving such a single three and moving two from that triple to $x$ would give two fours. This protects the retained four.

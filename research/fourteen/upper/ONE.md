# One agent outside the surplus-one blocks

**Claim.** Under the assumptions of [the lower-demand lemma](../low/RESULT.md), its branch with one outside agent admits a direct allocation. The same owners work for independent low prices in $[0,1/2]$ with high prices normalized to one.

Let $p$ be the outside agent. Write $L$ for the five agents in the $b$ maximal surplus-one blocks. A block of size $a$ contributes $a+1$ occurrences to $N(L)$. Distinct block neighborhoods are disjoint, so $|N(L)|=5+b$. The other occurrences are either empty or private to $p$. Write $t$ for the private count. Since at least ten masks counted with repetitions are nonempty,
$$
t\ge5-b.
$$
Each singleton block sees exactly two cheap items. These are high for every other agent of $L$.

In a list of $2d$ items with at most $d$ from any block neighborhood, place the items of each block consecutively. Pair positions $i,i+d$ for $1\le i\le d$. Every such pair contains a high item for every member of $L$. Items outside $N(L)$ are unrestricted in this pairing. We use the facts that a pair costs at most one after deletion, a triple with two low items costs at most $1+x$ after deletion at own low price $x$, and any rival pile of size at least two with a high item costs at least $1+x$. A low pair or low triple satisfies EFX against all piles of size at least two.

## At most three blocks

If $t\ge3$, give $p$ a private triple and apply the [local lemma](../local/RESULT.md) with $H=\{p\}$. Its numerical bounds hold since $6\le |N(L)|\le8$. The row and merge hypotheses pass to the five agents.

Otherwise $b=3$, $t=2$ and four items are empty. There is a singleton block since the three blocks contain just five agents. Give its owner her two low items and an empty one. Give $p$ both private items and one more item low to her outside that singleton's neighborhood if possible. If this is impossible give her an empty item instead. In this last case all her remaining low items are in the singleton owner's triple, which also contains an empty item.

Pair the remaining eight items for the other four members of $L$ by the rule above. No block had more than three members, so the cap of four holds. Every such pair owner sees a high item in both triples. The singleton owner used both her low items. The triple of $p$ is either entirely low or faces a high item in every rival pile. This proves EFX.

## Four or five blocks

There are at least three singleton blocks. Choose two of them and reserve their two respective low items, leaving a cheap pair for $p$ which contains a high item for every member of $L$. Here is why this is possible.

* For $t\ge2$, use two private items for $p$.
* For $t=1$, the degree bound gives another low item for $p$. Keep its block out of the two selected singletons and pair it with the private item.
* For $t=0$, necessarily $b=5$. Each block contributes at most two distinct masks. A block not meeting the row of $p$ contributes only one. Thus at least three blocks meet her row, since there are at least eight distinct nonempty masks. Give her one low item from each of two different blocks. Choose the two reserved singleton blocks among the other three.

Give the two selected owners their respective low pairs and add any one remaining item to each. The six items left can be paired for the last three members of $L$ since each block had size at most two and hence supplied at most three items. These agents see a high item in every rival pair and in both triples. The triple owners used all their low items and $p$ holds a cheap pair. Every comparison follows from the stated bounds, including deletion of a free item. $\square$

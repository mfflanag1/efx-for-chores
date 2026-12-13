# Thirteen nonempty masks

Assume the reduced hypotheses of Section 1 with $L=13$. By (1), $|N(A)|\ge2|A|$ for every nonempty group. Hall therefore assigns a cheap pair to each of the six agents, leaving one nonempty occurrence and three empty ones.

## Rows of size at most four

Let $z$ have exactly two cheap chores. If at least two agents have rows of size at most three, leave two of these unselected. Otherwise leave $z$ and one other agent $y$ unselected, choosing $y$ to see an item in one of the other four assigned pairs. Such a choice exists. Otherwise each pair outside $z$ is seen item by item only by its owner, since $z$'s two cheap items are precisely her assigned pair. This violates the private-item bound.

The four selected pairs now hit every size-four row. By the [exchange lemma (`../fifteen/rank/EXCHANGE.md` in `efx-sixteen.zip`)](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-13/efx-sixteen.zip) they suffice. To recall the argument, compress these pairs to four markers, leaving eight single items. In each view count as visible the cheap singles and markers of **other** agents with both items cheap. Each selected observer sees at most two objects and each remaining observer at most three. Avoid joining any two objects visible together. Each marker has at most four forbidden singles since a selected observer seeing another marker has no visible singles. Match the markers greedily to distinct allowed singles. Pair the other singles arbitrarily.

If two singles are improperly paired, try switching their partners with any one of the other five pairs in either orientation. Failure everywhere would require at least ten forbidden crossing edges. A visible set of size two supplies at most one such edge and one of size three supplies at most two, giving at most eight. A successful switch decreases the number of bad pairs. Expand the markers to give their owners triples and distribute the remaining pairs. Every rival pile has a high item in each required view. Every deletion costs at most $r+1$.

## A row of size at least five

Fix such a row $p$. Match four cheap slots at $p$ and one at each other agent. Hall holds by the row size for groups of size one and two through $p$, and by double expansion for larger groups. Seek an additional pair of cheap slots at each of two distinct other agents, allowing the initial matching to change.

Success gives one cheap quadruple, two cheap triples and three cheap singles. For $2<r\le3$ add an empty item to each single. Every rival costs at least three and deletions cost at most three. For $r\ge3$ hold the singles back, initially assigning empty singletons in their place. This is EFX. Process each singleton owner in turn. She takes a minimum pile in her view with her held cheap item added. If displaced, the former owner gets her singleton. Any deletion leaves at most the old minimum. The displaced owner accepts a singleton and others see rival piles only increase up to permutation. Waiting owners still have singletons. The same rule works with two quadruples and four singles at $L=12$.

## If the matching fails

Apply the [modified matching formula (`../crossing/BOUNDARY.md` in `efx-sixteen.zip`)](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-13/efx-sixteen.zip). Delete $h$ agents $H$ and $d$ item vertices. Write $i$ for the number of isolated surviving agents, $w=d-i$, $e=M(H)$. In each other component with agents let $a_j$ be the number of agents and $a_j+t_j$ the number of items. The maximum number of additional pairs is the minimum of
$$
 h+w-\mathbf1_{\{p\in H\}}-3\mathbf1_{\{p\text{ isolated}\}}
       +\sum_j\left\lfloor\frac{t_j-3\mathbf1_{\{p\in j\}}}{2}\right\rfloor .
$$
This is the Tutte–Berge formula with four mandatory copies of $p$ and, for each other agent, one mandatory copy and two optional copies joined by an edge. The matching proof and normalization are given in the preceding boundary lemma.

Take a minimizing deletion. Restore any deleted item invisible to the surviving agents. Move the items of any component of nonpositive adjusted surplus into the deletion, since replacing the floor of half that surplus by the surplus cannot increase the objective. Thus $t_j\ge1$, or $t_j\ge4$ at $p$, and
$$
 \sum_j a_j=6-h-i,\qquad \sum_j t_j=7+h-w-e,\qquad d\ge2i .
$$
Double expansion on a component together with the isolated agents gives $a_j\le t_j+d-2i$. When $h=0$ each component has at least two agents, and at least three for $t_j\ge2$, by (1). Put $B=h+w+\sum_j\lfloor t_j/2\rfloor$. The minimum is at most one.

* **Deleted $p$.** Here $B\le2$. At $h=2$ there are at least six unit surpluses on at most four agents. At $h=1,w=1$ at least six are needed on at most five. At $h=1,w=0$, total surplus at least seven and floor budget one force five single-agent components, one with surplus three. Its four items are internal to that agent and $p$, impossible.
* **Isolated $p$.** Here $B\le4$. The isolated set requires $d\ge5$ and $w\ge3$ by the initial matching. At $w=4$ three unit components need six agents besides $p$. At $w=3$ at least two agents are isolated. For $h=1$ at least four unit components would have to fit on at most three agents. For $h=0$ the lists are $(1,1,1,1),(1,1,2),(1,3)$. Even the last needs five nonisolated agents.
* **Local $p$.** The component of $p$ contributes at least two to $B$, with $B\le3$ for even surplus there and $B\le2$ for odd. Thus $h+w\le1$. At $w=1,h=0$ the only list is $(4,1,1)$, requiring seven agents. At $h=w=0$ a unit component is impossible since $a_j\le t_j$. The only list is $(4,3)$ on two groups of three. At $h=1,w=0$ the component of $p$ has surplus four and all others one. It needs at least two agents by the pair bound even with the deleted agent restored. The sum forces $e=1$, a two-agent component with six items and three single-agent components with two items apiece.

## The two constructions

For groups of three with six and seven items, use two assigned cheap pairs per group as reservations for triples. Give both reservations of the first group fillers from the second. Give one reservation of the second group a filler from the first, and the other an empty item. The two unused nonempty items then take the other two empty items.

In the other case the deleted agent takes her private item and one item she sees from each of two single-agent components. Each offers one by the private-item bound. Reserve both cheap pairs in the two-agent component and the pair of the untouched single-agent component. Give the former two empty fillers and the latter one of the two unused items from the large component. Pair the last such item with one leftover from the touched components, and the last leftover with the last empty item.

Every required rival pile contains a high item, with the sole possible exception of the deleted agent's view of others. Her own cheap triple leaves two and all piles have length at least two. All other deletions cost at most $r+1$. This proves the thirteen-item case. $\square$

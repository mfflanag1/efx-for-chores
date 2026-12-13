# The nine-item projection by hand

Suppose the five remaining agents $R$ collectively see nine cheap occurrences. On these nine items take masks projected to $R$. Each has size at most four. In the [maximal-set reduction](RESULT.md), inequality (1) implies

* every nonempty proper $S\subset R$ sees at least $2|S|$ occurrences,
* each agent has at most one private occurrence.

At least four of the five rows are distinct, by the original five-row condition. Every pair fails the lower test on $R$. The complement of $R$ is a single agent already assigned a cheap triple high to all of $R$. We have eleven items for $R$, the nine nonempty masks and two uniformly high items in this projection.

## A short owner

Pick any one agent as the short owner. A cheap matching can give her one item and each other agent two items. Indeed every proper support satisfies the doubled Hall bound and the full demand is nine. Give the short owner one of the two high items. Give the last high item to a different owner whose degree is at most three, forming a mixed triple. That owner has at most one cheap item outside her original two, so all rival piles cost her at least $r+1$. The short owner is also safe provided no rival pile contains two of her cheap items. In particular this works if she has degree two. All other agents have cheap pairs or the original cheap triple.

This proves the claim whenever there is a degree-two agent and another agent of degree at most three. We handle the remaining cases below.

## Restrictions on higher degrees

Write $f(S)=|N(S)|-|S|$ on $R$. We have $f(R)=4$ and $f(S)\ge |S|$ on proper subsets. Every pair of agents of degrees at least three belongs to a set with $f\le3$. Indeed a violation of their lower test must contain both agents since a singleton designated agent has degree at least three and larger proper sets have surplus at least two.

Suppose at most one agent has degree two. Every higher-degree agent $p$ belongs to a set with $f=2$. Otherwise every set containing $p$ has surplus at least three. Union all the witnessing sets for pairs consisting of $p$ and another higher-degree agent. Each union retains surplus at most three by submodularity, since the intersections contain $p$. But a set containing every higher-degree agent has surplus at least four, a contradiction.

In particular a row of degree at least four belongs to a **pair** with exactly four neighbors. The row has degree four and contains its partner's row. A degree-three partner would admit the prohibited directed merge, as the larger row has only one additional cheap occurrence. Thus the partner has degree two or has an identical row. Only one pair of identical rows is possible.

If there is just one degree-two agent $a$ and all four others have degree at least four, at least two of the latter contain the row of $a$. They cannot all contain it since a mask has size at most four. Hence there is an identical pair and a different row containing the row of $a$. Take a witness of surplus at most three containing one member of the identical pair and the latter agent. Adjoin the other copy and $a$. No neighbor is added. This gives at least four agents and surplus at most three, impossible.

If all degrees are at least three and one is four, there must be two identical degree-four rows. For each of the three remaining agents choose a witness of surplus at most three with one copy and adjoin the other copy for free. The resulting set has exactly three members and six neighbors. Thus each of those three agents sees exactly two of the five items outside the repeated row. These five nonempty masks have six incidences in total, so four are private to the three agents, impossible.

## Every degree equals three

Let $a$ be the number of private items. There are fifteen incidences across nine nonempty masks, so $3\le a\le5$. The $a$ owners are different. For each such owner $i$ let $D_i$ be her two nonprivate occurrences.

If two agents with private items have disjoint $D_i,D_j$, their rows together see six occurrences. A witnessing set of surplus at most three must therefore have three members and no further neighbors. The third member has no private item and her three occurrences are contained in $D_i\cup D_j$.

If $a=5$, this implies all the $D_i$ intersect pairwise. A pairwise intersecting family of two-element sets either has a common point or uses at most three points. Indeed two distinct sets sharing one point compel any set avoiding that point to be the pair of their other points, forcing all sets into this triangle. A common point would be cheap for five agents, while the triangle cannot use all four nonprivate items. Both are impossible.

If $a=4$, there are five nonprivate items, one of size three and four of size two. Call the row with no private item $q$. Every $D_i$ must contain an item outside the row of $q$. To see this, the two nonprivate items outside that row together have at least four incidences among the four private owners. If some $D_i$ avoids both, another $D_j$ contains both. These sets would be disjoint, but their union contains just two items of $q$, contradicting the witness condition. Now any two $D_i$ together contain at most two items of $q$, so again the $D_i$ intersect pairwise. They cannot have a common point since no mask has size four. Nor can they use only three points, since each of the five nonprivate items must meet a private owner.

Finally let $a=3$. All six nonprivate items have size two. Some private owner $i$ sees her other two items with different partners. Otherwise each private owner would have both items with one partner. Two private owners partnered together would leave the third partnered with a nonprivate owner, leaving just one incidence available there and three at the last owner. These cannot be paired without a loop. If no two private owners are partnered together, the two nonprivate owners can each partner at most one private owner since their degrees are three. That is also impossible.

Use $i$ as the short owner. The matching of all nine items gives her the private item, and the two other items are assigned to their distinct partners. No rival pile contains two items cheap to her. All degrees are three, so the mixed triple can go to any of the four other agents in $R$. The short-owner construction completes the allocation.

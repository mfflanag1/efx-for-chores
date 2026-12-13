# One fewer empty chore than agents

We prove Theorem L. The four-agent case follows from [He and Tao](https://arxiv.org/abs/2606.08872v3), five from the [local five-agent theorem](../five_unrestricted/manuscript.tex) and six from Theorem K. Assume $n\ge7$, $r>2$ and $L=n+5$ since smaller counts admit a full round. We use only the strict bound $f\ge1$ on nonempty groups. The [previous Theorem G (`../plusfour/FIVE.md` in `efx-sixteen.zip`)](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-13/efx-sixteen.zip) assumed $f\ge2$.

## Three small capacities

If any group $T$ of size $b\le3$ has $M(T)\ge2b$, choose one of minimum size. Give each member an internal cheap pair. Hall follows by subtracting $M(T\setminus A)$ for $A\subseteq T$. The remaining $k=n-b\ge4$ agents have $2k+4$ chores with at most $n+5-2b\le k+4$ nonempty masks. Use the full round. The remaining piles are nonempty and every deletion costs at most $2r$ by comparison with a pile of length at most two or because all sizes are three. The internal pairs cost $2r$ to the remaining agents and leave just one for their owners. Thus assume
$$
             M(T)\le2|T|-1\quad(1\le|T|\le3). \tag{2}
$$

If some $p$ belongs only to groups with $f\ge5$, assign her $b$ cheap items, where $b=4,5,6$ for $2<r<3$, $3\le r<4$, $4\le r$ respectively. Assign a cheap item to every other agent, and a second to $6-b$ of them. For two such extra slots choose agents lying in no common tight group. Indeed maximal tight groups are pairwise disjoint by submodularity of $f$ and strict surplus. The other $n-1$ agents together see at least $n+4$ items by (2), so are in no single tight group. These choices satisfy Hall since groups through $p$ have five extra neighbors and every other group demanding two extras has surplus at least two.

For $r\le5$ add one empty item to each pile other than $p$'s. We have $b-1\le r+1$ and $r\le b$, with $r+1\le b$ whenever other triples occur. For $r>5$ hold the singles back and start with a cheap six and empty singletons. The initial deletion bound five for the long pile suffices. Apply the singleton exchanges of Section 2.

Henceforth every agent lies in a group of surplus at most four. By (2) its size is at most $n-2$, so each row has size at most $n+2$.

## Reserving four pairs

Give four different owners disjoint cheap pairs with one filler each, and everyone else ordinary pairs. There are $n-1$ empty chores. We will specify a single pile of nonempty items observed as entirely cheap by nobody except possibly its owner. The other triples take empty fillers and the remaining nonempty items pair with empties. Every deletion costs at most $r+1$ and every rival costs at least that much.

We use the [pair formula (`../fifteen/rank/RESULT.md` in `efx-sixteen.zip`)](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-13/efx-sixteen.zip). In any restricted incidence graph the maximum number of disjoint cheap pairs at distinct owners is the minimum of
$$
                  h+d+\sum_j\lfloor v_j/2\rfloor \tag{3}
$$
over deletions of $h$ agents and $d$ items. Here $v_j$ counts items in a surviving component containing agents. Ignore isolated items. Thus if $B$ units remain for the sum of floors on $q$ remaining agents, at most $q+2B$ items remain visible. Equality requires one component per agent with an odd item count.

## A pair seen together by just one agent

Mark such a pair with observer $p$. We can arrange that no unmarked item is private to $p$, and at most two unmarked items are internal to $p$ with any other agent. If there is a private item anywhere, take its owner as $p$ and mark it with any other cheap item of hers. This works by (2). Otherwise there is at most one agent $z$ with $M(\{p,z\})=3$. Two such agents would give six internal items on three agents. If $z$ exists, take a shared internal item and one of the original pair unseen by $z$. Their only common observer is $p$.

Seek three reservations outside $p$ on the $n+3$ unmarked items. If (3) were at most two, consider $h=0,1,2$.

* For $h=0$ we need $n+3-d\le n-1+2(2-d)$, forcing $d=0$ and equality. Each component then has a single agent. Its items are internal to that agent and $p$, hence number at most two. This cannot give the required odd counts totaling $n+3$.
* For $h=1$ there are at least $n+1-d$ visible items on $n-2$ agents, exceeding $n-2+2(1-d)$.
* For $h=2$ there remain at least $n+3-5=n-2$ items on $n-3$ agents with no floor budget, by (2).

So three reservations exist. Give $p$ her marked pair with any unused nonempty item.

## A pair with no common observer

Suppose no pair has exactly one observer. Every nonempty item has at least two observers since every row has at least two items. Mark a pair with no observer. If we can make four reservations on the other $n+3$ items, the marked pair is an ordinary pile. Otherwise (3) is at most three.

At $h=0$ each component with items uses at least two agents. Thus $n+3-d\le\lfloor n/2\rfloor+2(3-d)$, impossible for $n\ge7$. At $h=1$ all $n+3-d$ items are still visible and the upper bound is $n-1+2(2-d)$. Equality forces $d=0$ with at least two single-item components on one agent each. Their two items have just the deleted agent as common observer, impossible. At $h=3$ at least $n-2$ items remain visible on $n-3$ agents by (2).

For $h=2$ there are at least $n-d$ visible items and the upper bound is $n-2+2(1-d)$. Hence $d=0$, three unmarked items are internal to the two deleted agents and exactly one surviving component has three items. Every other component has one item, each component having a single agent. Both deleted agents observe all three internal items. Each singleton component's item is also seen by both deleted agents. At least one must see it and just one would give a pair with a unique observer together with an internal item.

Take one singleton component. Its agent sees a marked item by the degree bound, so give her both marked items with her local item. This is the required triple with no observer. Using the item of a different singleton component and the three internal items, reserve two pairs for the deleted agents. Reserve a fourth pair in the size-three component.

## All pairs have two or more observers

The [counting lemma of Theorem G (`../plusfour/COUNT.md` in `efx-sixteen.zip`)](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-13/efx-sixteen.zip) still gives a triple with at most one observer. Here is the change needed at surplus one. Let $K$ be the union of **all** groups of surplus at most two. Match its members to distinct cheap items and erase these matches for counting only. Every such group loses at least its size in neighboring items, so none of its agents can observe a surviving triple. No disjointness of these groups is needed.

On $R=[n]\setminus K$ the function $F(B)=\min_{D\subseteq K}f(B\cup D)$ is submodular, at least three on nonempty sets, and each agent is in a group of value at most four. For the chosen group $G$ of the counting lemma take its largest minimizing extension $G^*$. Match $K\cap G^*$ inside $N(G^*)$, the rest outside it. For any subset $J$ of the latter, $f(G^*\cup J)\ge f(G^*)$ gives Hall outside. Thus the size and intersection estimates and the entire count on $R$ hold unchanged. If $R$ is empty any three of the five survivors suffice.

Assign this triple to its sole observer if one exists, otherwise to any observer $p$ of a pair in it. In either case call the owner $p$. Seek three reservations outside $p$ on the other $n+2$ items. At $h=0,d\le2$ every surviving pair has an eligible observer, so all items lie in one component. At $h=1,d\le1$ a surviving item unseen by $p$ exists since $p$ sees at least two items of her triple and at most $n+2$ items in all. Every pair through that item retains an observer. Again the component is large enough.

If $h=2,d=0$ leaves no pair, both deleted agents must observe every remaining item, by the same pairs through an item unseen by $p$. A group of surplus at most four containing one deleted agent must have size $n-2$ and see exactly those $n+2$ items. It excludes $p$, so includes a surviving row with at least two of the items, a contradiction. This proves Theorem L. $\square$

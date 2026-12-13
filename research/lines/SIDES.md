# The final odd step

Suppose Section 7 stalls at $p=j-1$ with two equality sets $B,C$. Write $j=2q+1$, so $q\ge1$. Each side contains $q$ selected agents and at least one fresh agent. Each has original surplus $t$, with $j\le t$. A set meeting both sides has original surplus at least $t+j$, since one can absorb each side using submodularity of $f$ and the lower bound $t$ on the intersection.

## More increments than distinguished owners

Suppose $t>j$. Choose $q$ distinguished owners in $B$ and $q+1$ in $C$. Use the demands of Section 3, breaking ties in the balanced increments by giving longer distinguished piles first to $B$. In particular at least one distinguished owner in $B$ gets at least two increments. Indeed $t-e=\min(t,hj)>j$.

Count demands above the first slot per agent. On $B$ the distinguished owners alone contribute at least $2q+1=j$, and on $C$ they contribute at least $2(q+1)>j$. The total is $t+j$, including any ordinary increments. Thus neither side needs more than $t$ slots above its first slots. Hall holds on each side separately and on every set meeting both. This supplies Section 3.

## Exactly as many increments as distinguished owners

Suppose $t=j$. The two neighborhoods are disjoint since their sizes sum to $k+2t=|N(V)|$. Choose $q$ owners in $B$ and $q+1$ in $C$. Set aside $q+1$ arbitrary nonempty chores from $B$ and $q$ from $C$. Give each agent one cheap chore, with a second for every chosen owner. Hall holds in $B$ since the original surplus was at least $t$ and the loss is at most $q+1$, leaving at least $q$. In $C$ the remaining surplus is at least $q+1$. The demands use the remaining nonempty chores exactly.

Give each chosen owner one reserved chore from the opposite side and each other owner an empty chore. Every pile has a high chore in every view, so the balanced-base comparison of Section 3 applies.

**Example.** Let two agents see the same five chores and two others see a disjoint five. Add one empty chore. Here $j=t=3$. Two opposite edges between the sides cannot grow to a three-cycle under (4). Give the first side cheap bases of sizes two and one and the other side two bases of size two. Two chores from the first side and one from the second complete the three opposite-side pairs to triples. The remaining single receives the empty chore.

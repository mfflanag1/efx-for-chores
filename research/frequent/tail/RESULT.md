# A frequent mask with limited overlap

12 December 2026 · Hand proof

**Theorem.** Let $z$ chores have the same cheap set $A$, and let $t$ further chores have arbitrary cheap sets. Let $B$ consist of agents outside $A$, and put $b=|B|$, $n=|A|+b$, $z+t=nq+s$ with $0\le s<n$. Each agent uses any two nonnegative costs respecting her labels, independently of every other agent. Suppose $b>0$.

1. Assign the first $s$ positions of a fixed ordering one extra slot, giving each position $q$ or $q+1$ slots. Order $B$ before $A$.
2. For each extra chore cheap to anyone in $B$, give it to the first such agent. Write $l_i$ for the number received by $i$ at this stage.
3. Suppose every $l_i$ fits the slots of $i$, $t\le bq+\min(b,s)$, and for every $i$ in $B$ the number of chores she sees as cheap in any earlier pile is at most $\max(1,l_i)$.

Then there exists a single complete allocation satisfying EFX for every such price profile. In particular the conditions hold whenever $q\ge t$ and **every pair in $B$ simultaneously sees at most one of the further chores as cheap**. There are no restrictions on overlaps involving members of $A$. More generally if $i$ privately sees $p_i$ further items as cheap within $B$, simultaneous cheap counts up to $\max(1,p_i)$ between $i$ and any other member suffice for her test.

**Proof.** Fill the remaining extra chores into any free slots in $B$ and put the $z$ repeated items into all other slots. The tests guarantee room. Members of $A$ receive only low items. Removing any item leaves no more items than any rival holds, so these agents satisfy EFX. For $i$ in $B$ every later pile contains only items high to $i$. Again cardinality suffices. An earlier pile has at least the owner's size. If $l_i=0$, removing any item from the owner's pile leaves at most as many items as the earlier pile has high items. Otherwise deleting a cheapest item leaves at most $l_i-1$ cheap items and the former high count. The earlier pile has at least this many high items and greater total size, so its cost is no lower. Empty piles impose no removal. The pairwise criterion follows because every cheap occurrence for $i$ in an earlier pile was also cheap to its owner. This includes zero prices and literal deletion of a free item.

## A second guarantee without overlap restrictions

Assume $q\ge t$ and let $a=n-b$. For any fixed list of the $t$ further chores, **at least $a+1$ residues of $z$ modulo $n$** give one simultaneous EFX allocation for all the prices above.

Allocate all $t$ chores among $B$ by repeated maximum cheap matchings, padding initially with fewer than $b$ dummy items **high** to all so each round has size $b$. Write $L_{ij}$ for the cheap count observed by $i$ in $j$'s pile. Obtain $u_i\in\{0,1\}$ with $L_{ij}-L_{ii}\le u_i-u_j$. Indeed the arc weights $L_{ij}-L_{ii}$ have no positive cycle by rotating the assigned items each round. Along a simple path rotate forward and give the terminal owner her next round's item instead, still available. The path weight in that round is at most the terminal owner's current cheap indicator minus her next one. In the final round use the first owner's item, bounding the weight by the terminal owner's current indicator. Summation gives at most one. Maximum outgoing path weights, allowing the empty path, give the $u_i$ by cycle removal. Dummy deletion preserves every cheap count. Empty inventories use zero potentials.

Let $U=\sum_{i\in B}u_i$. For any $e=0,\ldots,a$, require $z+t=nQ-U-e$ for an integer $Q$. Give $i$ in $B$ total size $Q-u_i$, and give $e$ members of $A$ size $Q-1$ and the rest size $Q$, filling with the repeated items. These sizes fit since $Q\ge q+1$ unless $e=U=0$. Within $B$ every observer has a minimum high count and sizes differ by at most one. Hence EFX holds by checking both normalized low prices zero and one, with any intermediate comparison affine. The all-zero row is immediate. Members of $B$ see the piles of $A$ as all high and members of $A$ receive only low items. Thus the remaining comparisons follow from the size bound. The $a+1$ residues are distinct because $a<n$.

These sufficient conditions leave unrestricted overlap in the other residues unresolved.

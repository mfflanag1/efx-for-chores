# One missing empty item

Take $j=1$, $s\le n$. We seek one pile with only nonempty items, and an empty item on every other pile. The mixed comparison of Section 4 will apply. The first slots always fit after removing up to three items since $f\ge s-1\ge4$ on nonempty groups.

**Two disjoint masks.** Replace their items by a temporary chore seen by the union. If an agent has three private items, use one and an item she misses. Such an item exists by disjointness. Only one agent can have three private items by (1). Internal counts cannot increase and all singleton counts are now at most two. For larger groups (1) or the full count gives the two-slot bound. Thus all $n+s$ items fit, one or two per agent. Expand the temporary item, which supplies one cheap and one high item to its owner. No one sees the entire pile. Finish with the empty items.

**Exactly one common observer.** Assume all nonempty masks meet pairwise. If two meet only at $a$, reserve a pair of this kind for $a$. Choose it to leave at most one private item of $a$ and at most three items confined to any $\{a,i\}$.

If $a$ has private items, take one and a second if possible, or any other nonempty item otherwise. Every nonempty mask contains $a$ and (1) suffices. Otherwise at most one pair $\{a,i\}$ confines four items, since two such pairs would confine eight on three agents. If there is one, all four have mask $\{a,i\}$. A private item of $i$ would force the two original marks to meet at $i$. Take one of the four with an original mark missing $i$.

Ignore $a$ in the remaining matching. At most $2q+1$ items are confined to any $q$ other owners. This follows from the choice for $q=0,1$, from (1) on $q+1$ agents for $2\le q<n-1$, and from the total for $q=n-1$. Match all but one item and add that spare to the reserved pair.

**A triple with at most one common observer.** Now every two masks meet at least twice. Give such a triple to its common observer or, if absent, to any agent seeing the first two. The minimum mask size is at least three since a mask of size two would be contained in all masks. After ignoring the owner, the two-slot bound follows from (1) for $q\ge3$ and is automatic for $q=0,1$.

For $q=2$ a problem requires five copies of a three-agent mask $D$. There is at most one such $D$, since two meet at least twice and their union would violate (1). Choose the triple to include a copy. Indeed if every two other masks met in at least two members of $D$, their restrictions to $D$ would all contain the same pair, contradicting the existence of the triple. This removes the issue and all remaining items fit. Thus in the remaining one-item case every three nonempty items have at least two common observers.

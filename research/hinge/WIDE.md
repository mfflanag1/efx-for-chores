# Several open chains

**Lemma AM.** Let $0\le j<s\le n$ and $s-j=2k$ for $k\ge1$. Suppose there is an ordinary cheap template and there is no template with a five and otherwise triples and singles. Fix an ordinary template. It has $q=j+k$ triples and $n-q\ge k$ singles. A position is eligible if a single sees at least two items on that triple.

If at least $k$ positions are eligible **or** $\lambda\ge4k-3$, then a polynomial construction gives (1). There is no restriction on the internal counts. No assumption about two fours is needed.

**Proof.** With no five, Sections 8 to 10 apply to every ordinary template, independently of surplus. The count now gives two missed copies when any active holder is marked with five, just as before. We need $k$ splits, each replacing one triple and a single with two pairs, allowing changes at other positions.

With at least $k$ eligible positions, use them as the ends of $k$ lists partitioning the triples. In a list of length one give one item directly to its witnessing single. Otherwise use the open chain of Section 11. The participant sets are disjoint by Section 10, including the witnesses at unchanged ends. Every resulting mixed triple has at least two cheap items and every rival misses part of it. Give each pair and remaining single one empty item. There are $q-k=j$ mixed triples, as required.

Otherwise split all eligible positions directly with their distinct witnessing singles. After $d<k$ splits, there is at least one unused original single. If the group of all unused singles saw no item in the remaining triples, its surplus would be at most $4d$. Besides its own items, it could see only the $d$ used singles and the $3d$ items of the split positions. Since $4d\le4k-4<\lambda$, another split is available. Continue to $k$.

Every remaining triple was ineligible. Each original single saw at most one of its items, as did every other original active owner by isolation. Thus the same mixed completion applies. This proves the lemma. It does not address the possible presence of a five at the lower visible counts.

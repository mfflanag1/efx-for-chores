# Counting joint misses

Suppose $j=2$, there is no full pair and there are no two disjoint-mask pairs on four different items. For every pair of owners the complement contains a group $Z$ with $M(Z)>|Z|$.

**At most one visible mask has size at most two**, counting copies. Indeed each such item has at least two disjoint partners, by testing an owner pair containing its mask. If two such items have union of size at most two, they share two partners and we are done. If they intersect but have larger union, choose a different partner for each. If they are disjoint and have larger union, one has size two. For the other item at least two partners remain even excluding that size-two item. Its witnessing $Z$ either contains the size-two mask, hence confines at least three items, or avoids that copy altogether. Again two separate pairs result.

Thus each witnessing $Z$ has size at least three and each owner pair jointly misses at least four visible items. At six owners this requires at least $15\cdot4=60$ joint misses. But $L\le14$, so at most $\binom52+13\binom32=49$ are available.

## Seven owners

Here $L\le15$. Call an owner triple heavy if it confines at least four items. Each heavy triple has at least three copies of its exact mask. Any two such triples meet, else we get two disjoint pairs. There are at most four heavy triples, since five would need fifteen exact copies and at least one smaller item.

If two heavy triples meet, choose a common owner $v$ as follows: if they share the sole possible small item, take $v$ to be an observer of that small item (necessarily in both triples), so $v$ sees all six exact triple copies plus the shared small item, at least seven items in total; otherwise they do not share a small item, and any common owner $v$ sees at least seven items (the confined stocks contain at least eight incidences and the sole possible small item can lie in at most one of them). Owner $v$ therefore contributes at most $8\cdot3+2=26$ joint misses with the other six owners. Each missed mask of size at least three contributes at most three, and a smaller one at most five.

At most two heavy triples exclude $v$. An owner paired with $v$ misses at least five items jointly unless some heavy triple avoids both. Each heavy triple excluding $v$ avoids only three possible partners. If at most one excludes $v$, the required sum is at least $3\cdot4+3\cdot5=27$.

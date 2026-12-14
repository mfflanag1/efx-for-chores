# Cheap assignments and two ways to finish

For $r<2$ use the initial picking order in Section 2 of the included note AH. The first $s$ agents pick once and then all agents pick in order twice, each taking a cheapest remaining item. The termwise comparison there proves EFX, and pile sizes give the extra bound. Assume $r\ge2$ below. Sections 2 through 12 assume (C).

**Singleton exchange.** Start at partial EFX. A waiting owner holds one item, with one additional cheap item set aside. She trades her singleton for a cheapest pile in her view, possibly her own, and adds her reserved chore. Her worst deletion leaves the old minimum, at most $r$. A displaced owner gets a singleton. Everyone else sees a permutation with one increase. Other waiting owners still have singletons. This rule can be iterated.

**Mixed piles.** Give each owner one or two cheap base items and one more item. If every rival misses at least one item of each such pile, all deletions cost at most $1+r$ against rivals costing at least $1+r$. We may also fix cheap triples whose owners leave two, provided every owner still making a mixed pile misses at least one item of each fixed triple. Fixed owners need no restriction on how they see other piles.

## The ordinary matching of AH

For each owner take three copies adjacent to all her visible items, with an edge between her last two copies. Items are vertices, with $j-s$ additional dummy vertices adjacent to all visible items. Empty items stay out of the graph. A perfect matching gives exactly $s$ cheap triples and a cheap singleton to each other owner. The dummies account for the unused items.

Apply the completion in Section 5 of AH. Augment to cover all visible items with three slots per owner by (C), keeping occupied slots covered. If there are more than $s$ triples, follow held items to other owners seeing them, starting at all triples. Without a path to a single, reached owners $Z$ hold more than $2|Z|+s$ items internal to $Z$, violating (C). Transfer along a shortest such path, creating two pairs. Repeat to obtain $s$ triples, $j-s$ pairs and $n-j$ singles. Replace each single with an empty item, then restore the cheap items by singleton exchange. Initially all deletions leave at most two and all piles cost at least two.

# A five-item test isolates the holder

Suppose the ordinary graph succeeds. Call a triple holder active. We need a restriction that stays valid as holders change. A template below assigns all visible items cheaply, keeping any five fixed.

**No feasible five.** Start with $s-1$ triples and singles elsewhere. For any such template and any active owner $z$, mark her with five copies. Matching the template misses just two copies at $z$. This is maximum since the graph has no perfect matching. Saturation forces $z$ to survive isolated in every normalized maximizing deletion. Otherwise two unmatched copies would lie in the deleted set or in a single component.

**A feasible five.** Fix a template with five items $Q$ at $x$, $s-3$ triples and the rest singles. If two fours are possible at $x$ and any other owner, Section 3 finishes. Henceforth suppose all these tests fail. In every template fixing $Q$, no active owner sees even one member of $Q$. Otherwise transfer it to obtain two fours. A single seeing at least two items of a triple also sees no item of $Q$. Indeed she could take those two, keep her single and become active, leaving the previous holder with one.

## The second isolation argument

Choose $q\in Q$ seen by someone besides $x$, possible by the private cap. Such an owner $w$ is a single. For each active $z$ mark $x,z$ with four copies each. Give $q$ to $w$ as a second cheap item, so $x$ has four. Matching these items and the internal edges of singles leaves one copy missed at each of $w,z$. Again the matching is maximum.

Both $w,z$ survive in distinct odd components. Neither component has any matching edge to a deleted vertex. In particular $q$ survives. Thus if $x$ survives, she belongs to the component of $w$. We prove on the next page that $z$ must be isolated. This argument uses connectivity, already arranged in Section 5.

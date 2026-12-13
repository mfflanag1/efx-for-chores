# Six agents and sixteen chores

**Theorem K.** Six agents share a pair of positive costs and have additive preferences over indivisible chores. A complete EFX allocation exists whenever at most sixteen chores remain after setting aside every chore that is cheap for at least five agents. In particular this covers every inventory of at most sixteen chores.

**Theorem L.** For any $n\ge4$, suppose there are $2n+4$ chores, at most $n+5$ of which are cheap to anyone. If every nonempty group sees strictly more cheap chores in union than it has members, complete EFX exists for additive costs from a common positive pair. For $n\ge7$ the proof of this statement uses no finite census.

Theorem K is computer-assisted and supplies the six-agent case of Theorem L. Unrestricted six-agent existence remains open here. Neither theorem guarantees Pareto efficiency.

## Notation and inputs

Normalize costs to $1,r$. For an allocation of all labelled occurrences into piles $P_i$, EFX requires $c_i(P_i\setminus\{e\})\le c_i(P_j)$ for every owner $i$, item $e\in P_i$ and rival $j$. The mask of a chore consists of its cheap observers. An empty mask costs $r$ to everyone. Repeated masks count with multiplicity. Write $N(A)$ for the union of cheap rows in a group $A$, $f(A)=|N(A)|-|A|$, $L=|N([n])|$, and $M(T)$ for the number of nonempty masks contained in $T$. Thus $M(T)=L-|N(\overline T)|$.

Use the [picking and deferral arguments](../six_agents/close/RESULT.md) to assume $r>2$ and to work on the residual instance in Theorem K. With at least $n$ empty masks and $2n+4$ items, $n\ge4$, remove one full round. The remaining $n+4\le2n$ chores admit EFX by [Kobayashi, Mahara and Sakamoto](https://arxiv.org/abs/2305.04168). Every pile is nonempty by positivity. Adding one expensive chore to every pile raises both sides equally for an old deletion. Deleting the added chore is at least as favorable.

## Reduction of Theorem K

Use the [fifteen-chore theorem (`../fifteen/PROOF.md` in `efx-sixteen.zip`)](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-13/efx-sixteen.zip) for the smaller counts. Suppose a failure remains at sixteen. Every mask has size at most four. The [six-agent residue and matching results](../sevenplus/manuscript.tex) imply at least eight distinct nonempty masks and $f(A)\ge1$ for all nonempty groups. By the full round and [Theorem D (`../crossing/SIX.md` in `efx-sixteen.zip`)](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-13/efx-sixteen.zip), we have $11\le L\le13$ and may assume
$$
 M(\{i\})\le1,\qquad M(\{i,j\})\le3,\qquad M(T)\le2|T|+1
 \quad(T\text{ proper}). \tag{1}
$$
The singleton and pair bounds are the small external group step in Theorem D. If minimum surplus is at least two use [Theorem J (`../plusfour/REDUCE.md` in `efx-sixteen.zip`)](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-13/efx-sixteen.zip). Otherwise there is a nonempty group $S$ with $f(S)=1$, called tight. Writing $a=|S|$, we get $L-a-1\le 2(6-a)+1$, hence $a\le14-L$.

Section 2 treats $L=13$ by hand. Section 3 certifies the remaining two counts.

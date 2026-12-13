# A maximal set of high internal demand at fourteen chores

Six agents have a common pair $1,r$ with $r>2$. Assume the earlier reductions hold. In particular there are fourteen occurrences, each mask has size at most four, every nonempty set has strictly more cheap neighbors than members, there are at least five distinct rows, and no directed merge is possible. We use the [two slot tests](../../thirteen/next14.py) for the [held-item criterion](../../sevenplus/HOLD.md). For a pair $P$ of prospective triple owners the tests require

$$
 |N(S)|\ge |S|+2|S\cap P|,\qquad
 |N(P)\setminus N(\overline T)|\le2|T|+|P\cap T|
$$

for all agent sets $S,T$. Call these the lower and upper tests. The following reduction applies if some pair passes the lower test but no pair passes both. Occurrences, including repeats, are counted separately throughout.

To see sufficiency, give each designated agent three slots accepting her cheap items. Give everyone else one such slot plus a second accepting her cheap items or anything high for both designated agents. There are fourteen slots. For slot subsets without second slots, the lower test is Hall's bound. If some second slot occurs and $T$ consists of the unrepresented agents, the inaccessible items are those meeting $P$ with mask contained in $T$. The upper test bounds them by the number of slots on $T$, so Hall holds again. In a perfect matching, dropping any second-slot items high to their owners leaves every item cheap to anyone in $P$ assigned, as required.

## Localizing the upper obstruction

Let $M(C)$ be the occurrences with nonempty mask contained in $C$. Maximize
$$
 F(C)=|M(C)|-2|C|
$$
over all sets, and choose an inclusion-maximal maximizer $C$. Put $R=\overline C$, $k=|R|$. A violation of the upper test at $T$ requires $P\cap T\ne\varnothing$ and therefore $F(T)\ge2$. In particular if the maximum is zero or one, **every** pair passes the upper test. In our branch the maximum is at least two and $C$ is nonempty.

For $A\subseteq C$ the difference $F(C)-F(C\setminus A)$ is the number of occurrences in $M(C)$ touching $A$, minus $2|A|$. This gives Hall for two slots per agent of $C$ on its internal occurrences. To add one triple, choose an inclusion-minimal maximizer $C_0$ contained in $C$. It is nonempty. Every nonempty $A\subseteq C_0$ touches at least $2|A|+1$ internal occurrences of $C_0$, by strict comparison with $C_0\setminus A$. Give any agent of $C_0$ a cheap triple and the others in $C_0$ cheap pairs. For $A\subseteq C\setminus C_0$ the first Hall comparison uses only items outside $M(C_0)$. Thus the other agents of $C$ can take cheap pairs independently. We may always choose between one triple and no triples in $C$.

For nonempty $T\subseteq R$, strict comparison with $C\cup T$ gives
$$
 |M(C\cup T)\setminus M(C)|\le2|T|-1. \tag{1}
$$
These are precisely the occurrences whose masks intersect $R$ in a nonempty subset of $T$. In particular $|N(R)|\le2k-1$ if $k>0$.

Every pair $P\subseteq R$ passes the upper test because for a test set $T$ the counted items belong to $M(C\cup (T\cap R))\setminus M(C)$, so (1) suffices unless $T\cap R$ is empty, when the count is zero. If such a pair passed the lower test on subsets of $R$, it would pass globally. On $S$ add the lower bound on $S\cap R$ to $2|S\cap C|$ from the disjoint internal occurrences. Hence **all pairs in $R$ fail the lower test on $R$**.

## Reduction to the small local checks

With one triple in $C$ the remaining $2k+1$ items include all occurrences in $N(R)$. Their other masks project to the empty set on $R$. All piles of $C$ are high throughout $R$. Conversely a cheap triple or cheap pair of $C$ is EFX against every pile of length at least two. Therefore local solutions on $R$ using sizes two and three are sufficient if the cost left after each deletion is at most $2r$ in the owner's view. One can instead give $C$ pairs only, leaving $2k+2$ items under the same conditions. The [local hand lemma](../local/RESULT.md) uses these two alternatives, also allowing a cheap quadruple with the same external comparison bounds. Projection loses no cheap occurrence seen by any member of $R$, so the original row distinctions, forbidden merges and neighborhood bounds on those agents are inherited. If $k=0$ then $F(C)\ge2$ forces all fourteen items nonempty and $F(C)=2$. The argument just below handles this case directly.

**The case $k=0$.** If $C_0$ has at least two members, we can give $C$ two cheap triples and pairs for the rest. Indeed inside $C_0$ consider the surplus of internal neighbors over twice the set size. Its minimum on nonempty subsets is at least one, and its value on $C_0$ is at least two. Maximal sets of surplus one are disjoint by submodularity and none is the whole set. Choose two agents in no common such set. Hall gives two triples and the remaining pairs. Extend by pairs on $C\setminus C_0$ as before. With $C$ the full population these are all fourteen items.

Otherwise $C_0=\{p\}$ has four private items. Give $p$ three of these. Put $Q=C\setminus\{p\}$. For each $T\subseteq Q$ the comparison $F(\{p\}\cup T)\le F(\{p\})$ bounds the number of nonempty projections contained in $T$ by $2|T|$. Since exactly ten projections are nonempty, taking complements gives $|N(S)|\ge2|S|$ for all $S\subseteq Q$. Also, all pairs in $Q$ pass the upper test by this same bound. If a pair passed the lower test restricted to $Q$, every set containing $p$ could add her four private occurrences to the neighborhood lower bound. Hence all such pairs fail the lower test on $Q$. We show some agent of $Q$ has degree at most three.

Suppose all five degrees are at least four. Write $f(S)=|N(S)|-|S|$ for $S\subseteq Q$. We have $f(S)\ge|S|$ for all $S$, and every pair lies in some set of surplus at most three by failure of the lower test. If some $q$ lies in no set of surplus two, the union of all these witnessing sets containing $q$ still has surplus at most three. Indeed each intersection contains $q$ and has surplus at least three, so submodularity applies at each step. This contradicts $f(Q)=5$. Hence every agent lies in a set of surplus two. Such a set has exactly two members, and two such sets cannot overlap in one agent since their union would have surplus at most one by submodularity. They cannot partition five agents.

Match all ten items to cheap pairs on $Q$. Append the last private item of $p$ to a pair owner of degree at most three. She sees at most one cheap item outside her two original items, so every rival pile costs at least $r+1$ to her. This is enough after every deletion. The other owners have cheap pairs or a cheap triple and all piles have length at least two.

## The exceptional local size

For $1\le k\le4$ the bound $2k-1\le k+3$ suffices for the small local branch. At $k=5$ only $|N(R)|=9$ exceeds $k+3$. Here (1) implies $|N(S)|\ge2|S|$ for every nonempty proper subset of $R$, by subtracting the bound for $R\setminus S$ from nine.

The [nine-item hand proof](NINE.md) gives EFX in this last case. This finishes the upper-obstruction branch without additional enumeration.

## Alternative finite check of the exceptional size

The [short checker](check.cpp) verifies that if no pair passes the lower test on this five-agent projection, then exactly four agents have degree two and the last has degree at least three. It lists all sorted multisets of nine nonempty masks in $1,\ldots,30$ and orders the agents by nondecreasing degree. At a proper set $S$ the baseline $2|S|$ suffices when no designated agent occurs, and also when just one occurs and $|S|\ge2$. Singletons require degree at least three for designated agents. A set containing both must have at least $|S|+4$ neighbors, so each offending set removes all pairs within it. The whole set has nine neighbors and always passes. No further filters are used.

The [transcript](verified.log) counts $\binom{38}{9}=163{,}011{,}640$ multisets, 5,261,762 after degree ordering and 3,554,824 after the proper-subset inequalities. Of these 3,554,808 have a feasible pair and sixteen have the stated degree pattern.

Give the last agent any cheap triple. The four degree-two agents have disjoint cheap neighborhoods, since the union of any two has at least four occurrences. On the remaining eight items group each such neighborhood consecutively, and pair positions $i$ and $i+4$ for $1\le i\le4$. No pair is all cheap to any of those four agents, and no triple can be all cheap to an agent of degree two. Thus each pair owner sees a high item in every rival pile. Both triple owners see only rival piles of length at least two. This gives EFX.

Run the finite check from this directory with C++17.

```sh
c++ -std=c++17 -O3 check.cpp -o check
./check
```

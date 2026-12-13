# Removing a tight group

**Separation lemma.** Suppose $m=2n+s$, all nonempty groups have $f\ge1$, and $S$ is an inclusion-maximal tight group of size $a<n$. Assume at least $a$ empty items. Remove $S$, all $a+1$ items of $N(S)$ and $a$ empty items. The residual problem on $k=n-a$ agents has
$$
 m'=2k+s-1,\qquad L'=L-a-1,\qquad f'(A)\ge1\quad(A\ne\varnothing).
$$
Any residual EFX assignment with pile sizes at least two and deletion costs at most $r+1$ gives complete EFX in the original problem.

Indeed $f'(A)=f(A\cup S)-1$, and maximality gives $f(A\cup S)\ge2$ for nonempty residual $A$. Give one cheap item to every member of $S$, plus a second to any one member. Hall holds by strict surplus and uses all of $N(S)$. Give each member an empty item. Each such pile costs at least $r+1$ in every view. Members of $S$ leave at most $r+1$ and see residual piles costing at least $2r$. These are all new comparisons. The statement applies for every population, including groups whose cheap neighborhoods overlap those of other agents.

## Applying the lemma at six agents

Take $L=11,12$ and $s=4$. There are at least four empty items, while $a\le14-L\le3$. Write $v=L'$. The possible $(k,v)$ are
$$
 (3,7),\ (4,8),\ (5,9)\quad\text{and}\quad (4,9),\ (5,10)
$$
respectively. The remaining nonempty masks do not meet $S$, so their labels are unchanged. Their internal counts obey (1), and there are at least $8-(a+1)=k+1$ distinct ones.

Enumerate nondecreasing lists of $v$ masks from $1$ through $\min(30,2^k-1)$, followed by $2k+3-v$ empty items. A mask is the sum of the bits of its observers. Sort the agents by nondecreasing numbers of cheap items, keeping every order of ties. This covers every instance since the degree order is unchanged by sorting the occurrences. Require at least $k+1$ different positive labels, strict surplus on every nonempty group and (1) on the proper subsets.

The [certificate (`words.xz` in `efx-sixteen.zip`)](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-13/efx-sixteen.zip) gives one owner digit per item, numbered from zero, or the letter Q for a different construction. Identical consecutive records use a repetition count. The [verifier](verify.cpp) reconstructs every list. A digit word must assign every item, with each pile of size two or three. It checks every own deletion against every rival and the external bound at integer prices $(0,1)$ and $(1,2)$. With normalized high price one the low prices are $0$ and $1/2$. Each inequality is affine in that low price, so the entire interval follows. No search completeness assumption is needed.

$$
\begin{array}{rr|r|r|r|r}
 k&v&\text{Lists}&\text{Retained}&\text{Partitions}&\text{Q}\\\hline
 3&7&1{,}716&54&54&0\\
 4&8&319{,}770&13{,}083&13{,}083&0\\
 4&9&817{,}190&27{,}431&27{,}426&5\\
 5&9&163{,}011{,}640&3{,}500{,}634&3{,}500{,}634&0\\
 5&10&635{,}745{,}396&12{,}294{,}584&12{,}294{,}577&7
\end{array}
$$

## The twelve Q records

Here $L=12$. Write $R=\overline S$. The verifier requires two agents in $R$ such that every nonempty **proper** subset of $R$ meeting either one has local surplus at least six. For $k=4$ it also requires exactly five distinct residual nonempty labels. We return to the full instance, leaving the tentative allocation on $S$ unused.

Suppose some item of $N(S)$ is cheap to someone in $R$. Match four cheap items each to the two indicated agents and one to every other agent. For Hall, a group missing the two has only unit demands. If its part in $R$ meets either agent and is proper in $R$, that part sees at least six extra items locally, and its part in $S$ can cover its own demand with disjoint items of $N(S)$. The whole of $R$ sees $k+5$ local items and at least one more. A strict enlargement of $R$ other than the full population has five agents, who see at least eleven items by the private-item bound. The full demand is twelve. All inequalities hold. Use the two quadruples as in Section 2.

If $N(S)$ is entirely internal then $k=5$ would violate the private-item bound. At $k=4$ the original eight-label requirement forces the three removed positive labels to be distinct. They are therefore the two private items and one shared item of $S$. Give one of these agents her private item and the shared item. Give the other her private item and one empty item. The second agent sees a high item in the first pair. All items left are high to both agents. The remaining four agents have twelve items. Apply [He and Tao, version 3](https://arxiv.org/abs/2606.08872v3). Every pile is nonempty by positivity. If a pile has size at most two, comparing to it bounds every other deletion by $2r$ and the same is immediate for its owner. Otherwise all four sizes are three. Thus all local deletions compare successfully with the two external pairs, which cost $2r$ to everyone in $R$.

This exhausts the Q records. Together with the separation lemma and the preceding section this proves Theorem K. $\square$

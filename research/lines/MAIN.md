# The boundary theorem

Let $n$ agents divide $m=2n+s$ labelled indivisible chores, with $1\le s\le n$. Each agent has additive costs from one common pair $1,r$, $r\ge1$. An agent sees the chores cheap to her. Retain the given cheap and high labels when the costs coincide. The mask of a chore is the set of agents seeing it. A chore with an empty mask is called empty. For a group $A$ put
$$
 N(A)=\{\text{chores seen by at least one member of } A\},\qquad
 f(A)=|N(A)|-|A|,\qquad \lambda=\min_{A\ne\varnothing} f(A).
$$
A complete allocation partitions the chores into piles $X_i$. It is EFX if
$$
       c_i(X_i\setminus\{z\})\le c_i(X_l)
           \qquad\text{for every } i\ne l\text{ and }z\in X_i.
$$

**Theorem AC.** If $\lambda\ge s$, a complete EFX allocation exists. For explicit items and rational prices there is a polynomial-time construction.

The theorem allows all counts $n+s+j$ of nonempty chores, $0\le j\le n$, and arbitrary numbers of distinct cost rows. For example, with six agents and seventeen chores it suffices that every nonempty group sees at least five more chores than members. Only the union matters. Each member may see a much smaller set than the whole group.

## Why equality needs a different argument

The earlier construction at surplus $s+1$ starts from an agent belonging to no group of surplus $s$. When there is no such agent, the largest tight groups partition the agents. We use the groups of surplus at most $s+1$ to decide between two constructions. Either start with two owners and extend a system of directed cycles, or move private chores across the tight groups. With only one extra nonempty chore, we sometimes assign two empty chores to a single agent. The proof below includes the earlier construction.

## Small prices

For $1\le r<2$, let the first $s$ agents pick once, followed by two rounds of all agents in order. Each pick minimizes own cost among remaining chores. Among equal counts the earlier agent wins term by term. The later one compares all but her last pick to the next picks of the earlier agent. The excess cost is at most $r-1\le1$. The same argument in the two full rounds works for a short owner against a long one. A long owner can delete her first pick, a cheapest one, and compare term by term against a short owner. Henceforth $r\ge2$ and $h=\lfloor r\rfloor$.

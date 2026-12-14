# Partition of the proof

At $1\le r<2$ let the first $s$ owners pick once, then everyone pick twice in two full rounds. Each pick minimizes own cost. Among equal lengths the earlier owner wins termwise. The later one compares all but the last pick with the next picks of the earlier owner, leaving a difference of at most $r-1$ before deletion. The same argument in the full rounds works for shorter piles against longer ones. A long owner may delete her first, cheapest pick and compare termwise against a short owner. Lengths at most three give (1). Henceforth $r\ge2$.

**Earlier cases.** At $j=s-2$ use AL in *Open chains for chore EFX*. For six owners use the six-agent corollary in Section 16 of the AJ and AK note at $j\ge s-1$. That result includes the upper inventory theorem AI and its projection. Its seventeen-item private-pair argument invokes the earlier computer-assisted five-agent theorem. At eighteen the analogous branch uses the finite lemma AK. These notes are included in the archive.

## Remaining cases

For the rest of this proof
$$
 -2\le j\le2,\qquad\text{or}\qquad n=s=6,\ j=3 .
$$
The lower bound follows by taking $A=V$. Complementation gives, for $Z\subsetneq V$,
$$
 M(Z)=L-|N(V\setminus Z)|\le |Z|+j+2. \tag{2}
$$
Sections 3 to 5 handle any proper group with $M(Z)>2|Z|$ and all $j\le0$. We then have the additional cap
$$
                    M(Z)\le2|Z| \quad(Z\subsetneq V). \tag{3}
$$

**Matching convention.** A cheap slot at an owner accepts every item she sees. For prescribed demands use Hall's inequalities on owner subsets. With mandatory and optional slots first cover the mandatory ones and then augment. To cover every item, test Hall on items against all slots. With common upper capacity $q$, this amounts to checking $M(Z)\le q|Z|$ for every group including the full set. With one spare allowed increase the right side by one, using a universal slot.

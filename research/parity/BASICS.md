# Comparisons and two previous lemmas

For $1\le r<2$, let the first $s$ agents pick once, followed by two rounds of all agents in order. Each picks a cheapest item remaining. With equal counts the earlier owner wins termwise. The later owner compares all but her last pick against the next picks of the earlier one, bounding the excess by $r-1\le1$. The two full rounds suffice for a short owner against a long one. A long owner may delete her first pick, cheapest in her pile, and compare termwise against a short one. Henceforth put $H=\lfloor r\rfloor\ge2$.

**Singleton exchange.** Start from partial EFX. Each waiting agent holds a singleton and has a distinct cheap item reserved. In turn she trades her singleton for a minimum pile in her view, possibly her own, and adds her reserved item. Her worst deletion leaves the old minimum, at most $r$. A displaced owner now holds a singleton. Other agents see just a permutation and one increase, and other waiters retain singletons.

**The count $j=-1$.** Set aside $n$ empty items. Match all $n+s-1$ visible items to one cheap slot per agent plus a second on any $s-1$ owners. This fits by Hall's theorem. Reserve a single owner's cheap singleton and give her the one remaining empty item in its place. Each cheap pair leaves one, so exchange applies. Restore an empty item per pile, raising old comparisons equally. A new item is at least as costly as any old one.

## Inputs to the reduction

Write $M(Z)$ for the number of visible items seen only within $Z$. Use the core lemmas in Section 2 of each bundled note AC and AG. In local parameters $k,b,l$ for population, excess over $2k$ and missing empty items, assume $b\ge1$, $0\le l\le k$, $M(Z)\le3|Z|$ and $b-(H-1)l\le k$ if $l>0$.

* AC requires $\lambda\ge b$ and $M(Z)\le2|Z|+b$.
* AG requires $\lambda\ge b-1$, $b\ge5$ and $0\le l\le b-2$.

Both give nonempty EFX with deletions bounded by $2r$. For AC with $2\le l<b$ and $b>(H-1)l$, there are no singletons. Indeed its root, cycle and two-side rules use ordinary long piles or mixed piles without exchange in this range. At $l=0$ the AC round also has no singletons.

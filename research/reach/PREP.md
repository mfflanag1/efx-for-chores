# Preliminaries

The hypothesis gives $-3\le j$ by taking $A=V$. Complementation gives
$$
       M(Z)\le |Z|+j+3\qquad(Z\subsetneq V). \tag{2}
$$
There are $n-j$ empty items. Call a proper group overloaded if it confines more than twice its size in visible items. Sections 3 to 7 cover every instance with an overloaded group, and also all $j\le0$. Sections 8 to 11 handle the other cases.

**Low prices.** At $r\le2$ the first $s$ owners pick once, followed by two full rounds in the same order, always choosing a cheapest remaining chore. Among equal lengths an earlier owner wins termwise. A later owner can compare all but her last pick with the next picks of the earlier one. Her total exceeds the other's by at most $r-1$ before deletion. A short owner compares the two full rounds in the same way against a long owner. A long owner can delete her first, cheapest pick and compare the two remaining picks termwise against a short owner. Lengths at most three give (1). Henceforth $r>2$.

## Two matching rules

A cheap slot at an owner accepts all items she sees. Test exact demands by Hall on owner groups. With lower and upper capacities, first cover the mandatory slots. Then augment to the desired cardinality using all slots, keeping mandatory slots covered. Thus one may test mandatory coverage and full item coverage independently. For the latter test Hall on item sets. With upper capacities $b_i$ one needs only check that items confined to every group number at most the sum of its capacities, including the whole population. To allow one spare, increase each right side by one using a universal slot.

**Singleton exchange.** In partial EFX let several waiting owners have singleton piles and a distinct cheap item each held aside. In turn a waiting owner exchanges her singleton with a cheapest pile in her view, possibly her own. She then adds her held item. Her worst deletion leaves at most the old minimum, at most $r$. A displaced owner holds a singleton. Other comparisons survive the permutation and one increase, and other waiting owners still have singletons.

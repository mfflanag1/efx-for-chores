# Exchanges and the four-owner exception

**Singleton exchange.** Start in partial EFX with each waiting owner holding a singleton and with one distinct cheap item reserved for her. In turn she trades her singleton for a cheapest pile in her view, possibly her own, then adds her reserved item. Her worst deletion leaves at most the old minimum, at most $r$. A displaced owner holds a singleton. Other comparisons persist under the permutation and one increase. Other waiting owners retain singletons.

In Section 4, after replacing the singles, all initial piles cost at least two if triples are present. Otherwise even a singleton suffices against a cheap pair. Hence all initial deletions are safe and cost at most $r$. Exchange preserves this bound. Appending an empty item to each pile raises all comparisons equally, since each new item is as costly as any old one. This yields (1).

## Nine items confined to four owners

At $a=4$ necessarily $n=s=6,j=3,w=9$. Call the other owners $R$. They see six items collectively and at least five each. At least two of those items are seen in $T$, since $R$ confines at most four by minimality.

Suppose two distinct owners in $T$ see two distinct items from these six, one each. Give them those items and match the nine internal chores as pairs with one third item on a different owner. This fits by Section 3. Every pile in $T$ costs at least $2r$ to each member of $R$. On the four remaining visible items match lengths three and one in $R$, since each sees at least three. Replace the single by an empty item, exchange and append an empty item to each. The preceding argument permits the return.

**Otherwise**, all incidences from $T$ to the six items use the same owner $v$. Reserve an outside item seen by $v$ for her. Match a cheap internal pair per member of $T$ and a cheap pair from the other five items per member of $R$. Each in $R$ sees at least four of those five. Give the spare internal item to one in $R$. Send the two other spares to $v$ and a different member of $T$, giving $v$ her reservation. Append empties elsewhere. Every pile costs at least $r+2$ to every rival except possibly $v$, who leaves two. All other deletions leave at most $r+1$. This proves (1).

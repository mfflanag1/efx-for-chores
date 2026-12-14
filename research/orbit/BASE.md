# Where a base matching can fail

Write $K$ for the owners needing bases, $k=n-F_0$ and $b=s-F_0$. The pool after removing fixed triples and reservations has $k+b$ visible items. No item has lost all observers in $K$. Indeed all items confined to the fixed owners were used, and every deleted item in $D$ had an observer outside $T$. In this section $M'$ counts pool items confined within a subset of $K$.

Let $g(A)$ count the neighbors of nonempty $A\subseteq K$ in the pool minus $|A|$. Take as classes only those supplying a reservation or an item to a fixed triple. Their stocks are seen within $K$ only in their own class. All other owners are called outside.

Start with the outside members of $A$ if any, else with its part in a class losing one item if possible. That part has original surplus at least $t$ and loses at most one item. Every further class adds at least its participating size in new neighbors, using the preserved stock matchings. A class supplying a fixed triple also keeps such a matching, since it lost just one item from a stock with one extra neighbor on every nonempty subset. Thus
$$
 g(A)\ge t-1
$$
except possibly for $A$ contained entirely within the double supplier, when $g(A)\ge t-2$. Consequently first slots fit.

## Item-side Hall with two slots

For proper $Z\subset K$ of size $z$ we have
$$
 M'(Z)=z+b-g(K\setminus Z)\le z+3-F_0. \tag{3}
$$
In the double-supplier exception allow one more on the right, but only for $z\ge4$. Indeed at least $j-2\ge3$ other classes are in $Z$. Equality at three forces $j=s=5$ and those three classes are singletons. By (C) none can have excess three. Thus the double supplier has excess five and is the entire complement, retaining surplus at least three from stock alone.

The full count fits since $n>s$. With no fixed owners, singletons use the original cap of two. Thus the only possible shortages are a pair confining five pool items when $F_0=0$, or a singleton confining three when $F_0=1$. If there is no shortage, augment the first slots to cover the pool.

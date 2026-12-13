# Moving outside chores to the removed group

Write $e=C-(3k-4)$. In the following table $T$ confines $2a+1$ items and there are $k+2$ globally empty chores. The last column is the number of transfers needed to use the last round with two waiting singles.

$$
\begin{array}{ccc|cc|cc}
 n&s&j&a&k&C&e\\ \hline
 6&5&2&4&2&4&2\\
 6&6&1&3&3&6&1\\
 6&6&2&4&2&5&3\\
 7&6&2&4&3&6&1\\
 7&7&2&4&3&7&2\\
 8&8&2&4&4&9&1
\end{array}
$$

Join owners in $T$ to the outside items they see. If there is a matching of size $e$, give those owners their matched items. Match cheap internal pairs plus one internal third on a different member of $T$, possible since $a>e$ and $T$ is minimal. They still leave at most two and cost at least $2r$ from across the cut.

Match two singles and $k-2$ triples in $R$. The total is now $3k-4$. Each proper nonempty group of size $z$ sees at least $z+s-3-e$ of these items. The required extras above single slots are at most $2(k-2)$, and $s-3-e=2(k-2)$ by definition. Use the exchange and last round of Section 4.

## Without enough transfers

Now suppose no matching of size $e$ exists. Give $T$ internal pairs, keeping the one spare internal item $b$ for $R$. For $e=1$ there are no crossing edges. Append three empty items to distinct pairs in $T$ and an arbitrary outside item to the fourth pair if present. In $R$ match one or two cheap items each, then append $b$ and the remaining $k-1$ empty items, one per owner. The three rows give respectively six, five or eight cheap items for three, three or four owners. After any transfer each proper group still sees at least twice its size. All deletions leave at most $r+1$. Every pile costs at least $r+1$ to every rival, since a pile containing $b$ also has an outside item.

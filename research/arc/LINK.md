# Two choices allow all links to be completed

The outgoing item found by Section 8 is one possible offer for the following position. A second choice is needed. Call the first item $a$ and save its plan, including the incoming item used. Resume from the cheap triple just before the replacement. Use $a$ as the fixed item $p$ in another walk with the same donor choices. The second walk produces an outgoing item $b$ different from $a$. Just before that replacement the cheap triple contains **both** $a,b$.

Thus the two choices occur together in a reachable triple, as required by the next walk. Their final plans can use different states and different incoming choices. Only the selected plan is executed.

## Finish within and between components

Order the positions of each component arbitrarily. The first position offers two of its stock items, retaining the other two items of its triple in each plan. This leaves at least one stock item on its base. Run the two-choice rule along the list. At the last position select an outgoing item belonging to the stock. Such a choice exists since the two offers occur together and at most one item in that triple comes from $D$.

Trace the saved choices backwards. At each step the incoming item selects the preceding plan. Independence in Section 7 ensures that no owner or original item is used by two different positions. Each transferred item is removed once and used once. The only unfinished pile within the component is the first base. When there is just one position choose its stock offer directly.

Send the last selected item to the first base of the next component with positions, cyclically. There are at least two such components. Each first pile contains stock from distinct components, so no rival outside $T$ sees all of it. Give an empty item to the pair holder and to each remaining single. Their number is $n-j$.

Every unfixed pile has size two or three, with at most one high item. Deletions cost at most $r+1$ against rival piles costing at least $r+1$ to these owners, including fixed triples by Section 7. Fixed owners leave two against piles of size at least two. This proves (1). Saving back pointers to two plans per position and retaining the local changes is polynomial.

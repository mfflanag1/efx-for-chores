# A return that fails at eighteen chores

This example isolates the limitation in the private-pair step of Section 13. It also provides a regression test for future strengthenings. Number agents and items starting at zero. Set $r=3$ and use the following masks, with bit $i$ indicating an observer $i$.
$$
 \begin{array}{c|rrrr}
  \text{Item labels}&0\text{--}3&4&5\text{--}9&10\text{--}17\\\hline
  \text{Mask}&1&63&62&60
 \end{array}
$$
All items are visible. The minimum surplus is four, attained by owner zero alone. Give her items $0,1$ and temporarily remove her. Renumber the remaining items by subtracting two.

**First allocation.** The following five piles in owner order are EFX.
$$
 (0,1,2,3),\quad(4,8,9),\quad(5,10,11),\quad(6,12,13),\quad(7,14,15).
$$
The first remaining owner holds two high and two cheap items, so her worst deletion leaves seven. She sees every rival triple at seven. The other owners have cheap triples. But the returning pair costs her only six. The five-agent theorem supplies existence, and choosing an arbitrary EFX allocation from its domain cannot justify this return.

**Second allocation.** Use the same reduced labels and choose
$$
 (2,3,4),\quad(8,9,10),\quad(0,1),\quad(11,12,13,14),\quad(15,5,6,7).
$$
The third remaining owner holds two high items and faces piles costing at least three. The other owners have cheap triples or quadruples, so every deletion leaves at most three and every rival pile costs at least three. Now the pair can return. The test file `return_test.py` verifies both five-agent allocations and checks every comparison upon restoration.

## Next question

For five owners with sixteen chores, surplus at least four and at least two empty items, is there always an EFX allocation with every deletion costing at most $2r$? A positive answer would remove the private-item qualification in Part 3. The example only rules out using an arbitrary EFX witness.

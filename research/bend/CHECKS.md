# Construction and verification

At six or seven owners, all group tests and all choices of recipients have bounded size. Ordinary matching suffices for the slot tests. The two finite searches certify the classification once. The constructor tries the indicated assignments and needs no census at run time. At the higher visible counts the prior constructions apply, including a bounded search on five owners in one branch. All price comparisons use polynomial bit length.

**Why the last family matters.** Take the visible masks below in order, followed by three zeros. Bit $i$ designates owner $i$, starting at zero.
$$
 1,\ 1,\ 2,\ 3,\ 4,\ 5,\ 9,\ 9,\ 17,\ 17,\ 33,\ 33,\ 63,\ 63,\ 63 .
$$
The minimum surplus is four. Neither three disjoint pairs nor three cheap fours with three cheap singles are available. The six piles below use the original item positions and satisfy (1) for every $r\ge2$.
$$
 (0,1,12),\quad(2,3,13),\quad(4,5,14),\quad
 (6,7,17),\quad(8,9,16),\quad(10,11,15).
$$

## What was checked

A verifier with no imports from the allocation code checked 5,878 distinct labelled profiles on 47,042 intervals and rays, representing 8,576,390 directed deletion comparisons. Of these profiles, 1,174 require the extra scope of AP. The verifier checks all nonempty groups, the partition, the deletion ceiling and coverage of all prices. For a fixed assignment the inequalities are affine. Test both endpoints or, on a ray, the initial point and the slope.

Additional tests at exact prices and on supplied assignments made 525,617 comparisons. They include 602 constructor inputs and direct tests of the protected triple. These tests exposed a necessary reservation in Section 5. If the outside pair matching consumes both items seen by $v$, she may miss both spares but see a rival pile in full. Reserving one for her before matching prevents this.

The classification of Section 12 is exhaustive under its hypotheses. The allocation tests sample profiles. Earlier five-agent tables were not regenerated. This is a local proof proposal with independent mathematical review pending. The smaller surplus cases and unrestricted six-agent existence remain open here.

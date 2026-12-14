# Verification and scope

**The finite input to AK.** The Python enumeration sorts the five singleton multiplicities, then assigns all pair multiplicities in fixed order. It retains 20,145 prefixes at $l=2$ and 90,821 at $l=3$ after the cap and pairing tests. It finds zero and four residual patterns up to permutation respectively.

A separate C++ implementation keeps every owner labelling. It enumerates pair counts first and uses a graph on item positions for the disjoint matching test. It tests all owner subsets directly for each active set. It considers subsets of the ten possible triple masks covering every still viable inactive set and checks the resulting words. There are 45,411 and 264,804 labelled small-mask profiles respectively. Zero exceptions survive at two. At three there are 75 labelled exceptions, each with eleven items, three private to one owner and exactly two per other owner after ignoring that first owner's bit. This is enough for the construction even without the orbit list.

**Other evidence.** The exact verifier checked 1,859 labelled profiles on 5,924 intervals and final rays, representing 1,647,938 directed deletion comparisons. For fixed piles, test both endpoints of each bounded interval and on rays the initial point and the slope. The verifier also checked caps and every nonempty group's surplus. Direct Hall tests agreed with the graph on 9,088 marked and 1,427 dummy decisions. A separate computation checked odd counts in the exhibited cuts.

Four profiles forced isolated marks at every owner. An alternative maximizing deletion on these profiles exercised 160 linked assignments. Fifty local tests exercised 1,275 changes of holder. These local inputs test the walk in isolation. The five-agent tests covered the 75 exceptional submultisets with all four possible counts of universal items among the last three, plus other profiles. They included 378 six-agent returns.

## Dependencies and limits

The archive includes the earlier AC, AG, AH and AI notes and the five-agent manuscript. The earlier five-agent tables were not regenerated. New checks and proofs were produced in one session. Independent mathematical review remains pending.

The guarantee in AJ still uses a three-slot cap. The six-agent corollary removes it at the stated visible counts. Neither the lower counts at this surplus nor unrestricted six-agent existence follow in general. There is no Pareto claim.

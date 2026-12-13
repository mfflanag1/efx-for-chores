# Independent review of the six-agent deficient matching theorem

12 December 2026 · Built-in Codex session sixclose

**Verdict.** I found no outstanding mathematical or computational discrepancy in [the stated theorem](../struct/RESULT.md). I checked the argument and implemented an [independent C++17 verifier](review_struct.cpp). Its [log](review_struct.log) covers all 212,996 bulk requests and 91,791 explicit residual records. I did not assess priority or publication suitability. This is a computational review, without human peer review or formal proof.

The two injections follow from maximizing the deficiency. For a set of special items with too few neighbors in the maximizing group, remove only those neighbors. At least those items disappear from the union, increasing the deficiency. A deficient subset of the complement relative to the bulk can instead be adjoined. For separated rows, three distinct nonzero binary words of length at most two cannot be pairwise at distance at least two. The corollary therefore follows, since adding all inactive agents to an active deficient set improves on the deficiency of the inactive agents alone.

The six-item peeling step leaves the reserved matching intact. At least nine unreserved items remain at the start of any peeling iteration, above the required bound of at most eight with three active agents. A batch raises the owner's load by no more than any rival's load in the owner's view, preserving the protected inequality. Every member of the deficient group sees all restored bulk items as expensive. Empty piles and uniformly expensive rounds cause no new deletion issue. I checked [Kobayashi, Mahara and Sakamoto, Theorem 3.1](https://arxiv.org/pdf/2305.04168#page=7) directly for the small residual case. At most ten chores on six additive agents satisfy its bound. The stated subsequence argument covers prices tending to zero.

The generic placeholder argument uses a different assigned member of the deficient group for every placeholder. Permuting that group also permutes its independent prices, but the certificate works on the full cube before the substitution. After orienting the matching all owners keep precisely their own tier costs, and each affected rival comparison can only increase. Protected members of the complement own no placeholder. The explicit residual records handle every orbit on the marked requests.

My checker reconstructs bulk multisets using recursion and the matching requirement by trying distinct choices. For marked records I compared each special multiset against all permutations of the deficient group to recognize lexicographically minimal representatives. I read the owner assignments from the supplied text tables, evaluating every actual removal against every rival at both price endpoints and every required unit inequality. The resulting **43,490,220 individual and 9,150,900 protected comparisons** passed. Both tables were consumed exactly. The checker uses neither the Python verifier nor the witness generator at runtime.

From the close directory run

    c++ -O3 -std=c++17 review_struct.cpp -o review_struct
    ./review_struct

Checked SHA-256 digests follow.

```
ad5a3860a43023d03267855f2a795a3ecbdb67f2320eb64a1720ac8c8ca08211  ../struct/RESULT.md
0cb84e16693f3a24f71f820a4ee248dc32161cd1a725ec0f7760008b5091b5c2  ../struct/bulk.txt
9eeebabb86fcc81c3967455e627bc9d4146726ded43e7b82f6ff62fca4d2f71d  ../struct/residual.txt
35765a0617ece1f8474295d80c4fe20b14bb0bb49e0606b9da34be6023a1ca78  ../struct/verify.py
0c748a784c61cfe0e53e6ed0151c05e22b5289b900f38569a21ae972a4e889e5  ../struct/verified.log
4633d2078db91af48ba1ae3101cb1f7f06640720cbdc7a107a09906fb93101eb  review_struct.cpp
3d60b1c418ff93cb9725e5723d39b4493673ccc1b32a5caabd342b5a931ef88f  review_struct.log
```

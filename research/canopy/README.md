# Chore EFX with a variable number of high chores

[23-page local draft](output/pdf/efx-canopy.pdf) · [Statement](MAIN.md) · [Proof checks](CHECKS.md) · [Plan before the extension](PLAN.md)

For common additive positive costs normalized to $1,r$, put $m=2n+s$ and let $n+s+j$ chores be cheap to someone. Theorem AG gives complete EFX for $5\le s\le n$, $0\le j\le s-2$ if each nonempty group sees at least $s-1$ more cheap chores than members. This is a proposed hand proof pending independent review. An instance outside the hypotheses can still have EFX.

The new proof uses an [extra edge](EDGES.md), a [partition of the unused items](GROUPS.md), [private chores in overloaded groups](OVERLOAD.md), [distinct owner matching](COMPRESS.md) and [two mandatory slots](WIDE.md) after a projection. Sections 16 to 22 adapt the earlier small-inventory proof. The small six-agent example in Section 7 defeats one attempted intermediate step. It has an EFX allocation and is included under the tag `fork`.

## Constructor

Each nonnegative integer mask has bit $i$ set exactly when zero-based agent $i$ sees that chore. Keep separate positions for identical masks. Pass a ratio as an integer, exact string or Fraction. The returned piles list original item positions.

~~~python
from allocate import allocate
x = [63]*4 + [1,1,2,2,4,4,8,8] + [48]*4 + [0,0]
events = []
print(allocate(6,x,"7/2",trace=events), events)
~~~

## Reproduce

After extraction enter `efx-canopy/canopy`. The standard-library replay checks the manifest, hypotheses, partitions and directed item deletions at both ends of each interval. On rays it checks the slope. The log labels are diagnostic and do not certify a branch. Use a writable extraction for the full replay.

~~~sh
python3 -B replay.py
python3 -B replay.py --all
~~~

Full reproduction used Python 3.13.5, NetworkX 3.7, Pandoc and TeX Live 2026 with New TX fonts. The full replay regenerates every witness and test transcript, runs the three-pass PDF build and checks the exact bytes. Versions can affect tie choices and PDF hashes. Run `python3 -B package.py` to regenerate the archive. No internet or prior packages of the proof are required after the software dependencies are present.

* `generate.py` and `audit.py` supply interval certificates and a verifier independent of the allocation code. Endpoints and slopes are integer calculations. For a fixed board all cost inequalities are affine. The generation rule need only find intervals that the verifier subsequently accepts.
* `census.py` uses direct subsets instead of cuts and treats all triples of observers on five agents at the specified inventory and exact surplus. All such masks meet. The test bypasses the disjoint-pair search for this reason.
* `challenge.py` inspects every intermediate graph inequality on the designated structured tests. The order of the two marked owners determines which piles get the first two increments.
* `wide_test.py` enumerates three-agent masks at the indicated projected parameters and samples four to seven agents. It tests every eligible compression on those cases. One final alternating graph is supplied directly to the continuation. This last check does not establish that the default algorithm reaches this graph.

The evidence concerns EFX alone. The reference code and all checks were prepared in the same research session.

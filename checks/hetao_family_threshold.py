"""Exact EFX+PO threshold for the extended He-Tao family I(a,b) = (H,X,Y) = (n-1, a+1, b+1).

Claim checked: for a >= b >= 2 the set of r > 1 at which no EFX allocation is PO is exactly (a+1, inf).
"""
import json, sys, time
from fractions import Fraction as F
from search_efx_po import efx_po_gaps
from efx_decider import _cells, inside

out = []
for n in range(4, int(sys.argv[1]) + 1):
    for b in range(2, n // 2 + 1):
        a = n - b
        t0 = time.time()
        gaps, rects = efx_po_gaps(a, b, (n - 1, a + 1, b + 1, 0))
        pts = sorted({e for IA, IB in rects for e in IA + IB if e is not None})
        # failing set is (a+1, inf) iff every gap representative exceeds a+1 and a+1 + small is a gap
        rec = dict(a=a, b=b, threshold=str(a + 1), fails_exactly_above_threshold=bool(gaps) and min(gaps) > a + 1 and max(pts) == a + 1,
                   largest_covered_endpoint=str(max(pts)), seconds=round(time.time() - t0, 1))
        out.append(rec); print(json.dumps(rec), flush=True)
print(json.dumps(dict(family=out)))

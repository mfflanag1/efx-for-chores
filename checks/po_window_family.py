import os, sys, json, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from fractions import Fraction as F
from search_efx_po import efx_po_gaps
from efx_decider import inside
out = []
for a, b, prof in [(4, 2, (4, 9, 3, 0)), (5, 2, (5, 11, 3, 0)), (5, 3, (6, 11, 4, 0)), (6, 2, (6, 13, 3, 0))]:
    t = time.time()
    gaps, rects = efx_po_gaps(a, b, prof)
    pts = sorted({e for IA, IB in rects for e in IA + IB if e is not None} | {F(1)})
    grid = pts + [pts[-1] + 1]
    cov = lambda r: any(inside(IA, r) and inside(IB, r) for IA, IB in rects)
    fail = []
    for lo, hi in zip(grid, grid[1:]):
        if not cov((lo + hi) / 2): fail.append(('open', str(lo), str(hi)))
        if not cov(hi): fail.append(('point', str(hi)))
    rec = dict(a=a, b=b, HXYD=prof, failing_pieces=fail, seconds=round(time.time() - t))
    print(rec, flush=True); out.append(rec)
json.dump(out, open(os.path.join(HERE, 'logs', 'po_window_family.json'), 'w'), indent=1)

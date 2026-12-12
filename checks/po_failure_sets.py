"""Exact failing set {r > 1 : no EFX allocation is PO} on the diagonal r_A = r_B = r,
for every failing profile recorded in the EFX+PO search logs."""
import json, glob
from fractions import Fraction as F
from search_efx_po import efx_po_gaps
from efx_decider import _cells, inside

def failing_set(a, b, prof):
    gaps, rects = efx_po_gaps(a, b, tuple(prof))
    pts = sorted({e for IA, IB in rects for e in IA + IB if e is not None} | {F(1)})
    cov = lambda r: any(inside(IA, r) and inside(IB, r) for IA, IB in rects)
    # describe as union of intervals between consecutive breakpoints
    segs = []
    grid = pts + [pts[-1] + 1]
    for lo, hi in zip(grid, grid[1:]):
        mid = (lo + hi) / 2
        for kind, r in (("open", mid), ("pt", hi)):
            segs.append((kind, r, cov(r), lo))
    # infimum of failing set and whether failing set is an up-ray (r = 1 itself is always fine)
    first_bad = next(i for i, (k, r, c, lo) in enumerate(segs) if not c)
    upray = all(not c for k, r, c, lo in segs[first_bad:])
    k, r, _, lo = segs[first_bad]
    inf = str(lo) if k == "open" else str(r)
    return dict(failing_from=("(" if k == "open" else "[") + inf, up_ray=upray)

out = []
seen = set()
for f in sorted(glob.glob("logs/efx_po_n*.json")):
    try: d = json.load(open(f))
    except Exception: continue
    for x in d["failures"]:
        key = (x["a"], x["b"], tuple(x["HXYD"]))
        if key in seen: continue
        seen.add(key)
        rec = dict(a=x["a"], b=x["b"], HXYD=x["HXYD"], **failing_set(*key))
        out.append(rec); print(json.dumps(rec))
json.dump(out, open("logs/po_failure_sets.json", "w"), indent=1)

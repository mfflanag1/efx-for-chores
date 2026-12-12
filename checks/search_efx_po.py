"""Extension 2: EFX + Pareto optimality for two agent types on a common pair {1,r}, r>1.

PO characterisation (proved in EXTENSIONS_EXPLORATION.md, validated by `validate`):
an allocation is PO  <=>  fPO  <=>  it has one of the forms
  (i)   no A-bundle holds Y and no B-bundle holds X,
  (ii)  every A-bundle consists of X only,
  (iii) every B-bundle consists of Y only.
Usage: search_efx_po.py validate | search n_min n_max extra
"""
import sys, json, time, itertools
from fractions import Fraction as F
from efx_decider import rectangles, inside, _cells
from brute_general import allocations, cost

FORMS = {
    "separated": (lambda v: v[2] == 0, lambda v: v[1] == 0),
    "A only X": (lambda v: v[0] == v[2] == v[3] == 0, None),
    "B only Y": (None, lambda v: v[0] == v[1] == v[3] == 0),
}


def po_form(A, B):
    sep = all(v[2] == 0 for v in A) and all(v[1] == 0 for v in B)
    ax = all(v[0] == v[2] == v[3] == 0 for v in A)
    by = all(v[0] == v[1] == v[3] == 0 for v in B)
    return sep or ax or by


def brute_po(a, b, tot, r):
    cA, cB = (r, 1, r, 1), (r, r, 1, 1)
    allocs = list(allocations(a, b, tot))
    vec = [(sorted(cost(cA, v) for v in A), sorted(cost(cB, v) for v in B)) for A, B in allocs]
    out = []
    for k, (A, B) in enumerate(allocs):
        sa, sb = vec[k]
        dominated = any(all(x <= y for x, y in zip(ta, sa)) and all(x <= y for x, y in zip(tb, sb))
                        and (ta != sa or tb != sb) for ta, tb in vec)
        out.append(((A, B), not dominated))
    return out


def validate():
    count = 0
    for n in range(2, 5):
        for a in range(1, n):
            b = n - a
            for m in range(1, 8):
                for tot in itertools.product(range(m + 1), repeat=4):
                    if sum(tot) != m: continue
                    for r in (F(3, 2), F(2), F(7, 3)):
                        for (A, B), po in brute_po(a, b, tot, r):
                            if po != po_form(A, B):
                                raise SystemExit(("PO characterisation fails", a, b, tot, r, A, B, po))
                            count += 1
    return dict(allocations_checked=count, ratios=["3/2", "2", "7/3"], n="2..4", m="1..7",
                result="brute-force Pareto check agrees with the three-form characterisation")


def efx_po_gaps(a, b, tot):
    rects = []
    for allowA, allowB in FORMS.values():
        rects += [(IA, IB) for _, _, IA, IB in rectangles(a, b, tot, F(1), allowA, allowB)]
    pts = [e for IA, IB in rects for e in IA + IB if e is not None]
    gaps = []
    for r in _cells(pts, F(1)):
        if r == 1: continue
        if not any(inside(IA, r) and inside(IB, r) for IA, IB in rects):
            gaps.append(r)
    return gaps, rects


def search(n_lo, n_hi, extra):
    t0 = time.time()
    res = dict(domain=f"n={n_lo}..{n_hi}, 1<=b<=a, m=1..2n+{extra}", profiles=0, failures=[])
    best = {}
    for n in range(n_lo, n_hi + 1):
        for b in range(1, n // 2 + 1):
            a = n - b
            for m in range(1, 2 * n + extra + 1):
                for tot in itertools.product(range(m + 1), repeat=3):
                    d = m - sum(tot)
                    if d < 0: continue
                    prof = tot + (d,)
                    gaps, rects = efx_po_gaps(a, b, prof)
                    res["profiles"] += 1
                    if gaps:
                        # describe the failing set exactly: endpoints of covered region
                        res["failures"].append(dict(a=a, b=b, HXYD=prof, min_gap_rep=str(min(gaps))))
                        key = (a, b)
                        if key not in best or min(gaps) < best[key][0]:
                            best[key] = (min(gaps), prof)
        print(f"n={n}: {res['profiles']} profiles, {time.time()-t0:.0f}s", file=sys.stderr, flush=True)
    res["lowest_failing_cell_by_groups"] = {f"{k[0]},{k[1]}": [str(v[0]), v[1]] for k, v in best.items()}
    res["seconds"] = round(time.time() - t0)
    return res


if __name__ == "__main__":
    if sys.argv[1] == "validate":
        print(json.dumps(validate(), indent=1))
    else:
        print(json.dumps(search(*map(int, sys.argv[2:5])), indent=1))

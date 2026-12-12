"""Extension 1: two agent types with type-specific bi-valued costs {1,r_A}, {1,r_B}.

For every multiplicity profile in the domain, decide exactly (over all real
r_A, r_B >= 1) whether some ratio pair has no EFX allocation.
Usage: search_type_specific.py n_min n_max extra   (m runs over 2n+1 .. 2n+extra)
"""
import sys, json, time, itertools
from fractions import Fraction as F
from efx_decider import rectangles, uncovered

n_lo, n_hi, extra = map(int, sys.argv[1:4])
out = dict(domain=f"n={n_lo}..{n_hi}, a,b>=2, m=2n+1..2n+{extra}, all (H,X,Y,D)", profiles=0,
           counterexamples=[], seconds=0)
t0 = time.time()
for n in range(n_lo, n_hi + 1):
    for b in range(2, n // 2 + 1):
        a = n - b
        for m in range(2 * n + 1, 2 * n + extra + 1):
            for tot in itertools.product(range(m + 1), repeat=3):
                d = m - sum(tot)
                if d < 0:
                    continue
                prof = tot + (d,)
                w = uncovered(a, b, prof)
                out["profiles"] += 1
                if w is not None:
                    out["counterexamples"].append(dict(a=a, b=b, HXYD=prof, rA=str(w[0]), rB=str(w[1])))
                    print("NO EFX:", a, b, prof, w, flush=True)
        print(f"n={n} done, {out['profiles']} profiles, {time.time()-t0:.0f}s", file=sys.stderr, flush=True)
out["seconds"] = round(time.time() - t0)
print(json.dumps(out, indent=1))

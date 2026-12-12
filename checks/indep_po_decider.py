"""Independent EFX+PO decider (no shared code). Allocation = multiset of A-bundles + multiset of B-bundles,
each bundle a vector (h,x,y,d). PO <=> one of three forms (Lemma 13). EFX: for owner i, every chore e in P_i:
c_i(P_i)-c_i(e) <= c_i(P_j) for all j (chores-EFX, removal of any chore => equivalently cheapest)."""
import sys, itertools
from fractions import Fraction as F

def parts(vec, k, maxb=None):
    """multisets of k bundles (vectors) summing to vec, bundles listed in non-increasing lexicographic order."""
    if k == 1:
        if maxb is None or tuple(vec) <= maxb: yield [tuple(vec)]
        return
    for b in itertools.product(*[range(v + 1) for v in vec]):
        if maxb is not None and b > maxb: continue
        rest = [v - w for v, w in zip(vec, b)]
        # remaining k-1 bundles each <= b lexicographically; quick bound: skip if impossible
        for tail in parts(rest, k - 1, b):
            yield [b] + tail

def cost(c, v): return sum(ci * vi for ci, vi in zip(c, v))
def tau(c, v):
    if not any(v): return 0
    return cost(c, v) - min(c[i] for i in range(4) if v[i])

def efx(A, B, r):
    cA, cB = (r, 1, r, 1), (r, r, 1, 1)
    allb = A + B
    for own, c in ((A, cA), (B, cB)):
        for P in own:
            t = tau(c, P)
            if t > min(cost(c, Q) for Q in allb): return False
            # note: comparing with own bundle too is harmless (t <= cost(P))
    return True

def decide(a, b, tot, r):
    H, x, y, d = tot
    for hA in range(H + 1):
        for xA in range(x + 1):
            for yA in range(y + 1):
                for dA in range(d + 1):
                    vA = (hA, xA, yA, dA); vB = (H - hA, x - xA, y - yA, d - dA)
                    sep = yA == 0 and vB[1] == 0
                    aX = hA == yA == dA == 0
                    bY = vB[0] == vB[1] == vB[3] == 0
                    if not (sep or aX or bY): continue
                    Bl = list(parts(list(vB), b))
                    for A in parts(list(vA), a):
                        for B in Bl:
                            if efx(A, B, r): return (A, B)
    return None

if __name__ == '__main__':
    a, b = 4, 2; tot = (4, 9, 3, 0)
    for r in map(F, sys.argv[1:]):
        print(r, decide(a, b, tot, r), flush=True)

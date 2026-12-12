"""Stress test of allocator_v2 with type-specific ratios, judged independently.

Part 1: boundary families x ratio pairs with r_A, r_B >= 2 (incl. 2, 2+2^-60, 10^6),
        and pairs with both ratios <= 2.
Part 2: random instances up to n=120.
Part 3: at a common ratio r <= 2 the round robin output is also Pareto optimal
        (checked with the three-form characterisation).
"""
import json, time, itertools
from fractions import Fraction as F
from collections import Counter
from random import Random
from allocator_v2 import allocate


def judge(z, a, b, counts, rA, rB):
    if len(z) != a + b: return "wrong number of bundles"
    if Counter(t for row in z for t in row) != Counter({k: c for k, c in enumerate(counts) if c}):
        return "inventory mismatch"
    for owners, p in ((range(a), (rA, 1, rA, 1)), (range(a, a + b), (rB, rB, 1, 1))):
        loads = [sum(p[i] for i in row) for row in z]
        low = min(loads)
        for i in owners:
            if z[i] and loads[i] - min(p[k] for k in z[i]) > low:
                return f"EFX violated by owner {i}"
    return None


def po_form(z, a):
    A = [Counter(r) for r in z[:a]]; B = [Counter(r) for r in z[a:]]
    sep = all(c[2] == 0 for c in A) and all(c[1] == 0 for c in B)
    ax = all(c[0] == c[2] == c[3] == 0 for c in A)
    by = all(c[0] == c[1] == c[3] == 0 for c in B)
    return sep or ax or by


EPS = F(1, 2 ** 60)
HIGH = [F(2), 2 + EPS, F(5, 2), F(3), F(7, 2), F(13, 3), F(10), F(10 ** 6)]
LOW = [F(1), F(1) + EPS, F(4, 3), F(3, 2), F(2) - EPS, F(2)]


def boundary_profiles():
    pops = [(2, 2), (3, 2), (5, 2), (12, 2), (3, 3), (6, 4), (9, 7), (20, 3), (11, 11), (1, 1), (6, 1)]
    for a, b in pops:
        n = a + b
        for h in sorted({1, b - 1, b, b + 1, a - 1, a, a + 1, n - 1} & set(range(n))):
            s = n - h
            for y in sorted({v for v in (1, b - 1, b, 2 * b - 1, 2 * b, 3 * b - 1, 3 * b, s, s + b - 1, s + b,
                                         b * (1 + -(-h // a)) - 1, b * (1 + -(-h // a)), 4 * n) if v >= 0}):
                for x in sorted({v for v in (1, a, a + 1, 2 * a - 1, 2 * a, 3 * a, s, s + a - 1, s + a, n + a - h,
                                             2 * n + 1 - h - y, s + n + a, 7 * n + 3) if v >= 0}):
                    for rounds, d in ((0, 0), (1, 2), (0, n + 1)):
                        yield a, b, h + rounds * n, x, y, d


def main():
    t0 = time.time(); st = Counter()
    pairs_high = [(p, q) for p in HIGH for q in HIGH if p != q or p in (F(2), F(3))]
    pairs_low = [(p, q) for p in LOW for q in LOW]
    for a, b, H, x, y, d in boundary_profiles():
        for rA, rB in pairs_high[::3] + pairs_low[::4]:
            z = allocate(a, b, H, x, y, d, rA, rB)
            err = judge(z, a, b, (H, x, y, d), rA, rB)
            if err: raise SystemExit(json.dumps(dict(failure=err, a=a, b=b, H=H, x=x, y=y, D=d, rA=str(rA), rB=str(rB))))
            st["boundary"] += 1
            st["distinct ratios"] += (rA != rB)
    rng = Random(20261210)
    for _ in range(20000):
        n = rng.randint(2, 120); a = rng.randint(1, n - 1); b = n - a
        cnt = [rng.randint(0, rng.choice((n, 3 * n, 10 * n))) for _ in range(4)]
        if rng.random() < 0.5:
            rA, rB = (F(rng.randint(200, 2000), 100), F(rng.randint(200, 2000), 100))
        else:
            rA, rB = (F(rng.randint(100, 200), 100), F(rng.randint(100, 200), 100))
        z = allocate(a, b, *cnt, rA, rB)
        err = judge(z, a, b, cnt, rA, rB)
        if err: raise SystemExit(json.dumps(dict(failure=err, a=a, b=b, counts=cnt, rA=str(rA), rB=str(rB))))
        st["random"] += 1
    # Part 3: EFX + PO for a common ratio r <= 2 (r > 1 so that PO is non-trivial)
    for n in range(2, 9):
        for a in range(1, n):
            for cnt in itertools.product(range(0, 2 * n + 2, 1 if n <= 4 else 3), repeat=4):
                for r in (F(1) + EPS, F(3, 2), F(2)):
                    z = allocate(a, n - a, *cnt, r, r)
                    if judge(z, a, n - a, cnt, r, r) or not po_form(z, a):
                        raise SystemExit(json.dumps(dict(failure="EFX+PO", a=a, b=n - a, counts=cnt, r=str(r), z=z)))
                    st["efx+po r<=2"] += 1
    print(json.dumps(dict(st, seconds=round(time.time() - t0),
                          result="all outputs EFX under type-specific ratios; round robin outputs EFX+PO at r<=2"), indent=1))


if __name__ == "__main__":
    main()

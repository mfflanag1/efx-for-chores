"""Falsification search for Conjecture 16 at fixed ratios, using efx_po_fixed_r.find.

Usage: search_efx_po_large.py N M_MAX WORKERS
For every split a >= b >= 1 of N agents and every profile (H, X, Y, D) with 2N < m <= M_MAX,
test EFX + PO at a grid of ratios: for b >= 2 the grid {2 + 1/1000, 5/2, 3, ..., a+1 - 1/1000, a+1}
(half-integers up to a+1); for b = 1 also {a+2, 10, 100, 10^6}.  Prints JSON with every failure.
Profiles with m <= 2N are omitted: there every agent gets at most two chores and the exact
interval search of search_efx_po.py already covers n <= 7 for m <= 2n+3 or more.
"""
import sys, json, time, itertools
from fractions import Fraction as F
from multiprocessing import Pool
from efx_po_fixed_r import find


def grid(a, b):
    g = {F(2001, 1000), F(a + 1), F(a + 1) - F(1, 1000)}
    k = 5
    while F(k, 2) <= a + 1:
        g.add(F(k, 2)); k += 1
    if b == 1:
        g |= {F(a + 2), F(10), F(100), F(10) ** 6}
    return sorted(g)


def job(args):
    a, b, tot = args
    bad = [str(r) for r in grid(a, b) if find(a, b, tot, r) is None]
    return a, b, tot, bad


def main(N, M, W):
    t0 = time.time()
    tasks = []
    for b in range(1, N // 2 + 1):
        a = N - b
        for m in range(2 * N + 1, M + 1):
            for t3 in itertools.product(range(m + 1), repeat=3):
                d = m - sum(t3)
                if d >= 0: tasks.append((a, b, t3 + (d,)))
    fails = []
    with Pool(W) as p:
        for i, (a, b, tot, bad) in enumerate(p.imap_unordered(job, tasks, chunksize=20)):
            if bad: fails.append(dict(a=a, b=b, HXYD=tot, failing_grid_ratios=bad))
            if i % 2000 == 0: print(i, len(tasks), round(time.time() - t0), file=sys.stderr, flush=True)
    print(json.dumps(dict(n=N, m_range=[2 * N + 1, M], profiles=len(tasks),
                          ratio_points=sum(len(grid(N - b, b)) for b in range(1, N // 2 + 1)),
                          failures_at_or_below_conjectured_threshold=[f for f in fails if f['b'] == 1 or any(F(r) <= f['a'] + 1 for r in f['failing_grid_ratios'])],
                          all_failures=fails, seconds=round(time.time() - t0)), indent=1))


if __name__ == '__main__':
    main(*map(int, sys.argv[1:4]))

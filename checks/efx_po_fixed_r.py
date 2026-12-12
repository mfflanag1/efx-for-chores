"""Exact EFX + Pareto-optimal decider at a fixed ratio r, for two types on a common pair {1, r}.

Independent of efx_decider.py.  Uses the three-form characterisation of Lemma 13 (validated by
search_efx_po.py validate): an allocation is PO iff it is separated, or every A-bundle is X-only,
or every B-bundle is Y-only.  Depth-first search over count-level allocations in which A-bundles
and B-bundles are each listed in non-increasing lexicographic order.  Pruning uses two monotone
facts: the minimum cost of a bundle (per observer type) can only fall as bundles are added, and
the largest trimmed cost of an owner can only rise; and one of the k remaining bundles costs at
most the average of the remaining cost.  All arithmetic is exact.
"""
from fractions import Fraction as F
import itertools, sys

FORMS = {
    'separated': (lambda v: v[2] == 0, lambda v: v[1] == 0),
    'A only X': (lambda v: v[0] == v[2] == v[3] == 0, lambda v: True),
    'B only Y': (lambda v: True, lambda v: v[0] == v[1] == v[3] == 0),
}


def find(a, b, tot, r, forms=FORMS, want_all=False):
    r = F(r)
    cA, cB = (r, 1, r, 1), (r, r, 1, 1)
    cost = lambda v, c: v[0] * c[0] + v[1] * c[1] + v[2] * c[2] + v[3] * c[3]

    def tau(v, c):
        if not any(v): return 0
        return cost(v, c) - min(c[k] for k in range(4) if v[k])

    n = a + b
    found = []
    for fname, (okA, okB) in forms.items():
        def rec(rem, k, prev, minA, minB, tA, tB, chosen):
            # k agents placed; agents 0..a-1 type A, a..n-1 type B
            if k == n:
                if not any(rem):
                    found.append((fname, list(chosen)))
                    return not want_all
                return False
            left = n - k
            # remaining cost averages bound the eventual minimum
            if tA > min(minA, cost(rem, cA) / left) or tB > min(minB, cost(rem, cB) / left):
                return False
            t = 'A' if k < a else 'B'
            ok = okA if t == 'A' else okB
            if k == a: prev = None
            if k == n - 1:
                cands = [tuple(rem)]
            else:
                cands = itertools.product(*[range(rem[i], -1, -1) for i in range(4)])
            for v in cands:
                if prev is not None and v > prev: continue
                if not ok(v): continue
                va, vb = cost(v, cA), cost(v, cB)
                nminA, nminB = min(minA, va), min(minB, vb)
                ntA, ntB = tA, tB
                if t == 'A': ntA = max(tA, tau(v, cA))
                else: ntB = max(tB, tau(v, cB))
                if ntA > nminA or ntB > nminB: continue
                nrem = tuple(rem[i] - v[i] for i in range(4))
                chosen.append((t, v))
                if rec(nrem, k + 1, v, nminA, nminB, ntA, ntB, chosen): return True
                chosen.pop()
            return False
        INF = F(10) ** 30
        rec(tuple(tot), 0, None, INF, INF, 0, 0, [])
        if found and not want_all: return found[0]
    return found if want_all else None


if __name__ == '__main__':
    a, b = int(sys.argv[1]), int(sys.argv[2])
    tot = tuple(map(int, sys.argv[3].split(',')))
    print(find(a, b, tot, F(sys.argv[4])))

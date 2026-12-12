"""Plain count-level EFX enumerator for two agent types and arbitrary numeric costs.

Deliberately simple and separate from efx_decider.py: it enumerates every multiset
allocation and checks the EFX definition directly, with exact rationals.

costA[k], costB[k] are the costs of column class k to type A / type B.
strong=True  : removing ANY chore (EFX_0 / strong EFX for chores);
strong=False : removing any chore of positive cost to the owner (EFX in the
               Aziz et al. convention).  The two coincide for positive costs.
"""
from fractions import Fraction as F
import itertools


def allocations(a, b, tot):
    V = sorted(itertools.product(*(range(t + 1) for t in tot)), reverse=True)

    def rec(rem, k, start, acc):
        n = a + b
        if k == n:
            if not any(rem):
                yield acc[:a], acc[a:]
            return
        if k == a:
            start = 0
        for i in range(start, len(V)):
            v = V[i]
            if all(v[c] <= rem[c] for c in range(len(tot))):
                yield from rec(tuple(rem[c] - v[c] for c in range(len(tot))), k + 1, i, acc + [v])

    yield from rec(tuple(tot), 0, 0, [])


def cost(c, v):
    return sum(c[k] * v[k] for k in range(len(v)))


def efx_ok(A, B, costA, costB, strong=True):
    bundles = list(A) + list(B)
    for owned, c in ((A, costA), (B, costB)):
        floor = min(cost(c, w) for w in bundles)
        for v in owned:
            own = cost(c, v)
            removable = [c[k] for k in range(len(v)) if v[k] and (strong or c[k] > 0)]
            if removable and own - min(removable) > floor:
                return False
    return True


def find_efx(a, b, tot, costA, costB, strong=True):
    for A, B in allocations(a, b, tot):
        if efx_ok(A, B, costA, costB, strong):
            return A, B
    return None


if __name__ == "__main__":
    # Negative control: He and Tao (2026), Table 1. Four agents, two types,
    # classes A (3 chores, cost 20 to all), B (5; 1 to agents 1-2, 7 to 3-4), C mirrored.
    print("He-Tao n=4 EFX:", find_efx(2, 2, (3, 5, 5), (20, 1, 7), (20, 7, 1)))
    # Changing 7 to 20 restores EFX (sanity check of the control).
    print("modified:", find_efx(2, 2, (3, 5, 5), (20, 1, 20), (20, 20, 1)) is not None)

"""Polynomial EFX allocator. Theorem 5 for arbitrary positive type-specific pairs.
Use the split construction in the mixed regime. No heuristic candidates.
"""
from fractions import Fraction as F
import allocator_v2 as v2
import split_allocator


def vecs(z, a):
    return ([tuple(row.count(t) for t in range(4)) for row in z[:a]],
            [tuple(row.count(t) for t in range(4)) for row in z[a:]])


def allocate(a, b, H, x, y, D, rA, rB):
    rA, rB = F(rA), F(rB)
    if a and b and (min(a,b)==1 or min(rA,rB)<=2 or max(rA,rB)<=3):
        return (*split_allocator.allocate(a,b,H,x,y,D,rA,rB), True)
    return (*vecs(v2.allocate(a,b,H,x,y,D,rA,rB),a), 'v2', True)


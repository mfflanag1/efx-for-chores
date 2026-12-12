"""Theorem 18 for all y and r >= 1. Counts in H, X, Y, D order."""
from split_allocator import allocate as split


def allocate(a, tot, r):
    A, B, method = split(a, 1, *tot, r, r)
    return (A, B), method


def po_form(A, B):
    return ((all(v[2] == 0 for v in A) and all(v[1] == 0 for v in B))
            or all(sum(v) == v[1] for v in A) or all(sum(v) == v[2] for v in B))


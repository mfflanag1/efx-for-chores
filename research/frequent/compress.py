"""Exact compression and lifting for one repeated chore mask and ratio >= 2.

Owners are 0..n-1. Bit i records a low label. Inputs use integers or Fraction.
No count vector is expanded into repeated chores.
"""
from fractions import Fraction
from math import comb, lcm


def require(cond, message):
    if not cond:
        raise ValueError(message)


def bounds(n, t):
    require(n >= 2 and t >= 0, 'invalid dimensions')
    L = lcm(*range(1, n + 1))
    H = 3*n*n*(2*t + 2 + n)
    J = 3*n*n*t
    H0 = 3*n*n*(t*t + 3*t + 2 + n)
    ratio = t + 3 + 2*H + 2*L
    count = max(H0, H + J*ratio) + L
    return L, H, J, H0, ratio, count


def obstruction(n):
    t = 32*n*n*((1 << n)-1)*(1 << n)*comb(3*n, n)
    _, _, _, _, r, z = bounds(n, t)
    return t, t+z, r, 2*t


def representative(y, t):
    # Refine at every rational of denominator <= t, including both kinds of roots.
    a = y.numerator // y.denominator
    lo, hi = Fraction(a), Fraction(a+1)
    for d in range(1, max(1, t)+1):
        j, rem = divmod(y.numerator*d, y.denominator)
        if not rem:
            return y
        lo = max(lo, Fraction(j, d))
        hi = min(hi, Fraction(j+1, d))
    return Fraction(lo.numerator+hi.numerator, lo.denominator+hi.denominator)


def compress(n, t, z, r):
    """Preserve feasibility for every assignment of t items and every X-support."""
    r = Fraction(r)
    require(isinstance(z, int) and z >= 0 and r >= 2, 'need z >= 0 and r >= 2')
    L, H, J, H0, _, _ = bounds(n, t)
    if r < t+2:
        z1 = z if z <= H0 else H0+1+(z-H0-1) % L
        return z1, representative(r, t)
    R = r.numerator // r.denominator
    floor_start = t + 3 + 2*H + L
    R1 = R if R < floor_start else floor_start+(R-floor_start) % L
    r1 = R1 + representative(r-R, t)
    # The possible threshold lines at integer R form disjoint bands
    # [b R - H, b R + H] when we change R. Preserve every sign and residue.
    if z > J*R+H:
        return J*R1+H+1+(z-J*R-H-1) % L, r1
    if R1 == R:
        return z, r1
    b, pos = divmod(z+H, R)
    if pos <= 2*H:
        return b*R1-H+pos, r1
    return b*R1+H+1+(pos-2*H-1) % L, r1


def constraints(n, X, E, owners, counts, r):
    """Return bounds x[i] - x[j] <= w. Index n is the anchored zero."""
    require(len(owners) == len(E) and len(counts) == n, 'dimensions')
    require(all(isinstance(x, int) and x >= 0 for x in counts), 'counts')
    require(all(0 <= i < n for i in owners), 'owners')
    require(all(0 <= x < 1 << n for x in [X, *E]), 'masks')
    r = Fraction(r)
    require(r >= 2, 'ratio')
    lo, hi = r.denominator, r.numerator
    edges = []
    for i in range(n):
        edges.append((n, i, -int(counts[i] > 0)))
        if counts[i] == 0:
            edges.append((i, n, 0))
        price = lo if X >> i & 1 else hi
        costs = [0]*n
        minimum = price if counts[i] else None
        for mask, j in zip(E, owners):
            c = lo if mask >> i & 1 else hi
            costs[j] += c
            if j == i and (minimum is None or c < minimum):
                minimum = c
        if minimum is not None:
            for j in range(n):
                if i != j:
                    edges.append((i, j, (costs[j]-costs[i]+minimum)//price))
    return edges


def components(n, x, edges):
    # Keep an undirected edge with its original direction, index and slack.
    adj = [[] for _ in x]
    for k, (i, j, w) in enumerate(edges):
        gap = w - x[i] + x[j]
        require(gap >= 0, 'not an EFX assignment')
        if gap < n:
            adj[i].append((j, k, -1, gap))
            adj[j].append((i, k, 1, gap))
    seen = set()
    parts = []
    forest = []
    for root in [n, *range(n)]:
        if root in seen:
            continue
        seen.add(root)
        queue = [root]
        for i in queue:
            for j, k, sign, gap in adj[i]:
                if j not in seen:
                    seen.add(j)
                    queue.append(j)
                    forest.append((i, j, k, sign, gap))
        parts.append(queue)
    return parts, forest


def lift(n, X, E, z, r, owners, compressed_counts):
    """Return the allocation of z copies for the SAME owners of E and same support."""
    z1, r1 = compress(n, len(E), z, r)
    x = [*compressed_counts, 0]
    require(sum(x) == z1, 'wrong compressed total')
    edges = constraints(n, X, E, owners, compressed_counts, r1)
    while True:
        parts, forest = components(n, x, edges)
        if len(parts) <= 2:
            break
        I, J = parts[1:3]
        v = [0]*(n+1)
        for i in I:
            v[i] = len(J)
        for i in J:
            v[i] = -len(I)
        jump = min((w-x[i]+x[j])//(v[i]-v[j])
                   for i, j, w in edges if v[i] > v[j])
        require(jump > 0, 'no progress')
        x = [a+jump*b for a, b in zip(x, v)]
    old = constraints(n, X, E, owners, compressed_counts, r)
    y = [0]*(n+1)
    for i, j, k, sign, gap in forest:
        y[j] = y[i]+sign*(old[k][2]-gap)
    if len(parts) == 2:
        offset, rem = divmod(z-sum(y), len(parts[1]))
        require(not rem, 'bad residue')
        for i in parts[1]:
            y[i] += offset
    require(sum(y) == z and all(y[i]-y[j] <= w for i, j, w in old), 'lifting failed')
    return y[:n]

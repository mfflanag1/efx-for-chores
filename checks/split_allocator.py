"""Two groups, split the common expensive chores. Exact loads scaled by denominators.
Applies when one group is a singleton, one ratio is <= 2, or both ratios are <= 3.
For a common ratio the result is EFX and fPO in each of these regimes.
"""
from fractions import Fraction
from heapq import heapify, heapreplace


def schedule(g, native, r, h, x, d=0, foreign=0):
    """Lemma 1. The first u agents get an extra expensive chore and win unit ties."""
    q, u = divmod(h + foreign, g)
    z = [[0] * 4 for _ in range(g)]
    queue = []
    for i, row in enumerate(z):
        t = q + (i < u)
        row[0] = min(h, t)
        h -= row[0]
        row[3 - native] = t - row[0]
        queue.append((t * r.numerator, i))
    heapify(queue)
    for j, num in ((native, x), (3, d)):
        for _ in range(num):
            cost, i = queue[0]
            z[i][j] += 1
            heapreplace(queue, (cost + r.denominator, i))
    return z


def load(v, native, r):
    return (v[0] + v[3 - native]) * r.numerator + (v[native] + v[3]) * r.denominator


def trimmed(v, native, r):
    return max(0, load(v, native, r) - (r.denominator if v[native] + v[3] else r.numerator))


def accepts(group, other, native, r):
    return max(trimmed(v, native, r) for v in group) <= min(load(v, native, r) for v in other)


def tail(g, j, native, rg, rj, h, x, y, d):
    """Pure group of size g initially rejects the other group. First add D, then move natives."""
    for t in range(1, d + x + 1):
        moved = max(0, t - d)
        pure = schedule(g, native, rg, 0, x - moved)
        other = schedule(j, 3 - native, rj, h, y, min(d, t), moved)
        if accepts(pure, other, native, rg):
            A, B = (pure, other) if native == 1 else (other, pure)
            return A, B, 'tail-D' if t <= d else 'tail-native', d - min(t, d)
    raise AssertionError('exhausted pure group')


def split(a, b, h, x, y, d, ra, rb):
    for p in range(h + 1):
        A = schedule(a, 1, ra, h - p, x)
        B = schedule(b, 2, rb, p, y)
        if p == 0 and not accepts(B, A, 2, rb):
            return tail(b, a, 2, rb, ra, h, y, x, d)
        if accepts(A, B, 1, ra):
            if accepts(B, A, 2, rb):
                return A, B, 'split', d
            q, u = divmod(p - 1, b)
            s = b - u
            assert 2 < rb <= 3 and u >= 1 and y == u + 3*s - 1
            B = [[q+2, 0, 0, 0]]
            B.extend([q+1, 0, 1, 0] for _ in range(u-1))
            B.extend([q, 0, 3, 0] for _ in range(s))
            return A, B, 'repair', d
    return tail(a, b, 1, ra, rb, h, x, y, d)


def allocate(a, b, h, x, y, d, ra, rb):
    ra, rb = Fraction(ra), Fraction(rb)
    if min(a,b,ra,rb) < 1 or min(h,x,y,d) < 0:
        raise ValueError('invalid split instance')
    if min(a,b)>1 and min(ra,rb)>2 and max(ra,rb)>3:
        raise ValueError('use the large-ratio construction')
    A, B, route, left = split(a,b,h,x,y,d,ra,rb)
    # Leftover D arise only in a separated allocation.
    for _ in range(left):
        z = A+B
        i = min(range(a+b), key=lambda i: (load(z[i],1,ra), i>=a))
        if i >= a:
            j = min(range(a+b), key=lambda i: (load(z[i],2,rb), i<a))
            if j < a:
                z[i], z[j] = z[j], z[i]
                A, B = z[:a], z[a:]
                i = j
            else:
                i = j
        z[i][3] += 1
    return list(map(tuple,A)), list(map(tuple,B)), route


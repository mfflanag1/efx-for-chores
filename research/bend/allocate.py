"""Theorems AO and AP for six and seven agents. See MAIN.md for the domain."""

from itertools import combinations, permutations
import ai, aj, al
from prior import ag
from prior.ag import (
    check,
    inputs,
    verify,
    visible,
    fill,
    base,
    restrict,
    OutsideDomain,
    cheap_piles,
    restore,
    balance,
)


def quantities(n, x):
    rows = [sum(1 << z for z, v in enumerate(x) if v >> i & 1) for i in range(n)]
    union = [0]
    for row in rows:
        union += [v | row for v in union]
    f = [v.bit_count() - a.bit_count() for a, v in enumerate(union)]
    internal = [
        union[-1].bit_count() - union[-1 - a].bit_count() for a in range(1 << n)
    ]
    return f, internal


def long_piles(n, x, s, j, r, log):
    """Enumerate the distinguished owners and any extra ordinary recipients."""
    e = max(0, s - j * int(r))
    for order in permutations(range(n), j):
        rest = [a for a in range(n) if a not in order]
        for extra in combinations(rest, e):
            try:
                events = []
                B = cheap_piles(
                    n, x, s, r, j, set(order), events, order=order, extra_order=extra
                )
            except OutsideDomain:
                continue
            log.append("long " + str(j))
            log.extend(events)
            return B
    return None


def edges(items, x, j):
    if not j:
        yield []
        return
    for p, a in enumerate(items):
        if len(items) - p < 2 * j:
            return
        for i in range(p + 1, len(items)):
            b = items[i]
            if not x[a] & x[b]:
                for rest in edges(items[p + 1 : i] + items[i + 1 :], x, j - 1):
                    yield [(a, b)] + rest


def single(n, x, s, items, log):
    """A uniquely observed pair with a spare, or a protected triple."""
    for a, b in combinations(items, 2):
        common = x[a] & x[b]
        if common.bit_count() != 1:
            continue
        i = common.bit_length() - 1
        rest = [z for z in items if z != a and z != b]
        others = [h for h in range(n) if h != i]
        B = base(n, x, others, rest, s - 1)
        if B is None:
            continue
        (spare,) = set(rest).difference(*B)
        B[i] = [a, b, spare]
        log.append("short 2")
        return fill(x, B, [i])
    for a, b, c in combinations(items, 3):
        common = x[a] & x[b] & x[c]
        if common.bit_count() > 1:
            continue
        rest = [z for z in items if z not in (a, b, c)]
        for i in range(n):
            if common & ~(1 << i) or not (x[a] & x[b]) >> i & 1:
                continue
            others = [h for h in range(n) if h != i]
            B = base(n, x, others, rest, s - 1)
            if B is None:
                continue
            B[i] = [a, b, c]
            log.append("short 3")
            return fill(x, B, [i])
    raise ValueError("missing short pile")


def star(x, items, log):
    for c in range(6):
        P = [[] for _ in range(6)]
        for z in items:
            v = x[z] & ~(1 << c)
            if v.bit_count() <= 1:
                P[v.bit_length() - 1 if v else c].append(z)
        if not all(len(row) == 2 for row in P):
            continue
        spare = sorted(set(items).difference(*P), key=lambda z: not visible(x, c, z))
        check(len(spare) == 3 and all((x[z] | (1 << c)) == 63 for z in spare), "star")
        chosen = [c] + [a for a in range(6) if a != c][:2]
        for a, z in zip(chosen, spare):
            P[a].append(z)
        log.append("star")
        return fill(x, P, chosen)
    raise ValueError("unclassified")


def last_round(x, s, j, r, log):
    """Here k+s+j chores are visible. Reserve a full final round of empty items."""
    k = (len(x) - s) // 2
    items = [z for z, v in enumerate(x) if v]
    zeros = [z for z, v in enumerate(x) if not v]
    check(j <= 0 and len(items) == k + s + j, "round")
    width = 1 if len(items) <= 2 * k else 2
    P = base(k, x, range(k), items, len(items) - k * width, width=width)
    check(P is not None, "no base")
    hold = {}
    for _ in range(-j):
        i = next(a for a, row in enumerate(P) if a not in hold and len(row) == 1)
        hold[i] = P[i].pop()
        P[i].append(zeros.pop())
    log.append("round " + str(j))
    restore(x, r, P, hold, log, set(range(k)) - set(hold))
    for row in P:
        row.append(zeros.pop())
    return P


def four_group(x, T, R, inside, outside, r, log):
    """Minimal four-owner overload. Nine internal, six outside, three empty."""
    cross = [(i, z) for i in T for z in outside if visible(x, i, z)]
    for (i, z), (h, w) in combinations(cross, 2):
        if i == h or z == w:
            continue
        third = next(a for a in T if a not in (i, h))
        H = balance(x, T, inside, {a: 2 + int(a == third) for a in T})
        H[i].append(z)
        H[h].append(w)
        rem = sorted(set(range(18)) - set(inside) - {z, w})
        y = restrict(x, R, rem)
        # Four visible chores and three empty. Before the final round,
        # use lengths three and one with the single reserved for exchange.
        B = balance(y, [0, 1], [a for a, b in enumerate(y) if b], {0: 3, 1: 1})
        Q = [B[0], B[1]]
        zeros = [a for a, b in enumerate(y) if not b]
        held = {1: Q[1].pop()}
        Q[1].append(zeros.pop())
        restore(y, r, Q, held, log, {0})
        for row in Q:
            row.append(zeros.pop())
        log.append("two cross")
        return ai.lift(6, x, T, H, R, rem, Q)
    # At most one cross edge in any matching.
    A = balance(x, T, inside, {i: 2 for i in T})
    (spare,) = set(inside).difference(*A.values())
    check(
        len({z for i, z in cross}) >= 2 and len({i for i, z in cross}) == 1,
        "cross star",
    )
    # Reserve a visible cross item before matching. The center must leave only two.
    given = cross[0][1]
    B = balance(x, R, [z for z in outside if z != given], {i: 2 for i in R})
    a = R[0]
    v = cross[0][0]
    first = [v, next(i for i in T if i != v)]
    log.append("one owner")
    left = sorted(
        set(outside).difference(*B.values()), key=lambda z: not visible(x, first[0], z)
    )
    B[a].append(spare)
    for i, z in zip(first, left):
        A[i].append(z)
    P = [(A | B)[i] for i in range(6)]
    return fill(x, P, first + [a])


def reduce_group(n, x, s, j, r, log, M, v):
    T = [i for i in range(n) if v >> i & 1]
    if len(T) == 1 and j >= 2 and M[v] == 3:
        # Adjoin another owner if three extra slots would otherwise fail.
        h = next((i for i in range(n) if i not in T and M[v | 1 << i] == j + 4), None)
        if h is not None:
            T.append(h)
            v |= 1 << h
            log.append("enlarge")
    R = [i for i in range(n) if i not in T]
    a = len(T)
    inside = [z for z, b in enumerate(x) if b and not b & ~v]
    outside = [z for z, b in enumerate(x) if b & ~v]
    low = j + a - len(inside)
    log.append("remove " + str(a) + " " + str(low))
    if a == 4:
        return four_group(x, T, R, inside, outside, r, log)
    d = 1 if low == 1 else min(-low, a, len(inside) - 2 * a)
    for extra in combinations(T, d):
        try:
            H = balance(x, T, inside, {i: 2 + int(i in extra) for i in T})
            break
        except OutsideDomain:
            continue
    else:
        raise ValueError("internal capacity")
    rem = sorted(set(range(len(x))).difference(*H.values()))
    y = restrict(x, R, rem)
    if low == 1:
        log.append("private three")
        B = ag.core(5, y, 5, r, log)
        check(all(len(P) > 1 or not y[P[0]] for P in B), "new singleton")
    elif low + d == -1 and s - 2 >= len(R):
        k = len(R)
        log.append("reserved " + str(k))
        lengths = [3, s - 3, 1] if k == 3 else [3, 2, 2, 1]
        B = balance(
            y, range(k), [z for z, b in enumerate(y) if b], dict(enumerate(lengths))
        )
        B = [B[i] for i in range(k)]
        zeros = [z for z, b in enumerate(y) if not b]
        hold = {k - 1: B[-1].pop()}
        B[-1].append(zeros.pop())
        restore(y, r, B, hold, log, set(range(k - 1)))
        for row in B:
            row.append(zeros.pop())
    else:
        B = last_round(y, s - d, low + d, r, log)
    return ai.lift(n, x, T, H, R, rem, B)


def few_high(x, items, s, log):
    """Theorem AP after the two-disjoint-pairs test."""
    high = [i for i in range(6) if sum((v >> i) & 1 for v in x) > s - 2]
    if s == 6 and len(high) <= 2:
        log.append("two triples")
        marks = (high + [i for i in range(6) if i not in high])[:2]
        B = balance(x, range(6), items, {i: 2 + int(i in marks) for i in range(6)})
        return fill(x, [B[i] for i in range(6)], marks)
    if s == 5 and len(high) == 1:
        log.append("protected pair")
        (c,) = high
        for w in range(6):
            if w == c:
                continue
            options = [z for z in items if (x[z] & ~(1 << c)) == 1 << w]
            for pair in combinations(options, 2):
                R = [i for i in range(6) if i != w]
                try:
                    B = balance(
                        x,
                        R,
                        [z for z in items if z not in pair],
                        {i: 2 + int(i == c) for i in R},
                    )
                except OutsideDomain:
                    continue
                B[w] = list(pair)
                return fill(x, [B[i] for i in range(6)], [w, c])
        raise ValueError("missing protected pair")
    return None


def allocate(n, masks, ratio, *, trace=None):
    x, r = inputs(n, masks, ratio)
    s = len(x) - 2 * n
    if n not in (6, 7) or s not in (5, 6):
        raise OutsideDomain("population or total")
    f, M = quantities(n, x)
    j = M[-1] - n - s
    lower = min(f[1:]) < s - 2
    if lower and not (
        n == 6 and j == 2 and all(M[z] <= 2 * z.bit_count() for z in range(1, 63))
    ):
        raise OutsideDomain("surplus or confinement")
    if n == 7 and j > 2 and j != s - 2:
        raise OutsideDomain("seven-owner inventory")
    log = [] if trace is None else trace
    if r < 2:
        log.append("small")
        B = [[] for _ in range(n)]
        left = list(range(len(x)))
        for i in list(range(s)) + list(range(n)) * 2:
            z = next((z for z in left if visible(x, i, z)), left[0])
            B[i].append(z)
            left.remove(z)
    elif j >= s - 2:
        fn = al if j == s - 2 else aj if j == s - 1 or s == 6 else ai
        log.append("upper")
        B = fn.allocate(n, x, r, trace=log)
    else:
        v = min(
            (z for z in range(1, (1 << n) - 1) if M[z] > 2 * z.bit_count()),
            default=0,
            key=int.bit_count,
        )
        if v:
            B = reduce_group(n, x, s, j, r, log, M, v)
        elif j <= 0:
            B = last_round(x, s, j, r, log)
        else:
            items = [z for z, b in enumerate(x) if b]
            pairs = next(edges(items, x, j), None)
            if pairs:
                log.append("disjoint " + str(j))
                B = ag.compress(n, x, s, pairs, items)
                check(B is not None, "compression")
            else:
                B = few_high(x, items, s, log) if lower else None
                if B is None:
                    B = long_piles(n, x, s, j, r, log)
                if B is None:
                    B = single(n, x, s, items, log) if j == 1 else star(x, items, log)
    verify(n, x, B, r)
    for i, row in enumerate(B):
        prices = [1 if visible(x, i, z) else r for z in row]
        check(sum(prices) - min(prices) <= 2 * r, "deletion bound")
    return B

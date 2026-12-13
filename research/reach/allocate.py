"""Surplus s-3 at low visible counts. Matching routines adapted from AG and AP."""

from fractions import Fraction
from itertools import combinations, permutations


class OutsideDomain(ValueError):
    """A sufficient condition was not met."""


def check(ok, info):
    if not ok:
        raise ValueError(info)


def inputs(n, masks, ratio):
    x = list(masks)
    check(
        type(n) is int and n > 0 and all(type(z) is int and 0 <= z < 1 << n for z in x),
        "masks",
    )
    check(type(ratio) in (int, str, Fraction), "exact ratio")
    r = Fraction(ratio)
    check(r >= 1, "range")
    return x, r


def visible(x, i, j):
    return (x[j] >> i) & 1


def verify(n, x, board, r):
    check(len(board) == n and all(board), "piles")
    check(sorted(z for row in board for z in row) == list(range(len(x))), "partition")
    for i, row in enumerate(board):
        prices = [1 if v >> i & 1 else r for v in x]
        bills = [sum(prices[z] for z in p) for p in board]
        check(
            all(bills[i] - prices[z] <= min(bills) for z in row), ("EFX", i, row, bills)
        )


def matching(x, slots, items, limited=None):
    """Alternating paths from distinct (agent,slot) vertices."""
    result = {}
    owner = {}
    for v in slots:
        queue = [v]
        visited = {v}
        pred = {}
        done = False
        for a in queue:
            for j in items:
                if limited and a in limited and j not in limited[a]:
                    continue
                if j in pred or not visible(x, a[0], j):
                    continue
                pred[j] = a
                if j not in owner:
                    while True:
                        slot = pred[j]
                        prev = result.get(slot)
                        result[slot] = j
                        owner[j] = slot
                        if slot == v:
                            break
                        j = prev
                    done = True
                    break
                if owner[j] not in visited:
                    queue.append(owner[j])
                    visited.add(owner[j])
            if done:
                break
    return result


def balance(x, owners, items, demand, limited=None):
    slots = [(i, a) for i in owners for a in range(demand[i])]
    M = matching(x, slots, items, limited)
    if len(M) < len(slots):
        raise OutsideDomain("cheap slots")
    return {i: [M[i, a] for a in range(demand[i])] for i in owners}


def restore(x, r, board, held, trace, core):
    for i, z in held.items():
        check(len(board[i]) == 1 and visible(x, i, z), "waiting invariant")
        j = min(
            range(len(board)),
            key=lambda h: (sum(1 if visible(x, i, t) else r for t in board[h]), h != i),
        )
        if j != i:
            trace.append("displaced core" if j in core else "displaced other")
        board[i], board[j] = board[j], board[i]
        board[i].append(z)


def fill(x, B, marked):
    empty = [z for z, v in enumerate(x) if not v]
    for i in range(len(B)):
        if i not in marked:
            B[i].append(empty.pop())
    check(not empty, "empty stock")
    return B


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


def bits(A):
    return sum(1 << i for i in A)


def block(x, owners, items, bound):
    """Smallest proper group confining too many visible items after projection."""
    for a in range(1, min(bound, len(owners) - 1) + 1):
        for group in combinations(owners, a):
            other = bits(owners) ^ bits(group)
            stock = [z for z in items if not x[z] & other]
            if len(stock) > 2 * a:
                return list(group), stock
    return [], []


def flexible(x, owners, items, lower, upper, total, limited=None):
    slots = [(i, h) for i in owners for h in range(lower[i])]
    must = len(slots)
    slots.extend((i, h) for i in owners for h in range(lower[i], upper[i]))
    M = matching(x, slots, items, limited)
    if len(M) < total or any(slot not in M for slot in slots[:must]):
        raise OutsideDomain("flexible slots")
    out = {i: [] for i in owners}
    for slot in [p for p in slots if p in M][:total]:
        out[slot[0]].append(M[slot])
    return out


def between(x, owners, items, lo, hi, spare=0):
    return flexible(
        x,
        owners,
        items,
        {i: lo for i in owners},
        {i: hi for i in owners},
        len(items) - spare,
    )


def close_round(x, R, items, zeros, r, log):
    k = len(R)
    C = len(items)
    c = len(zeros) - k
    check(0 <= c <= k and k <= C <= 3 * k - 2 * c, ("round", k, c, C))
    if C <= 2 * k - c:
        B = between(x, R, items, 1, 2)
        log.append("pairs")
    else:
        # A singleton can be chosen at any position except when there is
        # just one and a private count of two. Try every possible choice.
        for singles in combinations(R, c):
            need = C - 2 * k + c
            triple = [i for i in R if i not in singles][:need]
            try:
                B = balance(
                    x,
                    R,
                    items,
                    {i: 2 + int(i in triple) - int(i in singles) for i in R},
                )
                break
            except OutsideDomain:
                continue
        else:
            raise ValueError(("no long bases", R, items, zeros))
        log.append("triples")
    B = [B[i] for i in R]
    y = [sum(1 << a for a, i in enumerate(R) if v >> i & 1) for v in x]
    held = {}
    for _ in range(c):
        a = next(h for h, P in enumerate(B) if h not in held and len(P) == 1)
        held[a] = B[a].pop()
        B[a].append(zeros.pop())
    restore(y, r, B, held, log, set(range(k)) - set(held))
    for P in B:
        P.append(zeros.pop())
    check(not zeros, "unused empties")
    return dict(zip(R, B))


def cross(x, T, R, inside, outside, zeros, r, log):
    """The six cases with more than 3k-4 items outside."""
    a, k = len(T), len(R)
    e = len(outside) - 3 * k + 4
    check(
        e in (1, 2, 3) and len(inside) == 2 * a + 1 and len(zeros) == k + 2,
        "cross domain",
    )
    # First try e different recipients. Keep an internal third on a further one.
    M = matching(x, [(i, 0) for i in T], outside)
    if len(M) >= e:
        chosen = {i: z for (i, _), z in list(M.items())[:e]}
        third = next(i for i in T if i not in chosen)
        A = balance(x, T, inside, {i: 2 + int(i == third) for i in T})
        for i, z in chosen.items():
            A[i].append(z)
        log.append("transfer " + str(e))
        left = [z for z in outside if z not in chosen.values()]
        return A | close_round(x, R, left, zeros, r, log)

    A = balance(x, T, inside, {i: 2 for i in T})
    (spare,) = set(inside).difference(*A.values())
    mask = bits(T)
    if e == 1:
        log.append("separated")
        # All outside items are missed in T.
        outside = outside.copy()
        for i in T:
            A[i].append(zeros.pop() if len(zeros) > k - 1 else outside.pop())
        B = between(x, R, outside, 1, 2)
        zeros.append(spare)
        for i in R:
            B[i].append(zeros.pop())
        return A | B
    for z, w in combinations(outside, 2):
        joint = (x[z] | x[w]) & mask
        if joint.bit_count() > 1:
            continue
        if joint and not x[z] & joint:
            z, w = w, z
        v = joint.bit_length() - 1 if joint else T[0]
        A[v].append(z)
        for i in T:
            if i != v:
                A[i].append(zeros.pop())
        left = [h for h in outside if h != z]
        B = between(x, R, left, 1, 2)
        for i in R:
            B[i].append(spare if w in B[i] else zeros.pop())
        log.append("one outside")
        return A | B
    # Two crossing recipients, with at most one outside item missed by both.
    check((a, k, e) == (4, 2, 3), "cover shape")
    for i, h in permutations(T, 2):
        if any(x[z] & mask & ~bits([i, h]) for z in outside):
            continue
        for z, w in permutations(outside, 2):
            if not (visible(x, i, z) and visible(x, h, w)):
                continue
            left = [b for b in outside if b not in (z, w)]
            for g, t in permutations(R):
                if not all(visible(x, g, b) for b in left):
                    continue
                A[i].append(z)
                A[h].append(w)
                for owner in T:
                    if owner not in (i, h):
                        A[owner].append(zeros.pop())
                log.append("two recipients")
                return A | {g: left + [zeros.pop()], t: [spare, zeros.pop()]}
    raise ValueError("missing recipients")


def project(x, n, s, j, initial, r, log):
    T, inside = initial
    R = [i for i in range(n) if i not in T]
    outside = [z for z, v in enumerate(x) if v and z not in inside]
    zeros = [z for z, v in enumerate(x) if not v]
    delta = len(inside) - len(T) - j
    if T:
        extra, stock = block(x, R, outside, 2 - delta)
        if extra:
            log.append("enlarge " + str(len(extra)))
            R = [i for i in R if i not in extra]
            T = T + extra
            inside = inside + stock
            outside = [z for z in outside if z not in stock]
    a, k = len(T), len(R)
    u = len(inside) - 2 * a
    delta = a + u - j
    d = min(a, u, delta)
    c = delta - d
    log.append(f"projection {a} {u} {delta} {c}")
    if len(outside) > 3 * k - 2 * c:
        log.append(f"boundary {n} {s} {j}")
        B = cross(x, T, R, inside, outside, zeros, r, log)
    else:
        A = flexible(x, T, inside, {i: 2 for i in T}, {i: 3 for i in T}, 2 * a + d)
        zeros.extend(sorted(set(inside).difference(*A.values())))
        B = A | close_round(x, R, outside, zeros, r, log)
    return [B[i] for i in range(n)]


def pack(n, x, items, pairs):
    merged = [x[a] | x[b] for a, b in pairs]
    marks = list(range(len(x), len(x) + len(pairs)))
    left = [z for z in items if all(z not in p for p in pairs)]
    B = flexible(
        x + merged,
        range(n),
        left + marks,
        dict.fromkeys(range(n), 1),
        dict.fromkeys(range(n), 2),
        len(left) + len(marks),
        {(i, 1): left for i in range(n)},
    )
    active = []
    for idx, p in zip(marks, pairs):
        i = next(i for i in B if idx in B[i])
        B[i].remove(idx)
        B[i].extend(p)
        active.append(i)
    return fill(x, [B[i] for i in range(n)], active)


def long(n, x, s, j, items, r, log):
    h = max(2, -(-r // 1) - 1)
    count = max(0, s - h * j)
    for active in permutations(range(n), j):
        q, rem = divmod(s - count, j)
        lower = dict.fromkeys(range(n), 1)
        lower.update({i: 2 + q + int(t < rem) for t, i in enumerate(active)})
        upper = {i: lower[i] if i in active else 2 for i in range(n)}
        try:
            B = flexible(x, range(n), items, lower, upper, len(items))
        except OutsideDomain:
            continue
        log.append("long " + str(j))
        P = [B[i] for i in range(n)]
        if (h - 1) * j < s:
            return fill(x, P, active)
        zeros = [z for z, v in enumerate(x) if not v]
        held = {}
        for i in range(n):
            if i not in active:
                held[i] = P[i].pop()
                P[i].append(zeros.pop())
        restore(x, r, P, held, log, set(active))
        return P
    return None


def protected(n, x, items, log):
    for size in (2, 3):
        for group in combinations(items, size):
            common = (1 << n) - 1
            for z in group:
                common &= x[z]
            if common.bit_count() > 1:
                continue
            for i in range(n):
                if common & ~(1 << i) or sum(visible(x, i, z) for z in group) < 2:
                    continue
                others = [h for h in range(n) if h != i]
                left = [z for z in items if z not in group]
                try:
                    B = between(x, others, left, 1, 2, 3 - size)
                except OutsideDomain:
                    continue
                B[i] = list(group) + sorted(set(left).difference(*B.values()))
                log.append("intersection " + str(size))
                return fill(x, [B[h] for h in range(n)], [i])
    return None


def capped(n, x, s, j, items, r, log):
    pairs = [(z, w) for z, w in combinations(items, 2) if not x[z] & x[w]]
    if j == 1 and pairs:
        log.append("disjoint 1")
        return pack(n, x, items, pairs[:1])
    if j == 2:
        for p, q in combinations(pairs, 2):
            if set(p).isdisjoint(q):
                log.append("disjoint 2")
                return pack(n, x, items, [p, q])
        if n == 6:
            B = few_high(x, items, s, log)
            if B is not None:
                return B
    B = long(n, x, s, j, items, r, log)
    if B is None and j == 1:
        B = protected(n, x, items, log)
    if B is not None:
        return B
    if n + j <= 8 or j * (-(-r // 1)) <= s + j - 4:
        raise ValueError("uncovered theorem case")
    raise OutsideDomain("unresolved capped case")


def allocate(n, masks, ratio, *, trace=None):
    x, r = inputs(n, masks, ratio)
    log = [] if trace is None else trace
    s = len(x) - 2 * n
    items = [z for z, v in enumerate(x) if v]
    j = len(items) - n - s
    if not (n >= 6 and 5 <= s <= n and -3 <= j <= 2):
        raise OutsideDomain("inventory")
    # Hall's test, forcing each owner as the source of s-3 extra demands.
    for i in range(n):
        balance(x, range(n), items, {h: 1 + (s - 3) * (h == i) for h in range(n)})
    if r <= 2:
        log.append("picking")
        B = [[] for i in range(n)]
        left = list(range(len(x)))
        for i in list(range(s)) + list(range(n)) * 2:
            z = next((z for z in left if visible(x, i, z)), left[0])
            B[i].append(z)
            left.remove(z)
    else:
        initial = block(x, list(range(n)), items, j + 2)
        if initial[0] or j <= 0:
            B = project(x, n, s, j, initial, r, log)
        else:
            B = capped(n, x, s, j, items, r, log)
    verify(n, x, B, r)
    for i, row in enumerate(B):
        bills = [1 if visible(x, i, z) else r for z in row]
        check(sum(bills) - min(bills) <= 2 * r, "ceiling")
    return B

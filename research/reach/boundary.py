"""Independent finite check of the outside transfer alternatives. No allocator imports."""

from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import comb, factorial


def need(ok, data):
    if not ok:
        raise ValueError(data)


def enough(masks, e):
    # DP on every possible set of distinct recipients.
    sets = {0}
    for mask in masks:
        more = set()
        for s in sets:
            v = mask & ~s
            while v:
                t = s | (v & -v)
                if t.bit_count() >= e:
                    return True
                more.add(t)
                v &= v - 1
        sets.update(more)
    return False


def remaining(k, C, s, removed, lengths):
    # Every nonempty proper outside group loses at most 'removed' neighbors.
    need(sum(lengths) == C - removed and len(lengths) == k, lengths)
    for z in range(1, k):
        need(
            sum(sorted(lengths, reverse=True)[:z]) <= z + s - 3 - removed,
            (k, C, s, removed, z, lengths),
        )


def classify(masks, e):
    if enough(masks, e):
        return "transfer"
    if any((u | v).bit_count() <= 1 for u, v in combinations(masks, 2)):
        return "single"
    need(e == 3 and len(masks) == 5, masks)
    # A and B each miss at most one outside item, never the same item.
    tried = 0
    for a, b in product(range(-1, 5), repeat=2):
        if a == b and a != -1:
            continue
        tried += 1
        good = False
        for i, j in combinations(range(5), 2):
            if a not in (-1, i, j) and b not in (-1, i, j):
                continue
            if not (masks[i] and masks[j]):
                continue
            if (masks[i] | masks[j]).bit_count() != 2:
                continue
            if any(v & ~(masks[i] | masks[j]) for v in masks):
                continue
            good = True
            break
        need(good, (masks, a, b))
    need(tried == 31, "outside rows")
    return "double"


def census(n, s, j, a):
    k = n - a
    C = n + s + j - 2 * a - 1
    e = C - 3 * k + 4
    remaining(k, C, s, e, [3] * (k - 2) + [1, 1])
    counts = Counter()
    weights = Counter()
    if e == 1:
        remaining(k, C, s, a - 3, [2] * (C - a + 3 - k) + [1] * (2 * k - C + a - 3))
        # Empty incidence graph or at least one edge.
        counts.update(["separated", "transfer"])
        weights.update({"separated": 1, "transfer": (1 << (a * C)) - 1})
    else:
        remaining(k, C, s, 1, [2] * (C - 1 - k) + [1] * (2 * k - C + 1))
        for masks in combinations_with_replacement(range(1 << a), C):
            key = classify(masks, e)
            mult = factorial(C)
            for h in Counter(masks).values():
                mult //= factorial(h)
            weights[key] += mult
            counts[key] += 1
        need(sum(counts.values()) == comb((1 << a) + C - 1, C), "unlabelled")
    need(sum(weights.values()) == 1 << (a * C), "labelled")
    print(
        (n, s, j),
        "classes",
        dict(sorted(counts.items())),
        "labelled T incidences",
        dict(sorted(weights.items())),
    )


if __name__ == "__main__":
    for args in [
        (6, 5, 2, 4),
        (6, 6, 1, 3),
        (6, 6, 2, 4),
        (7, 6, 2, 4),
        (7, 7, 2, 4),
        (8, 8, 2, 4),
    ]:
        census(*args)
    print("PASS")

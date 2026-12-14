"""Endpoint calls on concentrated and intersecting profiles. Includes forced branches."""

from collections import Counter
from itertools import product, combinations
from random import Random
from audit import require, verify, surplus
from allocate import allocate, single

rng = Random(71227)
stats = Counter()


def test(n, s, y):
    x = y + [0] * (2 * n + s - len(y))
    rng.shuffle(x)
    if min(surplus(n, x)[1:]) < s - 2:
        return
    stats["inputs"] += 1
    for a in (2, 3, 4, 5, 6, 7, 8, 11, 24):
        trace = []
        B = allocate(n, x, a, trace=trace)
        stats["comparisons"] += verify(n, x, B, a, 1)
        stats[trace[0]] += 1


def run():
    # One owner sees two or more of the cross items, or two distinct
    # owners see different items. Each outside owner may miss one item.
    for left, right in product(range(-1, 6), repeat=2):
        if left == right >= 0:
            continue
        for cross in [[1, 1, 0, 0, 0, 0], [1] * 6, [1, 2, 0, 0, 0, 0], [3] * 6]:
            y = [15] * 9 + [
                cross[z] + 16 * (left != z) + 32 * (right != z) for z in range(6)
            ]
            test(6, 6, y)
    for n, s in product((6, 7), (5, 6)):
        V = (1 << n) - 1
        for j in range(1, 3 + int(n == s == 6)):
            L = n + s + j
            for _ in range(100):
                width = rng.choice([2, 3, 4])
                pool = [a for a in range(1, V + 1) if a.bit_count() == width]
                y = rng.choices(pool, k=L)
                if rng.randrange(2):
                    c = rng.randrange(n)
                    y = [a | 1 << c for a in y]
                test(n, s, y)
        for q in range(2, 7):
            # Exactly one protected pair with one common observer.
            y = [3] * q + [V - 2] + [V - 1] + [V] * (n + s - 1 - q)
            test(n, s, y)
        # Exercise protection by a triple even when the long test can preempt it.
        x = [15 ^ (1 << (z % 4)) for z in range(4)] + [V] * (n + s - 3) + [0] * (n - 1)
        require(min(surplus(n, x)[1:]) >= s - 2, "triple fixture")
        log = []
        B = single(n, x, s, list(range(n + s + 1)), log)
        require(log == ["short 3"], "triple")
        stats["forced triples"] += 1
        for a, b in [(2, 1), (1, 0)]:
            stats["comparisons"] += verify(n, x, B, a, b)
    # Failure of the pure three-four and three-pair tests on an explicit star.
    x = [1, 1, 2, 3, 4, 5, 9, 9, 17, 17, 33, 33, 63, 63, 63, 0, 0, 0]
    f = surplus(6, x)
    require(min(f[1:]) == 4, "minimum")
    for P in combinations(range(6), 3):
        A = sum(1 << i for i in P)
        require(any(v < 3 * (a & A).bit_count() for a, v in enumerate(f)), "long")
    pairs = [(i, j) for i, j in combinations(range(15), 2) if not x[i] & x[j]]
    require(
        not any(len(set(a + b + c)) == 6 for a, b, c in combinations(pairs, 3)), "pairs"
    )
    log = []
    B = allocate(6, x, 5, trace=log)
    require("star" in log, "exception")
    print("Star at ratio five", B)
    for a, b in [(2, 1), (1, 0)]:
        stats["comparisons"] += verify(6, x, B, a, b)
    print(dict(sorted(stats.items())))
    print("PASS")


if __name__ == "__main__":
    run()

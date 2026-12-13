"""Exact tests at integer boundaries and on asymmetric instances."""

from allocate import allocate, OutsideDomain
from audit import minimum, verify, require
from fractions import Fraction
from random import Random
from collections import Counter


def run():
    rng = Random(720016)
    stats = Counter()
    paths = Counter()

    def test(tag, n, x, prices):
        for r in prices:
            log = []
            B = allocate(n, x, r, trace=log)
            stats["comparisons"] += verify(n, x, B, r.numerator, r.denominator)
            paths.update(log)
            stats[tag] += 1

    for n in range(8, 16):
        V = (1 << n) - 1
        for j in (1, 2):
            for s in {n, 8}:
                top = (s + j - 4) // j
                for _ in range(12):
                    # All masks meet. No compressed pairs. Test just below
                    # the last integer and at equality.
                    x = [rng.randint(1, V) | 1 for _ in range(n + s + j)] + [0] * (
                        n - j
                    )
                    if minimum(n, x) < s - 3:
                        continue
                    test(
                        "endpoint",
                        n,
                        x,
                        [2, Fraction(201, 100), Fraction(3 * top - 1, 3), top],
                    )
                # One private triple. Let the first owner see all outside items.
                x = [1] * 3 + [V] * (n + s + j - 3) + [0] * (n - j)
                if minimum(n, x) >= s - 3:
                    test("project", n, x, [3, top, 10**20])
    for n, s, j, a in [
        (6, 5, 2, 4),
        (6, 6, 2, 4),
        (6, 6, 1, 3),
        (7, 6, 2, 4),
        (7, 7, 2, 4),
        (8, 8, 2, 4),
    ]:
        T = (1 << a) - 1
        R = (1 << n) - 1 - T
        C = n + s + j - 2 * a - 1
        for rep in range(75):
            # Concentrate pairs subject to the surplus. Have each outside owner
            # miss a distinct item.
            q = min(a - 1, a + 4 - s)
            inside = [1 << i for i in range(q) for _ in range(2)] + [T] * (
                2 * (a - q) + 1
            )
            stock = [R] * C
            for i in range(a, n):
                stock[i - a] ^= 1 << i
            if rep % 5 == 0:
                mix = [0] * C
            elif rep % 5 == 1:
                mix = [T] + [0] * (C - 1)
            elif rep % 5 == 2:
                mix = [3] * (C - 1) + [0]
            elif rep % 5 == 3:
                mix = [1] * C
            else:
                mix = [rng.randint(0, T) for _ in range(C)]
            rng.shuffle(mix)
            x = inside + [v | b for v, b in zip(stock, mix)] + [0] * (n - j)
            rng.shuffle(x)
            require(minimum(n, x) == s - 3, "challenge domain")
            test(
                "boundary",
                n,
                x,
                [1, 2, Fraction(2001, 1000), 3, Fraction(11, 3), 4, 5, 10**30],
            )
    for j in (1, 2):
        # Demand the low surplus on every group even when inputs are invalid.
        try:
            allocate(6, [31] * (11 + j) + [0] * (6 - j), 3)
        except OutsideDomain:
            stats["reject"] += 1
        else:
            raise ValueError("accepted a missing observer")
    for key in [
        "two recipients",
        "one outside",
        "transfer 3",
        "long 1",
        "long 2",
        "separated",
    ]:
        require(paths[key], key)
    print(dict(sorted(stats.items())))
    print(dict(sorted(paths.items())))
    print("PASS")


if __name__ == "__main__":
    run()

"""Exact verifier. No constructor or graph library imports."""

from collections import Counter
from pathlib import Path
import json


def require(ok, info):
    if not ok:
        raise ValueError(info)


def minimum(n, x):
    # Any minimizing group contains all copies of each represented row.
    count = Counter(
        sum(1 << z for z, m in enumerate(x) if m >> i & 1) for i in range(n)
    )
    groups = [(0, 0)]
    for row, h in count.items():
        groups += [(old | row, b + h) for old, b in groups]
    return min(row.bit_count() - size for row, size in groups[1:])


def verify(n, x, B, r, unit):
    require(
        len(B) == n
        and all(B)
        and sorted(z for row in B for z in row) == list(range(len(x))),
        ("partition", x, B),
    )
    for i, P in enumerate(B):
        prices = [unit if v >> i & 1 else r for v in x]
        limit = min(
            [sum(prices[z] for z in Q) for a, Q in enumerate(B) if a != i] + [2 * r]
        )
        for z in P:
            lhs = sum(prices[w] for w in P if z != w)
            require(lhs <= limit, ("EFX or 2r", n, x, B, r, unit, i, z, lhs, limit))
    return len(x) * (n - 1)


def run():
    stats = Counter()
    traces = Counter()
    tags = Counter()
    inputs = set()
    sizes = Counter()

    for row in Path("examples.jsonl").read_text().splitlines():
        tag, n, x, records = json.loads(row)
        s = len(x) - 2 * n
        j = sum(bool(v) for v in x) - n - s
        require(
            n >= 6
            and 5 <= s <= n
            and -3 <= j <= 2
            and all(type(v) is int and 0 <= v < 2**n for v in x),
            tag,
        )
        h = minimum(n, x)
        require(h >= s - 3, tag)
        if j > 0 and n + j > 8:
            from itertools import combinations

            require(
                any(
                    sum(v > 0 and not v & ~sum(1 << i for i in group) for v in x)
                    > 2 * z
                    for z in range(1, j + 3)
                    for group in combinations(range(n), z)
                ),
                ("unguaranteed", tag),
            )
        stats["at threshold"] += int(h == s - 3)
        stats["largest n"] = max(stats["largest n"], n)
        inputs.add((n, tuple(x)))
        tags[tag] += 1
        sizes[j] += 1
        lo = 1
        for a, b, B, log in records:
            require(a == lo and a > 0 and (b > a or b == 0), "interval")
            lo = b
            traces.update(log)
            stats["intervals"] += 1
            stats["comparisons"] += verify(n, x, B, a, 1)
            stats["comparisons"] += (
                verify(n, x, B, b, 1) if b else verify(n, x, B, 1, 0)
            )
        require(lo == 0, "no ray")
    require(len(inputs) == sum(tags.values()), "duplicate")
    print("profiles", len(inputs), dict(sorted(tags.items())))
    print("index", dict(sorted(sizes.items())))
    print("checks", dict(stats))
    print("paths", dict(sorted(traces.items())))
    for key in [
        "intersection 2",
        "transfer 1",
        "transfer 2",
        "transfer 3",
        "two recipients",
        "separated",
        "one outside",
        "enlarge 1",
        "enlarge 2",
        "disjoint 1",
        "disjoint 2",
        "long 1",
        "long 2",
        "protected pair",
        "two triples",
    ]:
        require(traces[key], key)
    require(len([k for k in traces if k.startswith("boundary")]) == 6, "boundary")
    print("PASS")


if __name__ == "__main__":
    run()

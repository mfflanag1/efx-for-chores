"""Deterministic test collection. All intervals have integer endpoints."""

from fractions import Fraction
from random import Random
import json
from allocate import allocate
from audit import surplus


rng = Random(410091)
seen = set()


def emit(tag, n, s, items):
    x = items + [0] * (2 * n + s - len(items))
    rng.shuffle(x)
    if len(x) != 2 * n + s:
        raise ValueError((tag, n, s, items))
    key = n, tuple(x)
    if key in seen:
        return False
    f = surplus(n, x)
    if min(f[1:]) < s - 2:
        if not (
            tag.startswith("cap ")
            and n == 6
            and sum(bool(v) for v in x) == 8 + s
            and all(f[z] >= z.bit_count() + s - 4 for z in range(1, 63))
        ):
            return False
    elif tag.startswith("cap "):
        return False
    seen.add(key)
    records = []
    a = 1
    while True:
        log = []
        try:
            B = allocate(n, x, Fraction(2 * a + 1, 2), trace=log)
        except Exception:
            raise ValueError((tag, n, s, x, a, log))
        # All inequalities are affine. Bound the interval by their earliest
        # positive-slope crossing, rounded down to the last valid integer.
        b = a + 1 if a < 8 else len(x) + 1
        for i, P in enumerate(B):
            heavy = [sum(1 - (x[z] >> i & 1) for z in Q) for Q in B]
            for z in P:
                H = heavy[i] - 1 + (x[z] >> i & 1)
                for Q, G in zip(B, heavy):
                    if H > G:
                        b = min(b, 1 + (len(Q) - len(P) + 1) // (H - G))
                if H > 2:
                    b = min(b, 1 + (3 - len(P)) // (H - 2))
        if b <= a:
            raise ValueError(("no interval", x, a, b, B, log))
        records.append([a, b if b <= len(x) else 0, B, log])
        if b > len(x):
            break
        a = b
    print(json.dumps([tag, n, x, records], separators=(",", ":")))
    return True


def run():
    for s in [5, 6]:
        for j in range(-2, 7):
            L = 6 + s + j
            emit("uniform", 6, s, [63] * L)
            if j >= s - 2:
                for _ in range(10):
                    emit("upper", 6, s, [rng.randint(1, 63) for _ in range(L)])
                continue
            for a in range(1, 5):
                T = (1 << a) - 1
                for m in range(2 * a + 1, min(a + j + 2, L) + 1):
                    for q in (0, 1, 2, 3):
                        rest = [63 - T] * (L - m)
                        for h in range(len(rest)):
                            if q == 1:
                                rest[h] |= 1
                            if q == 2 and h == 0:
                                rest[h] |= T
                            if q == 3:
                                rest[h] |= T
                        emit("concentrated", 6, s, [T] * m + rest)
            if j == 2:
                emit("enlarge", 6, s, [1] * 3 + [3] * 3 + [63] * (L - 6))
            if j == 3:
                emit("enlarge", 6, s, [1] * 3 + [3] * 4 + [63] * (L - 7))
            for width in (2, 4, 6):
                pool = [i for i in range(1, 64) if i.bit_count() <= width]
                count = 0
                for _ in range(1400):
                    if emit("random", 6, s, rng.choices(pool, k=L)):
                        count += 1
                    if count >= 55:
                        break
            if j in (1, 2, 3):
                for _ in range(150):
                    # A common observer makes disjoint compression unavailable.
                    emit("common", 6, s, [rng.randint(1, 63) | 1 for _ in range(L)])
                for _ in range(200):
                    pool = [
                        z
                        for z in range(1, 64)
                        if z.bit_count() >= 3 and z & 7 in (3, 5, 6, 7)
                    ]
                    emit("intersecting", 6, s, rng.choices(pool, k=L))
                for _ in range(250):
                    pool = [z for z in range(1, 64) if z.bit_count() == 3 and z < 32]
                    pool += [z for z in range(1, 64) if z.bit_count() == 4]
                    emit("dense", 6, s, rng.choices(pool, k=L))
        # Four masks of size three with pairwise overlaps of two on the first
        # four owners. Supplement by masks meeting those four at least three times.
        for _ in range(200):
            pool = [z for z in range(1, 64) if (z & 15).bit_count() >= 3]
            emit("triple", 6, s, rng.choices(pool, k=7 + s))
    for leaves in [(0, 0, 0, 0, 0), (0, 0, 0, 0, 1), (0, 0, 0, 1, 1), (0, 0, 0, 0, 2)]:
        base = [1, 1]
        for i, p in enumerate(leaves, 1):
            base += [1 << i] * p + [(1 << i) + 1] * (2 - p)
        for k in range(4):
            emit("star", 6, 6, base + [62] * (3 - k) + [63] * k)
    for line in [
        "28 28 28 28 42 42 42 42 49 49 49 49",
        "56 56 56 56 15 15 15 23 23 23 39 39 39",
    ]:
        y = list(map(int, line.split()))
        emit("short", 6, len(y) - 7, y)

    for s in (5, 6):
        for j in [-2, -1, 0, 1, 2, s - 2]:
            L = 7 + s + j
            emit("uniform", 7, s, [127] * L)
            if j == s - 2:
                continue
            for a in range(1, 4):
                T = (1 << a) - 1
                for m in range(2 * a + 1, a + j + 3):
                    emit("concentrated", 7, s, [T] * m + [127] * (L - m))
            if j == 2:
                emit("enlarge", 7, s, [1] * 3 + [3] * 3 + [127] * (L - 6))
            for _ in range(80):
                emit("random", 7, s, [rng.randint(1, 127) for _ in range(L)])
                if j > 0:
                    emit(
                        "dense",
                        7,
                        s,
                        rng.choices(
                            [v for v in range(1, 128) if v.bit_count() == 4], k=L
                        ),
                    )


def lower_cases():
    for s in (5, 6):
        for _ in range(420):
            # Give each owner a pair, then assign the one or two spare
            # items widely. Enforce the cap separately at admission.
            x = [1 << i for i in range(6) for _ in range(2)] + [0] * (s - 4)
            for i in range(6):
                slots = [a for a, v in enumerate(x) if not v >> i & 1]
                for a in rng.sample(slots, s - 4):
                    x[a] |= 1 << i
            x = [v or 1 for v in x]
            if rng.randrange(2):
                x = [v | 1 for v in x]
            emit("cap sparse", 6, s, x)
        for _ in range(320):
            x = [rng.randint(1, 31) for z in range(8 + s)]
            for z in rng.sample(range(8 + s), s - 2):
                x[z] |= 32
            if rng.randrange(2):
                x = [v | 1 for v in x]
            emit("cap dense", 6, s, x)
    for _ in range(120):
        x = [3, 3, 3, 5, 5, 9, 9, 17, 17, 33, 33, 25, 37]
        if rng.randrange(2):
            x[rng.randrange(13)] &= ~1
        perm = rng.sample(range(6), 6)
        y = [sum(1 << perm[i] for i in range(6) if v >> i & 1) for v in x]
        emit("cap leaves", 6, 5, y)


if __name__ == "__main__":
    run()
    lower_cases()

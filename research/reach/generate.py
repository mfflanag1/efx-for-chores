"""Deterministic test collection. All intervals have integer endpoints."""

from fractions import Fraction
from random import Random
import json
from allocate import allocate
from audit import minimum


rng = Random(82981)
seen = set()


def emit(tag, n, s, items):
    x = items + [0] * (2 * n + s - len(items))
    rng.shuffle(x)
    if len(x) != 2 * n + s:
        raise ValueError((tag, n, s, items))
    key = n, tuple(x)
    if key in seen:
        return False
    if minimum(n, x) < s - 3:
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
        b = a + 1 if a < s + 1 else len(x) + 1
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
    for n in (6, 7, 8, 9, 11):
        for s in range(5, n + 1):
            V = (1 << n) - 1
            for j in range(-3, 3):
                L = n + s + j
                if j <= 0 or n + j <= 8:
                    emit("uniform", n, s, [V] * L)
                for a in range(1, j + 3):
                    T = (1 << a) - 1
                    for u in range(1, j + 4 - a):
                        w = 2 * a + u
                        for q in range(3):
                            y = [V ^ T] * (L - w)
                            if q == 1:
                                y[0] |= 1
                            if q == 2:
                                y = [v | T for v in y]
                            emit("block", n, s, [T] * w + y)
                if n + j <= 8 or j <= 0:
                    for _ in range(40 if n <= 7 else 5):
                        emit("random", n, s, [rng.randint(1, V) for _ in range(L)])
                if j == 1 and n <= 7:
                    for _ in range(200):
                        emit(
                            "intersect",
                            n,
                            s,
                            rng.choices(
                                [m for m in range(V + 1) if (m & 7).bit_count() >= 2],
                                k=L,
                            ),
                        )
                if n == 6 and j in (1, 2):
                    for _ in range(150):
                        emit("low", n, s, [rng.randint(1, V) | 1 for _ in range(L)])
                if j >= 1:
                    for blocks in [
                        [1] * 3 + [2] * 3,
                        [1] * 3 + [2] * 4,
                        [1] * 4 + [2] * 3,
                        [1] * 3 + [6] * 5,
                        [3] * 5 + [4] * 3,
                    ]:
                        if j == 1 and len(blocks) > 6:
                            continue
                        emit("enlarge", n, s, blocks + [V] * (L - len(blocks)))
    for n, s, j, a in (
        (6, 5, 2, 4),
        (6, 6, 2, 4),
        (6, 6, 1, 3),
        (7, 6, 2, 4),
        (7, 7, 2, 4),
        (8, 8, 2, 4),
    ):
        V = (1 << n) - 1
        T = (1 << a) - 1
        C = n + s + j - 2 * a - 1
        for case in range(6):
            for _ in range(50):
                outside = [V ^ T] * C
                for i in range(a, n):
                    h = rng.randrange(C)
                    if outside[h] != (1 << i):
                        outside[h] ^= 1 << i
                mix = [
                    [0] * C,
                    [1] * C,
                    [T] + [0] * (C - 1),
                    [3] * C,
                    [3] * (C - 1) + [0],
                    [rng.randrange(0, T + 1) for _ in range(C)],
                ][case]
                rng.shuffle(mix)
                y = [T] * (2 * a + 1) + [v | b for v, b in zip(outside, mix)]
                perm = rng.sample(range(n), n)
                emit(
                    "boundary",
                    n,
                    s,
                    [sum(1 << perm[i] for i in range(n) if v >> i & 1) for v in y],
                )
    for n in (6, 7):
        for s in range(5, n + 1):
            V = (1 << n) - 1
            for _ in range(25):
                perm = rng.sample(range(n), n)
                x = (
                    [11] * 4
                    + [21] * 4
                    + ([38] * 4 if n == 6 else [102] * 5)
                    + [V] * (s - 5)
                )
                emit(
                    "witnesses",
                    n,
                    s,
                    [sum(1 << perm[i] for i in range(n) if v >> i & 1) for v in x],
                )
    for line in [
        [3, 3, 3, 5, 5, 9, 9, 17, 17, 33, 33, 25, 37],
        [3, 3, 3, 3, 5, 5, 5, 5, 9, 9, 9, 9, 49, 49],
    ]:
        emit("control", 6, len(line) - 8, line)
    for _ in range(150):
        x = [1 << i for i in range(6) for _ in range(2)] + [1, 1]
        for i in range(1, 6):
            for z in rng.sample([a for a, v in enumerate(x) if v != 1 << i], 2):
                x[z] |= 1 << i
        emit("leaves", 6, 6, [v | 1 for v in x])
    for n, s, j in [(15, 13, 0), (24, 6, 1), (32, 5, 2), (40, 5, -1)]:
        V = (1 << n) - 1
        if j <= 0:
            emit("scale", n, s, [V] * (n + s + j))
        else:
            emit("scale", n, s, [3] * 5 + [V ^ 3] * (n + s + j - 5))


if __name__ == "__main__":
    run()

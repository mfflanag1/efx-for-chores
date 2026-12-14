"""Second finite proof. Grow orbits by one item. Close families of saturated sets."""

from itertools import combinations, permutations, product
from functools import lru_cache


def require(q):
    if not q:
        raise ValueError("failed certificate")


def of_size(k):
    return [z for z in range(64) if z.bit_count() == k]


E = of_size(1)
small = E + of_size(2)
triples = of_size(3)
fours = of_size(4)
inside = [[a for a in range(1, 64) if a & z == a] for z in range(64)]


def canonical(x):
    # Permutation-invariant classes. Try all orders within tied classes.
    classes = {}
    for a in E:
        sig = (x.count(a), sum(bool(m & a) for m in x))
        classes.setdefault(sig, []).append(a)
    orders = [permutations(classes[k]) for k in sorted(classes, reverse=True)]
    best = None
    for blocks in product(*orders):
        order = sum(blocks, ())
        rename = {a: 1 << i for i, a in enumerate(order)}
        y = tuple(
            sorted(
                rename[m] if m in rename else rename[m & -m] + rename[m ^ (m & -m)]
                for m in x
            )
        )
        if best is None or y < best:
            best = y
    return best


def counts(x):
    f = [0] * 64
    for m in x:
        f[m] += 1
    for b in E:
        for z in range(64):
            if z & b:
                f[z] += f[z ^ b]
    return f


@lru_cache(60000)
def disjoint(x, k):
    if not k:
        return True
    if len(x) < 2 * k:
        return False
    if disjoint(x[1:], k):
        return True
    return any(
        not x[0] & m and disjoint(x[1:i] + x[i + 1 :], k - 1)
        for i, m in enumerate(x)
        if i
    )


def orbits(j):
    cap = [min(2 * z.bit_count(), z.bit_count() + j + 2) for z in range(63)]
    incidence = {v: [z for z in range(63) if not v & ~z] for v in small}
    current = {()}
    for size in range(13 + j):
        following = set()
        for x in sorted(current):
            M = counts(x)
            yield x, M
            if size == 12 + j:
                continue
            for v in small:
                if any(M[z] >= cap[z] for z in incidence[v]):
                    continue
                y = tuple(sorted(x + (v,)))
                if not disjoint(y, j):
                    following.add(canonical(y))
        current = following


def case_two():
    total = 0
    for x, M in orbits(2):
        total += 1
        live = [z for z in fours if all(M[a] <= a.bit_count() for a in inside[z])]
        deficit = sum(5 - M[z] for z in live)
        # Any larger mask can be replaced by a triple for the incidence upper
        # bound, but a disjoint pair can be created by truncating a four.
        # Include every size-four mask explicitly, if it can still be added.
        most = max(
            [
                sum(v & z == v for z in live)
                for v in triples + fours
                if not disjoint(x + (v,), 2)
            ]
            + [0]
        )
        require(deficit > (14 - len(x)) * most)
    require(total == 640)
    print("Two active owners, small orbits", total, "unresolved 0")


def closures():
    # An exact candidate family consists of all saturated four-sets.
    families = []
    for mask in range(1 << 15):
        H = {z for i, z in enumerate(fours) if mask >> i & 1}
        Z = set(H)
        while True:
            extra = {
                w for a, b in combinations(Z, 2) if a | b < 63 for w in (a | b, a & b)
            } - Z
            if not extra:
                break
            Z.update(extra)
        if Z.intersection(fours) != H:
            continue
        Q = [v for v in triples if not any(v & z == v for z in H)]
        families.append(
            (
                sorted(H),
                [v for v in Z if v.bit_count() < 3],
                [v for v in Z if v.bit_count() == 3],
                Q,
            )
        )
    return families


def possible(x, M, families):
    C = {v: 4 - M[v] for v in triples if all(M[t] <= t.bit_count() for t in inside[v])}
    K = 15 - len(x)
    # If the larger items needed in z were all widened to z,
    # any remaining disjoint matching would also exist before widening.
    allowed = {
        z for z in fours if 8 - M[z] <= K and not disjoint(x + (z,) * (8 - M[z]), 3)
    }
    for H, tiny, three, Q in families:
        if any(z not in allowed for z in H):
            continue
        if any(M[z] != 2 * z.bit_count() for z in tiny):
            continue
        cost = sum(C.get(v, 0) for v in Q)
        if cost > K or any(cost + 8 - M[z] > K for z in H):
            continue
        # Uncovered triple deficits lie outside H. A single new mask can count
        # in two four-sets only when it equals their three-element intersection.
        if any(
            cost + 16 - M[a] - M[b] - (6 - M[a & b] if (a & b).bit_count() == 3 else 0)
            > K
            for a, b in combinations(H, 2)
        ):
            continue
        more = tuple(v for v in Q if v not in three for _ in range(C.get(v, 0)))
        more += tuple(v for v in three for _ in range(6 - M[v]))
        if len(more) > K or disjoint(x + more, 3):
            continue
        if any(c > 2 * v.bit_count() for v, c in enumerate(counts(x + more)[:63])):
            continue
        return True
    return False


def case_three():
    families = closures()
    total = 0
    stars = set()
    for x, M in orbits(3):
        total += 1
        if not possible(x, M, families):
            continue
        center = next(
            (
                a
                for a in E
                if x.count(a) == 2
                and all(x.count(b) + x.count(a + b) == 2 for b in E if b != a)
            ),
            None,
        )
        require(center and len(x) == 12)
        stars.add(tuple(sorted(x.count(v) for v in E if v != center)))
    print("Three active owners, small orbits", total, "closed families", len(families))
    print("Leaf private counts", sorted(stars))
    require(
        total == 3293
        and stars
        == {(0, 0, 0, 0, 0), (0, 0, 0, 0, 1), (0, 0, 0, 1, 1), (0, 0, 0, 0, 2)}
    )


if __name__ == "__main__":
    case_two()
    case_three()
    print("PASS")

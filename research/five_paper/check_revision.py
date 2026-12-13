"""Independent small checks for the revised paper's illustrations and extremal counts.

This script is supplementary. The two computational lemmas still require the full check
in supplement/five_unrestricted/replay.py. No solver, theorem prover or network needed.
"""
from collections import Counter
from functools import reduce
from itertools import combinations, combinations_with_replacement, permutations, product
from operator import or_
from pathlib import Path

ROOT = Path(__file__).resolve().parent / 'supplement'
D = ROOT / 'five_unrestricted'
N = range(5)


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def words(filename):
    return [tuple(ord(c)-65 for c in w) for w in (D/filename).read_text().splitlines()]


def component(edges, start):
    seen = {start}
    while True:
        new = seen | {u for edge in edges if set(edge) & seen for u in edge}
        if new == seen:
            return seen
        seen = new


def tree_seeds():
    # Enumerate four-edge graphs from the ten possible edges.
    result = set()
    by_internal = Counter()
    for edges in combinations(combinations(N, 2), 4):
        if len(component(edges, 0)) < 5:
            continue
        choices = []
        for edge in edges:
            part = component(set(edges)-{edge}, edge[0])
            mask = sum(1 << i for i in part)
            options = [j for j in (mask, 31-mask) if j.bit_count() <= 3]
            choices.append(list(combinations_with_replacement(options, 2)))
        by_internal[sum(len(x) == 3 for x in choices)] += 1
        for parts in product(*choices):
            result.add(tuple(sorted(sum(parts, ()))))
    require(by_internal == {0: 5, 1: 60, 2: 60}, 'wrong tree shape counts')
    actual = set()
    for w in words('seed'):
        if len(w) == 8:
            for p in permutations(N):
                actual.add(tuple(sorted(sum(1 << p[i] for i in N if j & (1 << i)) for j in w)))
    require(len(result) == 725 and result == actual, 'maximal seed set')
    print('Tight trees 5 stars, 60 paths, 60 forks. Exactly 725 length-eight seeds.')


def extremal_remainders():
    # All nonempty masks of size at most three, with repetitions.
    allowed = [i for i in range(1, 32) if i.bit_count() <= 3]
    predicted = set()
    for w in combinations_with_replacement(allowed, 4):
        if all(reduce(or_, t).bit_count() > k for k in range(1, 5) for t in combinations(w, k)):
            predicted.add((0, 0, 0, 0) + w)
    actual = {tuple(sorted(w)) for w in words('remains') if len(w) == 8}
    require(len(predicted) == 4560 and predicted == actual, 'maximal remainder set')
    print('Exactly 4,560 length-eight remainders from strict Hall inequalities.')


def no_protection():
    w = (0, 1, 6, 10, 18)
    require(min(sum(bool(j & (1 << a)) != bool(j & (1 << b)) for j in w)
                for a, b in combinations(N, 2)) == 2, 'separation')
    for own in product(N, repeat=5):
        owner = own[0]
        loads = [sum(1 if j & (1 << owner) else 3
                     for j, i in zip(w, own) if i == k) for k in N]
        require(loads[owner]-1 > min(loads), 'unexpected protection at low cost 1/3')
    print('Five-chores example at ratio three. No protection in any of 3,125 assignments.')


def direct_example():
    first = (ROOT / 'five_agent_2111' / 'direct.txt').read_text().splitlines()[0]
    require(first.split() == '9 2 1 1 0 999 999 666 6e 99'.split(), 'direct key')
    piles = [tuple(int(c, 16) for c in w) for w in first.split()[5:]]
    require(Counter(sum(piles, ())) == {9: 8, 6: 4, 14: 1}, 'direct counts')
    for i, row in enumerate([1, 1, 2, 4, 8]):
        # Costs at two and slopes determine all affine lower bounds.
        intercepts = [sum(1 if row & j else 2 for j in p) for p in piles]
        slopes = [sum(not (row & j) for j in p) for p in piles]
        require(intercepts[i] == (3, 3, 3, 2, 2)[i] and slopes[i] == 0, 'owner cost')
        require(min(intercepts) == 2 and (2, 0) in zip(intercepts, slopes), 'minimum')
    print('First direct record. All five own costs and rival minima agree on the ratio ray.')


if __name__ == '__main__':
    tree_seeds()
    extremal_remainders()
    no_protection()
    direct_example()
    lengths = [max(map(len, words(f))) for f in ('lost', 'lost2')]
    require(lengths == [10, 11], 'transition lengths')
    print('Maximum lengths at the two transitions are ten and eleven.')
    print('PASS')

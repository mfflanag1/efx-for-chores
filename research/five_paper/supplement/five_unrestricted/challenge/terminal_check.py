"""Adversarial check of terminal words and the last exceptional branch.

Run with no argument next to the research tables, or pass their parent directory.
The first two large tables and the ordinary level-2 assignments are left to
the separate full-domain verifier.
"""
from hashlib import sha256
from itertools import combinations_with_replacement, permutations
from pathlib import Path
from struct import iter_unpack
from sys import argv


def check(test, reason):
    if not test:
        raise ValueError(reason)


root = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parent.parent
files = ('lost', 'lost2', 'terminal.txt', 'batches.in', 'level2.bin')
contents = {name: (root / name).read_bytes() for name in files}
for name in files:
    print(sha256(contents[name]).hexdigest(), name)

agents = range(5)
orders = tuple(permutations(agents))
symbols = [chr(65 + j) for j in range(32) if j.bit_count() <= 3]
ALPHABET = set(symbols)
SPECIAL = {'B'*7 + s for s in ('GKS', 'GLT', 'GKT', 'HLT')}


def read(name):
    return contents[name].decode('ascii').splitlines()


def masks(word):
    check(set(word) <= ALPHABET and word.count('A') <= 4, ('alphabet', word))
    return tuple(ord(c)-65 for c in word)


def best_assignment(v):
    # A pile gets one item. Each agent with any cheap option has to receive one.
    active = {i for i in agents if any((1 << i) & j for j in v)}
    return any(all((1 << i) & v[p[i]] for i in active) for p in orders)


lost, lost2 = read('lost'), read('lost2')
all_words = lost + lost2
check((len(lost), len(lost2), len(set(all_words))) == (183, 7, 190), 'terminal numbers')
check(SPECIAL <= set(lost2), 'special classes')
table = {}
for line in read('terminal.txt'):
    x, f, *interval, owners = line.split()
    check(interval == ['2', '1', '1', '0'], ('wrong ray', x))
    check(x not in table and len(x) == len(owners) and set(owners) <= set('01234'), x)
    check(f == ('1' if x in SPECIAL else '0'), ('wrong protected set', x))
    table[x] = tuple(map(int, owners))
check(set(table) == set(all_words), 'missing or surplus terminal')

actual = protected = 0
for x in all_words:
    v, p = masks(x), table[x]
    # Every reassignment of labels from canonical names to actual agents.
    for perm in orders:
        items = [(perm[h], {perm[i] for i in agents if mask & (1 << i)})
                 for mask, h in zip(v, p)]
        for cheap, dear in ((1,2), (0,1)):
            for i in agents:
                own = []
                load = [0]*5
                for h, bits in items:
                    value = cheap if i in bits else dear
                    load[h] += value
                    if h == i:
                        own.append(value)
                for d in own:
                    check(load[i] - d <= min(load), ('deletion', x, perm, i, d))
                    actual += 1
                if x in SPECIAL and i == perm[0]:
                    check(load[i] - cheap <= min(load), ('unit', x, perm))
                    protected += 1
print('Terminal words', len(table), 'renamings per word', len(orders))
print('All-pile minimum checks for literal deletions',actual,'and hypothetical units',protected)

# The only excluded five-selection is AAAAA, removed before decomposition.
expected = {''.join(t) for t in combinations_with_replacement(symbols, 5)
            if t != ('A',)*5 and best_assignment(masks(t))}
batches = read('batches.in')
check(len(batches) == len(expected) and set(batches) == expected, 'wrong batch domain')
print('Legal labelled batch multisets',len(expected))

sentinel = (1 << 64)-1
records = iter_unpack('<Q', contents['level2.bin'])
count = 0
marked = set()
for core in lost2:
    for b in batches:
        if core.count('A') + b.count('A') > 4:
            continue
        value, = next(records)
        if value == sentinel:
            marked.add((core,b))
        count += 1
check(next(records,None) is None, 'trailing data')
check(marked == {(x,'BBBBB') for x in SPECIAL}, ('unexpected terminal markers', marked))
print('Last-level marker scan',count)
for x,b in sorted(marked):
    print('Exceptional pair', x,b)
print('PASS')

"""Labelled stress and branch checks for five.py, to run after the tables exist."""
import sys
from collections import Counter
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
from random import Random

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import five

rng = Random(520261212)
agents = range(5)
perms = tuple(permutations(agents))
labels = Counter()
routes = Counter()
count = Counter()
inserts = [15,23,27,29,30,31]
huge = 10**45 + 21
near_two = F(huge*2+1, huge)
rvals = (near_two, F(5,2), F(9,2), F(huge,37))
profiles = tuple(tuple(F((j >> i)&1, 2) for i in agents) for j in range(32)) + (
    (0, F(1,3), F(1,2), F(1,huge), F(huge-1,2*huge)),
    (F(1,2), 0, F(2,9), F(1,huge), 0),
)


def require(value, error):
    if not value:
        raise ValueError(error)


def lift(masks,p):
    return [sum(1 << p[i] for i in agents if v & (1 << i)) for v in masks]


def run(v, profile, expected=None, public=False):
    common = isinstance(profile, F)
    r = profile if common else None
    x = (1/r,)*5 if common else tuple(map(F, profile))
    z,route = five.construct(v,x,r)
    require(expected is None or route == expected, ('route', expected, route))
    if public:
        alt = five.allocate(r,v) if common else five.personalized(x,v)
        require(alt == z, 'different public result')
        count['public'] += 1
    require(len(z)==5 and all(type(j) is int for w in z for j in w)
            and sorted(e for w in z for e in w)==list(range(len(v))), 'labels')
    for i in agents:
        # Independent literal deletion against every pile with row-scaled integer costs.
        lo,hi = x[i].numerator, x[i].denominator
        prices = [lo if (j >> i)&1 else hi for j in v]
        totals = [sum(prices[e] for e in w) for w in z]
        for e in z[i]:
            require(all(totals[i]-prices[e]<=t for t in totals),('EFX',v,i,e,x))
            if not prices[e]:
                count['free_deletions'] += 1
    key='common' if common else 'personalized'
    labels[key] += len(v)
    routes[route] += 1
    count[key] += 1
    count['max_items']=max(count['max_items'], len(v))
    return z


# All terminal words under every permutation. Vary prices through all corners,
# both common and independent ones, including literal removal of a zero.
for number,line in enumerate((ROOT/'terminal.txt').read_text().splitlines()):
    word = line.split()[0]
    v = [ord(s)-65 for s in word]
    for j,p in enumerate(perms):
        profile = rvals[(j+number)%len(rvals)] if j%3==0 else profiles[(j+number)%len(profiles)]
        run(lift(v,p), profile, 'terminal1' if number<183 else 'terminal2', j==1)

# Pure repetitions of the actual four terminal patterns and a nonpure batch
# behind q or q-1 pure B batches. Check the location of that nonpure batch directly.
for u,word in enumerate(('GKS','GLT','GKT','HLT')):
    tail = [ord(c)-65 for c in word]
    for j,p in enumerate(perms):
        q = (2,7,13,19,32)[j%5] if j else 4000
        profile = rvals[u] if j%2 else profiles[(j+u)%len(profiles)]
        full = lift([1]*7+[2]*5+[1]*(5*q+5)+tail,p)
        ids=list(range(len(full)))
        held,other = five.select_seed(ids, full, five.distances(ids,full))
        residue, groups = five.decompose(other,full)
        pure = [all(full[e] == 1 << p[0] for e in b) for b in groups]
        prefix=pure.index(False)
        require(prefix in (q-1,q) and pure[-2:]==[True,True], 'nonpure position')
        count['reorder_trials'] += 1
        count['longest_pure_prefix'] = max(prefix,count['longest_pure_prefix'])
        # The pure version hits the repeat branch. The mixed one has to
        # find its nonpure batch, accounting for the permuted exceptional bit.
        run(lift([1]*(5*q+12)+tail,p),profile,'repeat',j==0)
        run(full,profile,'level2',j==0)

# Regression on empty piles, extreme ratios, equal and near rows, restoration
# of all high-support types, and all-expensive rounds with excess residues.
for v in ([],[0],[31],[1,1,1],[15]*11,[0]*101,inserts*12,[1,2,3,4,5]):
    for r in (F(1),F(3,2),F(2),near_two,F(huge)):
        run(v,r,public=True)
for k in range(400):
    i,j = rng.sample(list(agents),2)
    allowed = [s for s in range(32) if s.bit_count()<=3 and ((s>>i)^(s>>j))&1==0]
    v = rng.choices(allowed,k=10+k%34)
    if k%3: v.append(1<<i)
    v += [0]*(5*(k%4)) + inserts*(1+k%3)
    rng.shuffle(v)
    run(v,rvals[k%len(rvals)],public=k<8)

# The sole discrepancy can become cheap for four on merging, even though
# the original item is cheap for just three. Test every choice of rows.
for j,p in enumerate(perms):
    v=lift([3]*7+[7]*5+[26]+[20]*4+[24]*6+[12]*3+[0]*10+inserts,p)
    for r in rvals:
        run(v,r,public=j==0)
        count['merge_insert_trials'] += 1

# All sampled inventories here have a seed. Compare a reduced assignment at
# independent endpoints before any minimum insertions. Then restore chores
# with every possible high-support cheap set, under independent prices.
seeds = (ROOT/'seed').read_text().splitlines()
for k,seed in enumerate(seeds):
    v=[ord(s)-65 for s in seed]+[0]*(5*(k%5)+k%5)
    v+=rng.choices([s for s in range(1,32) if s.bit_count()<=3],k=k%25)
    rng.shuffle(v)
    v=lift(v,perms[k%120])
    first=run(v,profiles[0])
    require(run(v,profiles[31])==first, 'assignment varies before insertion')
    if k==0:v+=inserts*250
    else:v+=inserts*(1+k%3)
    rng.shuffle(v)
    run(v,profiles[k%len(profiles)],public=k%31==0)
    run(v,rvals[k%len(rvals)])
    run(v,(F(1),F(3,2),F(2))[k%3])

for bad in (
    lambda:five.allocate(F(1,2), []),
    lambda:five.allocate(3, [-1]),
    lambda:five.allocate(3, [32]),
    lambda:five.personalized([0]*5, inserts*2),
    lambda:five.personalized([0]*4, [1,2,4,8,16]),
    lambda:five.personalized([0,0,0,0,F(2,3)], [1,2,4,8,16]),
):
    try:bad()
    except ValueError:count['rejections']+=1
    else:raise ValueError('invalid input accepted')

require(set(routes)>={'round_robin','level0','level1','level2','repeat','terminal1','terminal2',
                     'near_one','near_swap','near_equal'},routes)
for name,data in [('counts',count),('items',labels),('paths',routes)]:
    print(name,dict(sorted(data.items())))
print('PASS')

"""Strong EFX for any number of agents with costs {0,low_i,high_i}, high_i <= 2 low_i.
Takes integer-scaled rows; columns are individual chores. No type restrictions.
"""
from itertools import combinations_with_replacement, product
import random
import json

def allocate(cost):
    n = len(cost)
    assert n
    m = len(cost[0])
    for row in cost:
        values = sorted(set(row)-{0})
        assert len(row)==m and len(values)<=2 and (not values or 0 < values[0] <= values[-1] <= 2*values[0])
    bags=[[] for _ in cost]
    positive=[]
    zeros=[]
    for e in range(m):
        free={i for i,row in enumerate(cost) if not row[e]}
        if free:
            zeros.append((e,free))
        else:
            positive.append(e)

    # Inclusion-minimal set meeting all free-agent sets.
    cover=set(range(n))
    for i in range(n):
        if all(free & (cover-{i}) for e,free in zeros):
            cover.remove(i)
    for e,free in zeros:
        bags[min(cover & free)].append(e)
    q,s=divmod(len(positive),n)
    short=sorted(cover)[:n-s]
    pending=sorted(cover)[n-s:]
    outsiders=sorted(set(range(n))-cover)
    if len(short)<n-s:
        extra=n-s-len(short)
        short.extend(outsiders[:extra])
        outsiders=outsiders[extra:]

    swaps=0
    long=[]
    def choose(i):
        return min(positive,key=cost[i].__getitem__)
    def assign(i,e):
        bags[i].append(e)
        positive.remove(e)
    for i in pending:
        e=choose(i)
        victim=next((j for j in short if sum(cost[i][f] for f in bags[j])<cost[i][e]),None)
        if victim is None:
            long.append(i)
            assign(i,e)
        else:
            swaps+=1
            bags[i].extend(bags[victim])
            bags[victim]=[]
            short[short.index(victim)]=i
            outsiders.append(victim)
    for i in outsiders:
        long.append(i)
        assign(i,choose(i))
    assert len(long)==s and len(short)==n-s
    for _ in range(q):
        for i in long+short:
            assign(i,choose(i))
    return bags,swaps

def verify(cost,bags):
    assert len(bags)==len(cost)
    assert sorted(e for bag in bags for e in bag)==list(range(len(cost[0])))
    for i,row in enumerate(cost):
        loads=[sum(row[e] for e in bag) for bag in bags]
        # Direct definition, including zero removals.
        for e in bags[i]:
            if loads[i]-row[e] > min(loads):
                raise AssertionError((i,e,cost,bags,loads))

def tests():
    rng=random.Random(20261212)
    def run(cases):
        cases_seen=swaps=maximum=0
        for cost in cases:
            bags,k=allocate(cost)
            verify(cost,bags)
            cases_seen+=1
            swaps+=k
            maximum=max(k,maximum)
        return dict(instances=cases_seen,merges=swaps,maximum_merges=maximum)

    def exhaustive():
        for n,m in [(2,6),(3,4),(4,3)]:
            for entries in product((0,1,2),repeat=n*m):
                yield [entries[i*m:(i+1)*m] for i in range(n)]
    def five():
        columns=list(product((0,2,3),(0,1,2)))
        for a in range(1,5):
            for seq in combinations_with_replacement(columns,10):
                x,y=zip(*seq)
                yield [x]*a+[y]*(5-a)
    def diverse():
        for _ in range(25000):
            n=rng.randrange(1,15)
            m=rng.randrange(0,65)
            ratios=[rng.randrange(5,11) for i in range(n)]
            # Private zero columns stress the merge path.
            if rng.randrange(2) and m>=n:
                yield [[0 if i==j else (5 if j<n else r) for j in range(m)] for i,r in enumerate(ratios)]
            else:
                yield [[rng.choice((0,5,r,r,r)) for j in range(m)] for i,r in enumerate(ratios)]
    for name,source in [('all_ordered_small',exhaustive),('all_five_two_types_m10',five),('seeded',diverse)]:
        print(json.dumps({name:run(source())}),flush=True)

if __name__=='__main__':
    tests()

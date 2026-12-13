"""Exact examples and implementation checks for the reduced thirteen-chore case."""
from collections import Counter
from itertools import combinations, permutations
from pathlib import Path
from random import Random
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'sevenplus'))
from flow import matching, allocate

def check(ok):
    if not ok:raise ArithmeticError("certificate failed")

def agents(bits):
    return [1<<i for i in range(6) if bits & (1<<i)]

def graph(x):
    return [frozenset(j for j,m in enumerate(x) if m&a) for a in range(64)]

def reduced(x,g):
    rows=Counter(g[i] for i in agents(63))
    return (len(x)==13 and len(set(x)-{0})>=8 and all(0<=a<64 and a.bit_count()<=4 for a in x)
            and len(rows)>=5 and all(len(g[a])>a.bit_count() for a in range(1,64))
            and not any(b<a and len(a-b)<=rows[a] for a in rows for b in rows))

def verify(x,piles,prices):
    check(sorted(j for p in piles for j in p)==list(range(13)) and len(piles)==6)
    for lo,hi in prices:
        for i,pile in enumerate(piles):
            v=[lo if m&(1<<i) else hi for m in x]
            for j in pile:
                for rival in piles:
                    check(sum(v[t] for t in pile if t!=j)<=sum(v[t] for t in rival))

def fallback(x,g):
    tight=[a for a in range(1,64) if len(g[a])==a.bit_count()+1]
    blocks=[a for a in tight if all(not (a!=b and a&b==a) for b in tight)]
    check(blocks and all(not(a&b) and g[a].isdisjoint(g[b]) for a,b in combinations(blocks,2)))
    L=sum(blocks)
    H=63^L
    k=L.bit_count()
    check(all(len(g[a]-g[L])>=2*a.bit_count()+2 for a in range(1,64) if a&H==a))
    piles={p:[] for p in agents(63)}
    left=set(range(13))
    def give(p,j):
        left.remove(j)
        piles[p].append(j)
    def fill(extra=0):
        slots=agents(H)*2+([extra] if extra else [])
        def search(slot):
            if slot==len(slots):return True
            p=slots[slot]
            for j in sorted((g[p]-g[L])&left):
                give(p,j)
                if search(slot+1):return True
                left.add(piles[p].pop())
            return False
        check(search(0))
    def pair():
        who=[p for p in agents(L) if not piles[p]]
        n=len(who)
        check(len(left)==2*n)
        seq=[]
        for b in blocks:
            a=sorted(g[b]&left)
            check(len(a)<=n)
            seq+=a
        seq+=sorted(left-g[L])
        for i,p in enumerate(who):
            give(p,seq[i])
            give(p,seq[i+n])
    two=[p for p in agents(L) if len(g[p])==2]
    if H and len(blocks)>1:
        label='several'
        fill(agents(H)[0])
        pair()
    elif two:
        label='two'
        p=two[0]
        fill()
        for j in sorted(g[p]):give(p,j)
        other=[b for b in blocks if not b&p and len(g[b])==k]
        b=next(b for b in blocks if b&p)
        give(p,min(g[other[0]] if other else left-g[b]))
        if other:label='two-oversized'
        pair()
    elif k==2:
        label='singleton'
        a,b=agents(L)
        p,j=next((p,j) for p in agents(H) for j in sorted(left-g[L]-g[p]))
        give(a,j)
        for j in sorted(g[L]):give(b,j)
        fill(p)
    else:
        b=blocks[0]
        label='private-'+str(b.bit_count())+('-split' if not H else '')
        check(b.bit_count() in (3,4))
        p=next(p for p in agents(b) if all(g[p]-g[q] for q in agents(b^p)))
        t={min(g[p]-g[q]) for q in agents(b^p)}
        for j in sorted(t)+sorted(g[p]-t)[:3-len(t)]:give(p,j)
        fill()
        pair()
    check(not left)
    verify(x,list(piles.values()),[(0,1),(1,2)])
    return label

def test(x):
    g=graph(x)
    if not reduced(x,g):return None
    ok=False
    for i in range(6):
        p=1<<i
        # Compare fixed-p matching with the two Hall obstructions.
        predicted=all(len(g[a])>=a.bit_count()+2 and len(g[p]-g[63^a])<=2*a.bit_count()+1
                      for a in range(1,64) if a&p)
        check(predicted==(matching(6,x,(i,)) is not None))
        ok|=predicted
    if ok:
        price=[(1,2),(7,15),(1,3),(4,13),(1,100)][sum(x)%5]
        piles=allocate([price]*6,x)
        check(piles is not None)
        verify(x,piles,[price])
        return 'held'
    return fallback(x,g)

if __name__=='__main__':
    # Directly exercise two sufficient constructions even if an earlier test applies.
    special={
        'singleton':[3,7,11,4,8,16,32,12,24,48,36,20,40],
        'two-oversized':[1,1,2,60,58,54,46,30]+[0]*5,
    }
    seeds={
        'several':[1,2,3,4,8,12,16,32]+[48]*5,
        'private-3':[7,6,5,3,24,40,48]+[56]*6,
        'private-4':[15,14,13,11,7,16,32]+[48]*6,
        'private-3-split':[3,5,6,7,24,40,48,56]+[0]*5,
        'two':[1,2,4,7,24,40,48]+[56]*6,
        'two-split':[1,2,3,4,8,12,16,32,48]+[0]*4,
    }
    r=Random(131226)
    counts=Counter()
    bypass=Counter()
    for label,x in {**special,**seeds}.items():
        for perm in permutations(range(6)):
            y=[sum(1<<perm[i] for i in range(6) if a&(1<<i)) for a in x]
            r.shuffle(y)
            if label in special:
                check(fallback(y,graph(y))==label)
                bypass[label]+=1
            else:
                out=test(y)
                check(out==('two' if label=='two-split' else label))
                counts[out]+=1
    print('Direct construction tests with filters bypassed',sorted(bypass.items()))
    print('Reduced fixtures under all 720 agent permutations with shuffled items',sorted(counts.items()))
    cases=[a for a in range(64) if a.bit_count()<=4]
    randoms=Counter(test(r.choices(cases,k=13)) for _ in range(5000))
    randoms.pop(None,None)
    print('Of 5000 seeded random inputs passing filters',sorted(randoms.items()))
    print('Reduced complete allocations',sum(counts.values())+sum(randoms.values()))
    print('Fixed-agent matching comparisons',6*(sum(counts.values())+sum(randoms.values())))
    print('PASS')


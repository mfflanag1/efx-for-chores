"""Exploratory fourteen-item Hall filter. No claim of coverage beyond the sample."""
from itertools import combinations
from random import Random
from collections import Counter
from check import graph, check, matching

def obstruction(g,p):
    for a in range(1,64):
        if len(g[a])<a.bit_count()+2*(p&a).bit_count():
            return ('lower',a)
    for t in range(1,64):
        if len(g[p]-g[63^t])>2*t.bit_count()+(p&t).bit_count():
            return ('upper',t)
    return ('pass',0)

def candidate(x,g):
    rows=Counter(g[1<<i] for i in range(6))
    u=[a for a,v in Counter(x).items() if a and v%6]
    return (len(x)==14 and all(a.bit_count()<=4 for a in x) and x.count(0)<6
            and len(u)>=8 and all(any(a&(1<<i) for a in u) for i in range(6))
            and len(rows)>=5 and all(len(g[a])>a.bit_count() for a in range(1,64))
            and not any(b<a and len(a-b)<=rows[a] for a in rows for b in rows))

def run(x):
    g=graph(x)
    if not candidate(x,g):return None
    c=Counter()
    for i,j in combinations(range(6),2):
        kind,t=obstruction(g,(1<<i)|(1<<j))
        check((kind=='pass')==(matching(6,x,(i,j)) is not None))
        c[kind]+=1
    return c

if __name__=='__main__':
    # Ensure an all-lower case and one where both types occur.
    for x in [[3,5,6,7,24,40,48,56,1]+[0]*5,
              [1,2,3,4,8,12,16,32]+[48]*5+[0]]:
        c=run(x)
        check(c and not c['pass'])
        print('Masks',x,'blocked choices',sorted(c.items()))
        piles=([[0,1,8],[2,9],[3,10],[4,5,7],[6,11],[12,13]] if x[0]==3 else
               [[0,4],[1,5],[2,13],[3,12],[6,8,9],[7,10,11]])
        check(sorted(j for pile in piles for j in pile)==list(range(14)))
        for lo,hi in [(0,1),(1,2)]:
            for i,pile in enumerate(piles):
                cost=[lo if m&(1<<i) else hi for m in x]
                minimum=min(sum(cost[j] for j in row) for row in piles)
                for e in pile:check(sum(cost[j] for j in pile if j!=e)<=minimum)
        print('Two-triple EFX at both endpoints PASS',piles)
    r=Random(141226)
    universe=[a for a in range(64) if a.bit_count()<=4]
    totals=Counter()
    hist=Counter()
    for _ in range(2000):
        c=run(r.choices(universe,k=14))
        if c:
            totals.update(c)
            hist[c['pass']]+=1
    print('Seeded draws 2000 retained',sum(hist.values()),'comparisons',sum(totals.values()))
    print('First obstruction',sorted(totals.items()))
    print('Number of choices admitted and frequency',sorted(hist.items()))
    print('PASS')


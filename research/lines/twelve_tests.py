"""Generate explicit six-agent cases and certify all prices with direct costs."""
from random import Random
from itertools import combinations
from collections import Counter
from fractions import Fraction
from twelve import allocate12
from audit import surplus,verify,require
import json

g=Random(123569)
stats=Counter()
seen=set()


def run():
    edges=[(1<<a)|(1<<b) for a,b in combinations(range(6),2)]
    for family in range(5):
        good=0
        for _ in range(40000):
            if family==0:x=g.choices([v for v in range(1,64) if v.bit_count()<=4],k=12)
            if family==1:x=g.choices([v for v in range(1,64,2) if v.bit_count()==4],k=11)+[1]
            if family==2:x=[63-z for z in g.choices(edges,k=12)]
            if family==3:x=[3]*2+[3|v for v in g.choices([z for z in edges if z%4==0],k=10)]
            if family==4:x=[7]+[g.choice([3,5,6])|g.choice([24,40,48]) for i in range(11)]
            x+=[0]*5
            g.shuffle(x)
            if tuple(x) in seen or min(surplus(6,x)[1:])!=4:continue
            seen.add(tuple(x))
            good+=1
            for h in range(1,13):
                trace=[]
                B=allocate12(x,Fraction(2*h+1,2),trace=trace)
                stats['directed checks']+=verify(6,x,B,h,1)
                stats['directed checks']+=verify(6,x,B,h+1,1) if h<12 else verify(6,x,B,1,0)
                if h==5:stats[trace[0]]+=1
            if good==90:break
        require(good==90,(family,good))
    require(all(stats[k] for k in ['triple','unique','disjoint','covering pair']),stats)
    print(len(seen),'distinct labelled inputs, 12 intervals each')
    print(dict(sorted(stats.items())))
    print('PASS')

if __name__=='__main__':run()

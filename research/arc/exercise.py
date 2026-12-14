"""Tests of the strengthened five-agent theorem and six-agent returns."""
from collections import Counter
from fractions import Fraction
from itertools import product
from random import Random
from reduced import reduced,visible_mark
from allocate import allocate
from audit import verify,require,surplus

g=Random(781982)
stats=Counter()
events=Counter()
seen=set()

def emit(items,kind,lift=False):
    x=list(items)+[0]*(16-len(items))
    g.shuffle(x)
    if min(surplus(5,x)[1:])<4 or tuple(x) in seen:return False
    seen.add(tuple(x))
    stats[kind]+=1
    stats['visible '+str(len(items))]+=1
    # At the indicated integer thresholds and interior rational prices.
    y=[(v<<1)|1 for v in x]+[1,1]
    require(min(surplus(6,y)[1:])>=4,'lift')
    if lift:stats['six']+=1
    for r in [2,Fraction(5,2),3,Fraction(7,2),4,6,7,18]:
        log=[]
        B=reduced(x,r,trace=log)
        events.update(log)
        stats['directed checks']+=verify(5,x,B,r.numerator,r.denominator)
        if lift:
            P=allocate(6,y,r)
            stats['directed checks']+=verify(6,y,P,r.numerator,r.denominator)
    return True

def run():
    for a in range(5):
        others=[1<<i for i in range(5) if i!=a]
        private=1<<a
        for counts in product(range(3),repeat=4):
            if sum(counts)>2:continue
            for count in range(4):
                x=[private]*3+[31]*count+[31-private]*(3-count)
                for b,c in zip(others,counts):x+=[b]*c+[b+private]*(2-c)
                require(emit(x,'exception',True),'star')
    for L in range(9,15):
        for t in range(4,L-7):
            emit([1]*t+[30]*(L-t-2)+[31]*2,'private',True)
        for t in range(6,L-4):
            emit([3]*t+[28]*(L-t-3)+[31]*3,'two',True)
        n=0
        for _ in range(50000):
            x=g.choices(range(1,32),k=L)
            if emit(x,'scattered',n<10):n+=1
            if n==100:break
        require(n==100,'random')
    for items in [[7]*8+[31]*6,[3,5,6]+[31]*9,[15,23,27,29,30]*2+[31]*2,
                  [7,11,13,14]+[31]*6+[23,27],[30]*6+[29]*6,[31]*12,
                  [1,2,3,4,5,8,9,16,17]+[31]*4,[31]*14,[31]*13]:
        emit(items,'selected',True)
    for x in [[3,5,6]+[31]*9,[15,23,27,29,30]*2+[31]*2,[7,11,13,14]+[31]*6+[23,27]]:
        log=[]
        B=visible_mark(x+[0]*4,list(range(12)),log)
        events.update(log)
        for r,u in [(2,1),(1,0)]:stats['forced checks']+=verify(5,x+[0]*4,B,r,u)
    print(dict(sorted(stats.items())))
    print(dict(sorted(events.items())))
    require(all(events[k] for k in ['four patterns','unique pair','unique four','compress 1','compress 2','compress 3','remove 3 -2','round 4 1']),events)
    print('PASS')
if __name__=='__main__':run()

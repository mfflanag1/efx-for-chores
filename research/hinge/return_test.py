"""Check the price bound and six-owner return. No solver is needed."""
from audit import require,verify,surplus
from collections import Counter
from fractions import Fraction
from random import Random
from itertools import combinations
from allocate import allocate
import six

rng = Random(5204)
stats = Counter()


def check_six(y,force=False):
    x = y+[0]*5
    f = surplus(6,x)
    require(len(y)==14 and all(y) and min(f[1:])>=5,'surplus')
    # A direct rank calculation, independent of the cut code.
    highest = max(min(f[A] for A in range(64) if A>>i&1) for i in range(6))
    small = six.allocate(6,x,'3/2')
    require(sorted(z for row in small for z in row)==list(range(19)),'small partition')
    for r in (1,2):
        for i,row in enumerate(small):
            price = [1 if m>>i&1 else r for m in x]
            least = min(sum(price[z] for z in Q) for Q in small)
            require(all(sum(price[v] for v in row if v!=z)<=least for z in row),'small EFX')
            stats['small EFX']+=len(row)*5
    tags = []
    B = six.inner(x,2,tags,mixed_only=force)
    stats.update(tags[:1])
    if not force:
        require(('one long' in tags)==(highest==8),'rank')
    if 'heavy '+tags[0][-1] in tags:
        stats.update(tags[1:])
    if 'one long' not in tags:
        for r,unit in [(2,1),(1,0)]:
            stats['comparisons']+=verify(6,x,B,r,unit)
    else:
        for a in range(2,16):
            for p in [a,Fraction(2*a+1,2)]:
                B = six.allocate(6,x,p)
                stats['comparisons']+=verify(6,x,B,a,1)
                if p!=a:
                    stats['comparisons']+=verify(6,x,B,a+1 if a<15 else 1,int(a<15))
    # Adjoin the private owner, extending every nonzero mask.
    if max(y.count(1<<i) for i in range(6))>2 or any(
            sum(not m&~A for m in y)>=3*A.bit_count() for A in range(1,64)):
        return
    z = [1]*5+[2*v+1 for v in y]+[0]*2
    require(min(surplus(7,z)[1:])>=5,'outer surplus')
    log = []
    Q = allocate(7,z,9,trace=log)
    require('six return' in log,'return not reached')
    stats['seven returns']+=1
    stats['comparisons']+=verify(7,z,Q,9,1)


def projected():
    for n in range(8,14):
        full = (1<<n)-1
        for s in range(7,n+1):
            for a in range(1,s):
                block = (1<<a)-1
                for u in range(2,s-2-2*a):
                    # Make the private group a largest maximizer.
                    x = [block]*(3*a+u)+[full]*(n+2*s-2-3*a-u)+[0]*(n-s+2)
                    rng.shuffle(x)
                    f = surplus(n,x)
                    require(min(f[1:])>=s-2,'surplus')
                    cap,size = max((f[-1]-f[-1-A]-2*A.bit_count(),A.bit_count()) for A in range(1<<n))
                    require((cap,size)==(u,a),'maximizer')
                    stats['price profiles']+=1
                    # All integer ratios, plus witnesses for every intervening interval.
                    stop = 2+(n+1)//(s-5)
                    for r in range(2,stop+1):
                        for p in ([r] if r==stop else [r,Fraction(2*r+1,2)]):
                            log = []
                            B = allocate(n,x,p,trace=log)
                            require('triple return' in log,'wrong projection')
                            stats['relabel']+=log.count('relabel')
                            stats['one removed' if a==1 else 'several removed']+=1
                            stats['comparisons']+=verify(n,x,B,r,1)
                            if p!=r:
                                stats['comparisons']+=verify(n,x,B,r+1,1)


def run():
    for t in (2,3,4):
        D = (1<<t)-1
        y = [D]*(t+3)+[63-(1<<(i%t)) for i in range(11-t)]
        check_six(y,True)
        check_six(y)
    check_six([1]*4+[62]*8+[63]*2,True)
    check_six([63]*14)
    for width in (2,3,4,5,6):
        pool = [v for v in range(1,64) if 2<=v.bit_count()<=width]
        if width==2:
            pool += [v for v in range(1,64) if v.bit_count()==3]
        for _ in range(60):
            while True:
                y = rng.choices(pool,k=14)
                if min(surplus(6,y)[1:])>=5:
                    break
            check_six(y)
    projected()
    require(all(stats[k] for k in ['one long','disjoint','relabel','several removed','one removed',
                                   'heavy 2','heavy 3','heavy 4','seven returns']),stats)
    print(dict(sorted(stats.items())))
    print('PASS')


if __name__=='__main__':
    run()

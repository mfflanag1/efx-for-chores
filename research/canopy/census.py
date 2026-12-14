"""Five agents and three observers per visible item. Replace all cuts by subsets."""
from collections import Counter
from itertools import combinations_with_replacement
from fractions import Fraction
import allocate as alg
from audit import require,surplus,verify


def run():
    stats=Counter()
    masks=[i for i in range(32) if i.bit_count()==3]
    for a in combinations_with_replacement(masks,13):
        if any(sum(bool(z&v) for z in a)<5 for v in (1,2,4,8,16)):continue
        x=list(a)+[0,0]
        f=surplus(5,x)
        if min(f[1:])!=4:continue
        stats['profiles']+=1
        def enum(n,y,c=1,force=None,root=None,edges=(),largest=True):
            require((n==2 or (n==5 and y==x)) and root is None,'unexpected cut')
            b=1<<force if isinstance(force,int) else alg.mask(force or ())
            g=f if n==5 else surplus(n,y)
            score=lambda A:g[A]-(c-1)*A.bit_count()-sum((A>>u)&(A>>v)&1 for u,v in edges)
            values=[(score(A),A) for A in range(1<<n) if A&b==b]
            v=min(values)[0]
            z=0 if largest else (1<<n)-1
            for w,A in values:
                if w==v:z=z|A if largest else z&A
            require(score(z)==v,z)
            return v,frozenset(i for i in range(n) if z>>i&1)
        alg.cut=enum
        # Every pair of these masks intersects. No matching routine is needed for that test.
        alg.compressed=lambda *args:None
        for r in [Fraction(5,2),7]:
            ev=[]
            B=alg.core(5,x,5,r,ev)
            stats['checks']+=verify(5,x,B,r.numerator,r.denominator)
            stats[ev[1]]+=1
    print(dict(sorted(stats.items())))
    print('PASS')

if __name__=='__main__':run()

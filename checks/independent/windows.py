"""Independent exact-arithmetic verification of failing windows. Run with python3 -B windows.py.
Count triples are H,X,Y. No imports from the project. All comparisons exact.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import ceil, floor
import json

def witness(a,b,r):
    h,x,y = a+b-2,2*a+1,b+1
    if r<=2:
        # The round robin at r=2 supports the whole closed interval [1,2].
        n=a+b
        rounds,prefix=divmod(h+x+y,n)
        bag=Counter(H=h,X=x,Y=y)
        Z=['']*n
        for i in list(reversed(range(prefix)))+list(range(n))*rounds:
            item=next(z for z in ('XHY' if i<a else 'YHX') if bag[z])
            Z[i]+=item
            bag[item]-=1
        return Z
    c=ceil(r)
    if r<=a:
        if 2*c<=a+3:
            v=['H']*(a-2)+['','']
            loads=[r]*(a-2)+[0,0]
            for _ in range(x):
                k=loads.index(min(loads))
                loads[k]+=1
                v[k]+='X'
            assert all(len(p)>=2 for p in v)
            return v+['HY']*(b-1)+['HYY']
        A=['X'*c]*2+['HH']+['H'+'X'*(i<x-2*c) for i in range(a-3)]
        B=['Y'*min(c,y)]+['H'+'Y'*(i<y-c) for i in range(b-1)]
        return A+B
    assert r>=a+1
    k=min(x,1+floor(r))
    return ['X'*k]+['H'+'X'*(i<x-k) for i in range(a-1)]+['H']*(b-1)+['Y'*y]

def check(a,b,Z,r,slope=False):
    # Positive supporting weights give fractional Pareto optimality at r>1.
    assert len(Z)==a+b and Counter(''.join(Z))==Counter(H=a+b-2,X=2*a+1,Y=b+1)
    def price(t,z):return (0 if slope else 1) if t==z else r
    if not slope:
        assert any(all(w[t]*price(t,z)<=w[s]*price(s,z)
                       for i,p in enumerate(Z) for t,s in [('X','Y') if i<a else ('Y','X')] for z in p)
                   for w in (dict(X=1,Y=1),dict(X=r,Y=1),dict(X=1,Y=r)))
    for t,owners in [('X',Z[:a]),('Y',Z[a:])]:
        cheapest=min(sum(price(t,e) for e in p) for p in Z)
        for p in owners:
            total=sum(price(t,e) for e in p)
            for e in p:
                assert total-price(t,e)<=cheapest,(a,b,r,Z,t,e)

def segments(a,b):
    check(a,b,witness(a,b,2),1)
    check(a,b,witness(a,b,2),2)
    count=1
    for k in list(range(2,a))+list(range(a+1,2*a+1)):
        # Every fixed allocation has affine comparison differences in r.
        Z=witness(a,b,Q(2*k+1,2))
        check(a,b,Z,k)
        check(a,b,Z,k+1)
        count+=1
    Z=witness(a,b,2*a+1)
    check(a,b,Z,2*a+1)
    check(a,b,Z,1,slope=True)
    for k in list(range(2,a+1))+list(range(a+1,2*a+2)):
        check(a,b,witness(a,b,k),k)
    return count+1

# The following independent decider works on the whole OPEN interval.
# Cost lines are pairs (intercept,slope).
def cut(lo,hi,C,D):
    # C<=D. Boundaries at a and a+1 are excluded in keep().
    e=D[0]-C[0]
    s=C[1]-D[1]
    if s==0:return (lo,hi) if e>=0 else (1,0)
    if s>0: return lo,min(hi,Q(e,s))
    return max(lo,Q(e,s)),hi

def line(t,p,trim=False):
    u=p[t]
    v=sum(p)-u
    if trim:
        if u:u-=1
        elif v:v-=1
    return u,v

def subtract(v,w):return tuple(i-j for i,j in zip(v,w))

def forbidden(a,b):
    T=(a+b-2,2*a+1,b+1)
    def keep(l,h):return l<=h and l<a+1 and h>a
    def enumerate_groups(t,rem,g,lim,Z,l,h):
        if g==0:
            if not any(rem):yield Z,l,h
            return
        if sum(rem)<g:return
        choices = [rem] if g==1 else product(*(range(v+1) for v in rem))
        for w in choices:
            if not any(w) or w>lim or g*w[0]<rem[0]: continue
            rest=subtract(rem,w)
            low,high=l,h
            # Compare with the mean cost of the remaining same-type bundles.
            trim=line(t,w,True)
            low,high=cut(low,high,tuple((g-1)*v for v in trim),line(t,rest))
            if not keep(low,high):continue
            # Every new owner/rival comparison in BOTH directions.
            for s,u in Z:
                low,high=cut(low,high,trim,line(t,u))
                low,high=cut(low,high,line(s,u,True),line(s,w))
                if not keep(low,high):break
            if keep(low,high):
                yield from enumerate_groups(t,rest,g-1,w,Z+[(t,w)],low,high)
    # Use all aggregate splits allowed by the PO lemma. Assign the
    # monochromatic type first in the two nonseparated forms.
    splits=[(1,(i,T[1],0),a,b) for i in range(T[0]+1)]
    splits.extend((1,(0,j,0),a,b) for j in range(T[1]))
    splits.extend((2,(0,0,k),b,a) for k in range(T[2]))
    for t,v,g,f in splits:
        for Z,l,h in enumerate_groups(t,v,g,v,[],a,a+1):
            rest=subtract(T,v)
            for W,ll,hh in enumerate_groups(3-t,rest,f,rest,Z,l,h):
                raise AssertionError(('counterexample',a,b,ll,hh,W))
    return len(splits)

if __name__=='__main__':
    logs=dict()
    for k,fn,upper in [('gap',forbidden,10),('positive',segments,32)]:
        logs[k]=dict(a_max=upper,groups=0,checks=0)
        for a in range(4,upper+1):
            for b in range(2,a-1):
                logs[k]['checks']+=fn(a,b)
                logs[k]['groups']+=1
    logs.update(failures=0, units='gap checks count all PO group splits, positive checks count closed segments including the tail. Integer dispatches checked separately.')
    print(json.dumps(logs,indent=2))

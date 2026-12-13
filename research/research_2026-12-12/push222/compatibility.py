"""Universal two-type EFX + fractional PO for positive bi-valued costs.

classify(a,b,u,v) returns (all_inventories_compatible, counterexample_or_None).
Prices on H,X,Y,D are (u,1,u,1) for A and (v,v,1,1) for B. Counterexamples
use this order and the input type labels. Use int, str or Fraction for ratios.
For an individual inventory see ../decide.py instead.
"""
from fractions import Fraction
from math import ceil
from pathlib import Path
import importlib.util
import json

source=Path(__file__).resolve().parent.parent/'criterion.py'
spec=importlib.util.spec_from_file_location('distinct',source)
distinct=importlib.util.module_from_spec(spec)
spec.loader.exec_module(distinct)

def band_fails(a,b,t):
    """Common ratio in (t-1,t), a>=b>=2 and 4<=t<=a+1."""
    return t*(t-3)+1 > a*(t-2-(t-3)//b)

def threshold(a,b):
    """End of the initial universal common-ratio interval. None means no upper bound."""
    if type(a)!=int or type(b)!=int or min(a,b)<1:raise ValueError('positive sizes required')
    a,b=max(a,b),min(a,b)
    if b==1:return None
    lower,upper=4,a+2
    while lower<upper:
        t=(lower+upper)//2
        if band_fails(a,b,t):upper=t
        else:lower=t+1
    return lower-1

def classify(a,b,u,v):
    u,v=Fraction(u),Fraction(v)
    if type(a)!=int or type(b)!=int or min(a,b)<1 or min(u,v)<1:
        raise ValueError('positive sizes and ratios at least one required')
    if u!=v:return distinct.classify(a,b,u,v)
    if a<b:
        ok,counter=classify(b,a,u,v)
        if ok:return True,None
        h,x,y,d=counter
        return False,(h,y,x,d)
    if b==1:return True,None
    if u>a+1:return False,(a+b-1,a+1,b+1,0)
    t=ceil(u)
    if u==t or t<4 or not band_fails(a,b,t):return True,None
    return False,(b+t-3,(a-t+3)*t-1,b+1,0)

def test():
    if not __debug__:raise RuntimeError('assertions required')
    counts=dict(splits=0,common=0,distinct=0,failed_bands=0)
    def check(a,b,r,want):
        ok,c=classify(a,b,r,r)
        assert ok==(want is None) and c==want
        assert classify(b,a,r,r)==(ok, None if ok else (c[0],c[2],c[1],c[3]))
        counts['common']+=2
    for a in range(1,61):
        for b in range(1,a+1):
            counts['splits']+=1
            first=None if b==1 else a+1
            check(a,b,Fraction(2*a+3,2), None if b==1 else (a+b-1,a+1,b+1,0))
            for t in range(1,a+2):
                check(a,b,t,None)
                if t<2:continue
                want=None
                if b>1 and t>=4:
                    h,x=b+t-3,(a-t+3)*t-1
                    if h>=b*(x//a):
                        want=(h,x,b+1,0)
                        first=min(first,t-1)
                        counts['failed_bands']+=1
                for eps in [Fraction(1,10001),Fraction(1,2),Fraction(10000,10001)]:
                    check(a,b,t-eps,want)
            assert threshold(a,b)==threshold(b,a)==first
            for u,v in [(4,'7/2'),('9/5','19/10'),('7/2','10/3'),(1,3),(7,6)]:
                for i,j in ((a,b),(b,a)):
                    assert classify(i,j,u,v)==distinct.classify(i,j,u,v)
                    counts['distinct']+=1
    assert classify(5,2,'9/2','9/2')==(False,(4,14,3,0))
    assert threshold(20,2)==12
    print(json.dumps(counts,indent=2))
if __name__=='__main__':test()

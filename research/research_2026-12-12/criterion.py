"""Proposed universal test for fixed populations and two DISTINCT rational ratios."""
from fractions import Fraction as F
from math import ceil
def classify(a,b,u,v):
    """Return (compatible, obstruction) with obstruction in H,X,Y,D order of the input labels."""
    u,v=F(u),F(v)
    if not (isinstance(a,int) and isinstance(b,int) and min(a,b)>0 and min(u,v)>=1 and u!=v):
        raise ValueError('Use positive integer sizes and distinct ratios at least one')
    if u<v:
        yes,ex=classify(b,a,v,u)
        if ex is None:return yes,None
        h,x,y,d=ex
        return yes,(h,y,x,d)
    if v<=2:
        j=ceil(1/(u-1))
        if 1+F(1,j)>=v:return True,None
        return False,(b*j+1,0,0,a*(j+2)-1)
    t=ceil(v)
    if u<t:return False,(b+1,0,0,a*t-1)
    if a<t-1:return False,(a+b-1,0,1,a+1)
    if b==1 or b>=t-1:return True,None
    if u>a+1:return False,(a+b-1,0,b+1,a+1)
    k=int(u)
    if u!=k:return False,(k+b-2,0,b+1,a+(a-k+1)*k+1)
    p=ceil(1/(u-v))-1
    if b<=p or a<(p+1)*k-b-2:
        # Use the first violating K to keep the example small.
        K=min(b,(a+b+2)//k)
        assert 1<=K<=p
        return False,(b*K+K-1,0,b+1,a*k*K+a+1-k*K)
    return True,None
if __name__=='__main__':
    import json
    cases=0
    for u,v,a,b,want in [('19/10','9/5',1,1,False),('8/5','7/5',3,2,True),
              (4,'31/10',3,2,False),(4,'31/10',4,2,True),(4,'7/2',4,2,True),
              (4,'351/100',4,2,False),(5,'23/5',9,3,False),(5,'23/5',10,3,True),
              (5,'23/5',40,2,False),(100,2,1,2,True),(4,3,1,3,False),
              (3,'5/2',2,1,True),('9/2','31/10',5,2,False)]:
        yes,ex=classify(a,b,u,v)
        assert yes==want and (ex is None)==want
        assert classify(b,a,v,u)==(yes,None if yes else (ex[0],ex[2],ex[1],ex[3]))
        cases+=2
    print(json.dumps(dict(oriented_checks=cases)))

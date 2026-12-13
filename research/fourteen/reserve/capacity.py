"""Greatest fixed additional counts for normalized independent intervals [0, ceiling]."""
from fractions import Fraction

def schedule(piles, ceilings):
    """Piles are lists of masks, indexed by owner. Output zero-based future owners."""
    n=len(piles)
    if n<2 or len(ceilings)!=n:raise ValueError("one ceiling per agent and n>=2 required")
    if any(not isinstance(x,int) or x<0 or x>=1<<n for pile in piles for x in pile):
        raise ValueError("invalid cheap mask")
    upper=list(map(Fraction,ceilings))
    if any(t<0 or t>1 for t in upper):raise ValueError("ceiling outside [0,1]")
    a=list(map(len,piles))
    A=[]
    for i in range(n):
        hi=[sum((x&(1<<i))==0 for x in pile) for pile in piles]
        A.append([v-hi[i]+int(hi[i]==a[i]) for v in hi])
    def bound(i,j,count):
        s,t=upper[i].as_integer_ratio()
        return ((t-s)*A[i][j]+s*(a[j]+count-a[i]+1))//t
    pairs=[(i,j) for i in range(n) for j in range(n) if i!=j]
    if any(A[i][j]<0 or bound(i,j,0)<0 for i,j in pairs):
        raise ValueError("starting allocation fails EFX at an endpoint")
    k=[min(A[i][j] for j in range(n) if j!=i) for i in range(n)]
    while True:
        change=False
        for i,j in pairs:
            cap=bound(i,j,k[j])
            if cap<k[i]:
                k[i]=cap
                change=True
        if not change:break
    order=[]
    while any(k):
        j=max((i for i in range(n) if k[i]),key=lambda i:a[i]+k[i])
        k[j]-=1
        order.append(j)
    return tuple(reversed(order))


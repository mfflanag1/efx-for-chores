"""Decide a parametric EFX family by finite automata. Intended for tiny inputs.
All columns except X are explicitly listed. The number of X's is unrestricted.
No solver dependency. No finite sampling of ratios or of the multiplicity.
"""
from fractions import Fraction as F
from collections import deque
from itertools import product
from math import floor

def cells(t):
    """One exact representative per cell including point cells.
    False means bounded price. True means add any integer R>=0 to the displayed ratio.
    """
    def points(L,U,tail):
        points={F(L),F(U)}
        for d in range(1,t+1):
            points.update(F(i,d) for i in range(L*d+1,U*d))
            if not tail:
                points.update(F(d,i) for i in range(1,d+1) if L*i<d<U*i)
        order=sorted(points)
        for u,v in zip(order,order[1:]):
            yield u
            yield (u+v)/2
        if not tail: yield F(U)
    for r in points(2,t+2,False):yield False,r
    for f in points(0,1,True):yield True,F(t+2)+f

def systems(n,X,E,tail,r):
    """Project all literal removals into c_ij + k_ij R >= z_i - z_j.
    Add the one deletion of X only on a positive count.
    """
    for assign in product(range(n),repeat=len(E)):
        for support in range(1<<n):
            terms=[]
            for i in range(n):
                low=bool(X>>i&1)
                h=[0]*n; l=[0]*n
                for j,x in zip(assign,E):
                    (l if x>>i&1 else h)[j]+=1
                if not (l[i]+h[i] or support>>i&1):continue
                # Deleting a cheapest item gives the strongest inequality throughout r>=2.
                cheap=l[i]>0 or (low and bool(support>>i&1))
                for j in range(n):
                    if j==i:continue
                    a=l[j]-l[i]+int(cheap)
                    b=h[j]-h[i]+int(not cheap)
                    c,k=(floor(a+b*r),b if tail else 0) if low else (floor(b+a/r),0)
                    terms.append((i,j,c,k))
            yield support,tuple(terms)

def automaton(n,X,E,tail,r):
    # Nondeterministically guess the assignment, support, and low-to-high bits of all z_i.
    # Equality sum(z_i)=z implies every guessed count fits in the input word.
    choices=[[tuple(int(mask>>i&1) for i in range(n)) for mask in range(1<<n) if not(mask&~su)]
             for su in range(1<<n)]
    init=frozenset((su,su,0,ts) for su,ts in systems(n,X,E,tail,r))
    def step(state,paid,ratio):
        nxt=set()
        for allowed,needed,carry,terms in state:
            for bits in choices[allowed]:
                v=carry+sum(bits)-paid
                if v%2:continue
                debt=needed
                for i,x in enumerate(bits):
                    if x:debt &= ~(1<<i)
                T=tuple((i,j,(c+k*ratio-bits[i]+bits[j])//2,k) for i,j,c,k in terms)
                nxt.add((allowed,debt,v//2,T))
        return frozenset(nxt)
    def accept(state):
        return any(not need and not diff and all(c>=0 for i,j,c,k in terms)
                   for _,need,diff,terms in state)
    return init,step,accept

def search(n,X,E,tail,r):
    start,step,accept=automaton(n,X,E,tail,r)
    todo=deque([(start,0,0,1)]); seen={start}
    while todo:
        state,z,R,weight=todo.popleft()
        if not accept(state):return (z,r+R),len(seen)
        for p in range(2):
            for q in range(2 if tail else 1):
                child=step(state,p,q)
                if child not in seen:
                    seen.add(child)
                    todo.append((child,z+p*weight,R+q*weight,weight*2))
    return None,len(seen)

def decide(n,X,E):
    if n<2 or any(x<0 or x>=1<<n for x in [X,*E]):raise ValueError("bad masks")
    ct=states=0
    for tail,r in cells(len(E)):
        fail,k=search(n,X,E,tail,r)
        ct+=1; states+=k
        if fail is not None:return fail,ct,states
    return None,ct,states

def fixed_population(n):
    """Mathematical outer loop. Astronomical even at very small populations."""
    from construct import cutoff
    from itertools import combinations_with_replacement
    if n<1:raise ValueError("positive n required")
    if n==1:return None
    p=(1<<n)-1
    for X in range(p):
        others=[a for a in range(p) if a!=X]
        for size in range((p-1)*(cutoff(n)-1)+1):
            for E in combinations_with_replacement(others,size):
                fail,_,_=decide(n,X,E)
                if fail is not None:return X,E,fail
    return None

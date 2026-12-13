"""Standalone certificate verifier. Only the two text tables and Python 3.10+ are needed."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from pathlib import Path
from functools import reduce
from operator import or_
import json

ROOT = Path(__file__).resolve().parent
M = (0,1,2,3,4,5,6,8,9,10,12,14)
def require(test, data):
    if not test:
        raise ValueError(data)

def union(s):
    return reduce(or_, s, 0)

def minimal(alphabet):
    return [t for n in range(len(alphabet)+1) for t in combinations(alphabet,n)
            if all(union(set(t)-{j}) != union(t) for j in t)]

def certify(words, f, ends, direct):
    # An edge must survive both endpoints of the same interval.
    neighbors = []
    for i in ((1,1,2,4,8) if direct else (1,1,2,4)):
        keep = set(range(5))
        for p,q in ends:
            price = lambda j: q if i & j else p
            totals = [sum(map(price,w)) for w in words]
            for j,w in enumerate(words):
                deletion = q if (f & i or any(i & k for k in w)) else p
                if totals[j] - deletion > min(totals):
                    keep.discard(j)
        neighbors.append(keep)
    if direct:
        return all(i in ns for i,ns in enumerate(neighbors))
    # Hall's inequalities with one spare neighbor for each nonempty subset.
    return all(len(set().union(*s))>k for k in range(1,5)
               for s in combinations(neighbors,k))

def expand(keys, direct):
    alphabet = M if direct else tuple(range(7))
    table = defaultdict(set)
    for (x,f),parts in keys.items():
        right = Fraction(2)
        for a,b in sorted(parts, key=lambda ab:ab[0]):
            require(right is None or a <= right, ('interval gap', x,f,a,right))
            right = None if b is None or right is None else max(right,b)
        require(right is None, ('missing tail',x,f))
        for perm in permutations((2,4,8) if direct else (2,4)):
            def image(j):
                return (j&1)+sum(k for i,k in enumerate(perm,1) if j & (1<<i))
            y = [0]*len(alphabet)
            for j,v in zip(alphabet,x):
                y[alphabet.index(image(j))] = v
            table[tuple(t%5 for t in y)].add((tuple(y),image(f)))
    return table

def read(direct):
    name = 'direct.txt' if direct else 'projected.txt'
    alphabet = M if direct else tuple(range(7))
    keys = defaultdict(list)
    count = 0
    with (ROOT/name).open() as stream:
        for line in stream:
            count += 1
            fields = line.split()
            require(len(fields)==10,(name,count))
            f,p,q,r,s = map(int,fields[:5])
            require(0<=f<(16 if direct else 8) and q>0 and p>=2*q
                    and s>=0 and r>0 and p*s<q*r, (name,count,'header'))
            words = [tuple(int(k,16) for k in w) for w in fields[5:]]
            items = sum(words,())
            require(set(items)<=set(alphabet),(name,count,'mask'))
            require(certify(words,f,[(p,q),(r,s)],direct),(name,count,'EFX'))
            x=tuple(items.count(j) for j in alphabet)
            keys[x,f].append((Fraction(p,q),Fraction(r,s) if s else None))
    require(keys, name)
    return expand(keys,direct),dict(intervals=count,keys=len(keys),largest_base=max(sum(x) for x,f in keys))

def fits(y,s,table,alphabet):
    d = tuple(v%5 for v in y)
    if len(alphabet)==7 and s==0 and sum(d)<5 and y[1:]==d[1:]:
        return True
    # y is the selected minimum base. Any later rounds have masks within s.
    return any(f&s==s and all(t>=v and (t==v or f&j==j)
                              for t,v,j in zip(y,x,alphabet)) for x,f in table.get(d,()))

def hard_orbits(bad):
    # Enumerate every preimage of a bad projection dropping D. Coordinates
    # are residues. Keep one member per permutation orbit of B,C,D.
    walked = 0
    for h,a,b,ab,c,ac,bc in sorted(bad):
        for d,ad,bd,cd,z in product(range(5),repeat=5):
            walked += 1
            aa,bb,cc,bc0=(a-ad)%5,(b-bd)%5,(c-cd)%5,(bc-z)%5
            if not (bb,ab,cd)<=(cc,ac,bd)<=(d,ad,bc0):
                continue
            hh=(h-d)%5
            if ((hh+cc)%5,(aa+ac)%5,(bb+bc0)%5,ab,(d+cd)%5,ad,(bd+z)%5) not in bad:
                continue
            if ((hh+bb)%5,(aa+ab)%5,(cc+bc0)%5,ac,(d+bd)%5,ad,(cd+z)%5) not in bad:
                continue
            yield hh,aa,bb,ab,cc,ac,bc0,d,ad,bd,cd,z
    require(walked==len(bad)*5**5, 'preimage enumeration')

def verify():
    P,ps = read(False)
    D,ds = read(True)
    seven = tuple(range(7))
    small = minimal(seven[1:])
    large = minimal(M[1:])
    bad=set()
    for d in product(range(5),repeat=7):
        if (d,7) in P.get(d,()):
            continue
        for t in small:
            if not fits(tuple(z+5*(j in t) for j,z in enumerate(d)),union(t),P,seven):
                bad.add(d)
                break
    orbits = viaD = viaP = 0
    for v in hard_orbits(bad):
        orbits += 1
        for t in large:
            F = union(t)
            x = [0]*15
            for i,j in zip(M,v):
                x[i] = j+5*(i in t)
            for b,c,d in [(2,4,8),(2,8,4),(4,8,2)]:
                y = (x[0]+x[d],x[1]+x[1+d],x[b]+x[b+d],x[b+1],
                     x[c]+x[c+d],x[c+1],x[b+c]+x[14])
                s = (F&1)+2*bool(F&b)+4*bool(F&c)
                if fits(y,s,P,seven):
                    viaP+=1
                    break
            else:
                require(fits(tuple(x[i] for i in M),F,D,M), ('uncovered',v,t))
                viaD+=1
    require(viaP+viaD==orbits*len(large), 'count')
    return dict(projected=ps,direct=ds,projected_minimal_families=len(small),
                original_minimal_families=len(large),projected_unresolved=len(bad),
                projection_preimages=len(bad)*5**5,original_residue_orbits=125*125*126*127//6,
                unresolved_orbits=orbits,corner_projection=viaP,corner_direct=viaD,
                uncovered=0)

if __name__=='__main__':
    print(json.dumps(verify(),indent=2,sort_keys=True))

"""Check one case at s=5, j=3 by exact Hall inequalities and odd components."""
from collections import Counter
from itertools import combinations

X = [1,1,2,2,4,8,12,16,20,27,32,39,40,48]
A = set(range(6))
V = 63
FULL = (1 << len(X))-1
N = [sum(1<<z for z,v in enumerate(X) if v>>i&1) for i in range(6)]
U = [0]
for b in N:
    U.extend(x|b for x in U.copy())

def check(value, where):
    if not value:
        raise ValueError(where)

def feasible(marked):
    """Enumerate which remaining owners will take three. One dummy absorbs the spare."""
    count = 0
    m = sum(1<<i for i in marked)
    triples = (4,2,1)[len(marked)]
    for others in combinations(A-set(marked),triples):
        t = sum(1<<i for i in others)
        if all(b.bit_count()+3*(b&m).bit_count()+2*(b&t).bit_count() <= u.bit_count()
               for b,u in enumerate(U)):
            count += 1
    return count

def census():
    """Check all whole-owner deletions and item deletions eligible for maximality."""
    eligible = 0
    counts = [Counter() for _ in range(15)]
    pairs = list(combinations(range(6),2))
    for T in range(64):
        allowed = U[V^T]
        isolated_items = len(X)-allowed.bit_count()
        D = allowed
        while True:
            eligible += 1
            rest = V^T
            odd = isolated_items
            comp = [-1]*6
            mu = [-1]*6
            while rest:
                a = rest&-rest
                while True:
                    items = U[a]&~D
                    b = a | sum(1<<i for i in range(6) if rest>>i&1 and N[i]&items)
                    if a == b:
                        break
                    a = b
                rest ^= a
                p = (items.bit_count()-a.bit_count())%2
                odd += p
                for i in range(6):
                    if a>>i&1:
                        comp[i] = a
                        mu[i] = 3 if not items else 1-2*p
            k = odd-3*T.bit_count()-D.bit_count()
            if k >= -4:
                for c,(i,j) in zip(counts,pairs):
                    eta = 0 if comp[i]==comp[j]!=-1 else mu[i]+mu[j]
                    if k+eta >= 2:
                        c[k+eta,eta] += 1
            if not D:
                break
            D = (D-1)&allowed
    check(all(counts) and all(eta in (4,6) for c in counts for _,eta in c),'odd count')
    print('eligible whole-owner and item deletions',eligible)
    print('all positive deficiencies and parity corrections',sorted(sum(counts,Counter()).items()))
    print('maxima per mark pair', [max(key[0] for key in c) for c in counts])

def verify():
    piles = [[9,0,13],[3,2,10],[4,6,16],[5,1,12],[7,8,15],[11,14]]
    check(sorted(z for row in piles for z in row)==list(range(17)),'partition')
    checks = 0
    for r,u in [(1,1),(2,1),(1,0)]:
        for i,P in enumerate(piles):
            costs = [u if m>>i&1 else r for m in X+[0]*3]
            for z in P:
                left = sum(costs[k] for k in P if k!=z)
                for a,Q in enumerate(piles):
                    if i!=a:
                        check(left<=min(2*r,sum(costs[k] for k in Q)),'pile')
                        checks += 1
    print('exact comparisons at 1 and 2 and on the final ray',checks)

if __name__=='__main__':
    check(min(u.bit_count()-a.bit_count() for a,u in enumerate(U) if a)==3,'surplus')
    for a in range(64):
        k = a.bit_count()
        inside = len(X)-U[V^a].bit_count()
        check(inside<=3*k and (k!=1 or inside<=2) and (k!=2 or inside<=5),'cap')
    counts = [[feasible(w) for w in combinations(range(6),size)] for size in range(3)]
    check(all(counts[0]+counts[1]) and not any(counts[2]),'Hall')
    print('viable triple sets for zero, one or two marks',counts)
    census()
    verify()
    print('PASS')

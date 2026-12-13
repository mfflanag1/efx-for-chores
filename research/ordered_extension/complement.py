"""Six-agent complementary groups. Find balanced reserve sizes at low costs 0 and 1/2."""
from construct import subsidy, verify, require
from itertools import product
from collections import Counter
from random import Random
BUDGET={1:(6,15),2:(11,11),3:(8,8)}
def determine(a,s,z):
    b=6-a; p,q=BUDGET[a]
    left,right=range(a),range(a,6)
    def balance(group,total,base):
        # Assign larger targets where the minimum legal increment is largest.
        U,r=divmod(total,len(group))
        for j,i in enumerate(sorted(group,key=lambda i: z[i]-2*s[i], reverse=True)):
            base[i]=U+int(j<r)
    for u,v in product(range(3),repeat=2):
        if u<max(s[:a]) or v<max(s[a:]):continue
        D=[0]*6
        A=p-b*v+sum(s[a:])+a*u-sum(s[:a])+sum(z[:a])
        balance(left,A,D);balance(right,p+q+sum(z)-A,D)
        x=[];y=[]
        for i in range(6):
            if i<a:
                y.append(u-s[i]);x.append(D[i]-z[i]-y[-1])
            else:
                x.append(v-s[i]);y.append(D[i]-z[i]-x[-1])
        if min(x+y)<0: continue
        if all(D[i]>=max(0,u+v+z[i]-2*s[i],(max(D)+z[i]+u+v-2*s[i])//2)
               for i in range(6)):
            return x,y
    raise ValueError('no correction')

def check(a,s,z,x,y):
    p,q=BUDGET[a]
    require(min(x+y)>=0 and sum(x)==p and sum(y)==q,'stock error')
    sizes=[x[i]+y[i]+z[i] for i in range(6)]
    for i in range(6):
        h=y if i<a else x
        for j in range(6):
            d=s[i]-s[j]+h[i]-h[j]
            require(d<=0 and d+sizes[i]-sizes[j]<=1,'cross-price test')

def allocate(masks,X):
    require(0<X<63 and all(0<=m<64 for m in masks),'labels')
    if X.bit_count()>3:X^=63
    a=X.bit_count()
    p,q=BUDGET[a]
    agents=sorted(range(6),key=lambda i:-(X>>i&1))
    I=[e for e,m in enumerate(masks) if m==X][:p]
    J=[e for e,m in enumerate(masks) if m==63-X][:q]
    require(len(I)==p and len(J)==q,'stock')
    rest=sorted(set(range(len(masks)))-set(I)-set(J))
    P,S=subsidy(masks,rest,range(6))
    s=[S[i] for i in agents];z=[len(P[i])-len(rest)//6 for i in agents]
    x,y=determine(a,s,z)
    check(a,s,z,x,y)
    for i,m,n in zip(agents,x,y):
        P[i].extend(I.pop() for _ in range(m))
        P[i].extend(J.pop() for _ in range(n))
    return verify(masks,[P[i] for i in range(6)],False)

if __name__=='__main__':
    rng=Random(20261212);trials=0
    for a in (1,2,3):
        tests=0
        for s in product((0,1),repeat=6):
            for z in product((0,1),repeat=6):
                if sum(z)==6:continue
                x,y=determine(a,s,z)
                check(a,s,z,x,y);tests+=1
        print(a,6-a,'stock',BUDGET[a],'vector pairs',tests)
    for X in range(1,63):
        for k in range(18):
            m=[X]*17+[63-X]*17+[rng.randrange(64) for _ in range(k)]
            rng.shuffle(m)
            P=allocate(m,X);trials+=1
            for i,pile in enumerate(P):
                for low in (0,1):
                    c=lambda e:low if m[e]&(1<<i) else 2
                    costs=[sum(map(c,z)) for z in P]
                    require(all(costs[i]-c(e)<=min(costs) for e in pile),'deletion')
    print('Labelled calls',trials)
    print('PASS')

"""Optional search for witnesses. The replay checks the masks directly and needs no Z3."""
from z3 import *
from itertools import combinations
import sys
n=int(sys.argv[1])
want=int(sys.argv[2])
s=5
V=(1<<n)-1
m=n+8
# owner zero has five, 1 and 2 have triples, the others have one.
starts=[[0,1,2,3,4],[5,6,7],[8,9,10]]+[[i+8] for i in range(3,n)]
q=Solver()
q.set(timeout=40000)
x=[BitVec('m'+str(i),n) for i in range(m)]
for i,row in enumerate(starts):
 for z in row:q.add(x[z]&(1<<i)!=0)
for i in range(n):
 q.add(AtMost(*(v==1<<i for v in x),2))
for i in range(3,n):
 for row in starts[1:3]:
  q.add(AtMost(*(x[z]&(1<<i)!=0 for z in row),1))
if want:
 for z in starts[1]:q.add(x[z]&1!=0)
else:
 for row in starts[1:3]:
  q.add(Or([x[z]&1==0 for z in row]))
N=[Sum([If(v&b!=0,1,0) for v in x]) for b in range(V+1)]
for b in range(1,V+1):
 q.add(N[b]>=b.bit_count()+3)
 if b!=V:q.add(N[b]+N[V^b]>m)
for i in range(1,n):
 for z in set(range(1,n))-{i}:
  q.add(Or([N[b]<b.bit_count()+3*(b&1)+3*((b>>i)&1)+2*((b>>z)&1)
             for b in range(1,V)]))
p=q.check()
print(p,flush=True)
if p==sat:
 print([q.model()[v].as_long() for v in x])

from sing import *
from scipy.optimize import milp,LinearConstraint,Bounds
from collections import Counter
import math
C=Counter()
def roundable(L,sv,Ns=(2,3,4)):
    out=[]
    for N in Ns:
        A=[];ub=[];lb=[]
        for (t,S,q),s in zip(L.I,sv):
            c=math.ceil(s); row=[S>>j&1 for j in range(L.n)]
            if t=='x': A.append(row); lb.append(0); ub.append(c)
            else: A.append(row); lb.append(N*q-c); ub.append(N*q)
        A.append([1]*L.n); lb.append(L.r*N); ub.append(L.r*N)
        z=milp(np.zeros(L.n),constraints=LinearConstraint(np.array(A),lb,ub),integrality=np.ones(L.n),bounds=Bounds(0,N))
        if z.success: out.append((N,[int(round(v)) for v in z.x]))
    return out
rng=random.Random(5)
for i,l in enumerate(open('hard144.txt')):
    n,A,B=read(l.split(' p ')[0]); 
    for rep in range(4):
        L=Sing(n,A,B,tmo=20000,seed=rep)
        if rep: # random extra halfspace to vary the blocked point
            c=[rng.randint(-3,3) for _ in range(n)]; L.S.add(z3.Sum([a*b for a,b in zip(c,L.w)])>=F(rng.randint(-2,2),1))
        r=L.run(maxit=300,rng=rng)
        if r[0]!='FAIL': C['noblocked']+=1; continue
        w=[F(x) for x in r[1][0]]; k=F(r[1][1]); sv=[(sum(w[j] for j in range(n) if S>>j&1) if t=='x' else q*k-sum(w[j] for j in range(n) if S>>j&1)) for t,S,q in L.I]
        o=roundable(L,sv); C[tuple(N for N,_ in o)]+=1
        if not o: print('NOT ROUNDABLE',i,[str(x) for x in w],k,flush=True)
print(C)

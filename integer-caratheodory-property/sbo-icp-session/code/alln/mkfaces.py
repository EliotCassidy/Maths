# faces of dimension 3..6 of the hard SBO pairs in a cotree chart. output lines: name D nV masks  (exact integers)
import sys,random
from fractions import Fraction as F
H='/Users/cassidy/Documents/Maths/sbo-icp-session/code/peel2/hard144.txt'
random.seed(int(sys.argv[1])); per=int(sys.argv[2])
def rankfun(n,Bs):
    r=[0]*(1<<n)
    for A in range(1<<n): r[A]=max(bin(A&b).count('1') for b in Bs)
    return r
def indep_rows(rows):
    M=[]; idx=[]
    for k,r in enumerate(rows):
        r=list(map(F,r))
        for p,q in M:
            if r[p]: f=r[p]; r=[x-f*y for x,y in zip(r,q)]
        p=next((i for i,x in enumerate(r) if x),None)
        if p is None: continue
        f=r[p]; r=[x/f for x in r]; M.append((p,r)); idx.append(k)
    return idx
seen=set(); out=0
for ln,l in enumerate(open(H)):
    t=l.split(); n=int(t[0]); a=int(t[1]); M1=list(map(int,t[2:2+a])); b=int(t[2+a]); M2=list(map(int,t[3+a:3+a+b])); r1=rankfun(n,M1); r2=rankfun(n,M2); CB=sorted(set(M1)&set(M2))
    got=0
    for tr in range(400):
        if got>=per: break
        k=random.randint(4,8); S=random.sample(CB,min(k,len(CB))); fc=CB
        for r in (r1,r2):
            T=[A for A in range(1<<n) if all(bin(A&x).count('1')==r[A] for x in S)]
            fc=[x for x in fc if all(bin(A&x).count('1')==r[A] for A in T)]
        vec=[[x>>i&1 for i in range(n)] for x in fc]; diff=[[p-q for p,q in zip(v,vec[0])] for v in vec[1:]]
        J=indep_rows([list(c) for c in zip(*diff)]) if diff else []; D=len(J)
        if D<4 or D>6 or len(fc)<D+2: continue
        P=tuple(sorted(sum(v[j]<<i for i,j in enumerate(J)) for v in vec)); 
        if len(set(P))!=len(P): print('CHART NOT INJECTIVE'); sys.exit(1)
        if (ln,P) in seen or len(P)>34: continue
        seen.add((ln,P)); got+=1; print('h%d'%ln,D,len(P),*P)
print('C10P',5,10,0,4,7,9,10,15,18,19,21,25)
print('K4',3,4,0,3,5,6)

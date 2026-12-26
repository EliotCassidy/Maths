"""Theorem N (averaging): if no single base is feasible at level m then the number c of critical inequalities exceeds k=1/m.  Counts c at exact blocked points; also checks denominators N<=4 (Theorem I4):
every integral w in NQ, N<=4, w/N not a vertex, has a base v with w-v in (N-1)Q and an inequality g(v)=g(w)=1."""
from sing import *
import random
rng=random.Random(2); mn=None; tot=0
for l in list(open('hard144.txt'))+[open(f).readline() for f in ('p7.in','k4.in')]:
    n,A,B=read(l.split(' p ')[0]); L=Sing(n,A,B,tmo=20000); r=L.run(maxit=300)
    if r[0]!='FAIL': print('not blocked',r[0]); continue
    w=[F(x) for x in r[1][0]]; k=F(r[1][1]); sv=[(sum(w[j] for j in range(n) if S>>j&1) if t=='x' else q*k-sum(w[j] for j in range(n) if S>>j&1)) for t,S,q in L.I]
    c=sum(1 for i,s in enumerate(sv) if s<L.H[:,i].max()); tot+=1; x=(float(c/k),c,float(k),n); mn=min(mn or x,x)
    if c<=k: print('VIOLATION',l)
print('blocked points',tot,'smallest c/k',mn)
def i4(n,A,B,trials):
    Q,r,I,H=system(n,A,B); bad=done=0
    for _ in range(trials):
        N=rng.randint(2,4); idx=[rng.randrange(len(Q)) for _ in range(N)]; w=[sum(Q[i]>>e&1 for i in idx) for e in range(n)]
        if N==4 and rng.random()<.5: w=[2*(Q[idx[0]]>>e&1)+2*(Q[idx[1]]>>e&1) for e in range(n)]; N=4
        s=np.array([(sum(w[j] for j in range(n) if S>>j&1) if t=='x' else q*N-sum(w[j] for j in range(n) if S>>j&1)) for t,S,q in I])
        if all(x in (0,N) for x in w): continue
        if all(x%2==0 for x in w) and N==4: s=s//2      # p=(w/2)/2
        done+=1; ok=((H<=s).all(1)&((H==1)&(s==1)).any(1)).any(); bad+=not ok
    return done,bad
for f in ('p7.in','t8.in','u87.txt','u990.txt'): print(f,'I4: integral points tested, failures',i4(*read(open(f).readline()),1500))
n,A,B=read(open('k4.in').readline()); Q,r,I,H=system(n,A,B); s=np.array([(1 if t=='x' else 2*q-pc(S)) for t,S,q in I]); print('control M(K4) x pairs, w=1, N=2: Rule 1 base exists:',bool((H<=s).all(1).any()))

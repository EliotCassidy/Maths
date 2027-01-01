# Exact refutation of Conjecture S at the same pair, about half a minute (pure Python, own search). Signed form: a set S of the 14 elements
# {e, e'} and its complement impose the same condition, so sets avoid the last element. Pairwise compatible = laminar.
import sys
sys.setrecursionlimit(10000)
from refute import matroid,strong as sbo,N1,N2,R
n,r,D=7,3,7;X=[3]*7;A=set(R)-set(N1);Bm=set(R)-set(N2)
dual={127^b for b in Bm};direct={a|(d<<7) for a in A for d in dual}   # bases of M = A + B*
print("A",matroid(A),sbo(A),"B* ",matroid(dual),sbo(dual),"bases of M",len(direct),"rank",{bin(b).count('1') for b in direct})
y=X+[D-t for t in X]; trans=[t|((127^t)<<7) for t in range(128)]
good=[t for t in trans if t in direct];bad=[t for t in trans if t not in direct];print("good",len(good),"bad",len(bad))
fam=[];
for S in range(1,1<<13):
    v=sum(y[i] for i in range(14) if S>>i&1);k=0
    for i,b in enumerate(bad):
        if abs(D*bin(b&S).count('1')-v)>=D: k|=1<<i
    if k: fam.append((S,k))
fam.sort(key=lambda q:(-bin(q[1]).count('1'),q[0]))     # index order = decreasing kill size
m=len(fam);S=[q[0] for q in fam];K=[q[1] for q in fam];by=[sum(1<<i for i in range(m) if K[i]>>b&1) for b in range(len(bad))]
comp=[0]*m
for i in range(m):
    c=0;a=S[i]
    for j in range(m):
        z=a&S[j]
        if z==0 or z==a or z==S[j]: c|=1<<j
    comp[i]=c
nodes=0
def search(rem,al):
    global nodes;nodes+=1
    if not rem: return True
    best=None;q=rem
    while q:
        l=q&-q;q^=l;c=al&by[l.bit_length()-1]
        if not c: return False
        k=c.bit_count()
        if best is None or k<best[0]: best=(k,c)
        if k==1: break
    c=best[1]
    while c:
        l=c&-c;c^=l;i=l.bit_length()-1
        if search(rem&~K[i],al&comp[i]): return True
        al&=~l
    return False
print("splits",m,"one laminar family suffices:",search((1<<len(bad))-1,(1<<m)-1),"nodes",nodes)

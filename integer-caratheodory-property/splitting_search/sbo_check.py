"""Exact strong base orderability test of every matroid in a list file (rank, n given)."""
import sys,itertools as I
f,n,rho=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
T=[x for x in range(1<<n) if bin(x).count('1')==rho]
def sbo(Bs):
    S=set(Bs)
    for b1,b2 in I.permutations(Bs,2):
        X=[i for i in range(n) if b1>>i&1 and not b2>>i&1]; Y=[i for i in range(n) if b2>>i&1 and not b1>>i&1]
        if len(X)<2: continue
        if not any(all(b1^sum((1<<X[j])|(1<<p[j]) for j in range(len(X)) if m>>j&1) in S for m in range(1<<len(X))) for p in I.permutations(Y)): return False
    return True
L=[[T[i] for i,c in enumerate(l.strip()) if c=='1'] for l in open(f) if l.strip()]
print(f,'matroids',len(L),'SBO',sum(sbo(B) for B in L))

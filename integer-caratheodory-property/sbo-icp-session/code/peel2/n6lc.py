from levf import *
import itertools
def setparts(L):
    if not L: yield []; return
    a,*r=L
    for p in setparts(r):
        yield [[a]]+p
        for i in range(len(p)): yield p[:i]+[[a]+p[i]]+p[i+1:]
def linspaces(c):  # sets of lines (size>=3) on c points pairwise meeting in <=1, not one line = all
    T=[t for s in range(3,c) for t in itertools.combinations(range(c),s)]
    def rec(i,cur):
        yield cur
        for j in range(i,len(T)):
            if all(len(set(T[j])&set(x))<=1 for x in cur): yield from rec(j+1,cur+[T[j]])
    return list(rec(0,[]))
def allm(n):
    LS={c:linspaces(c) for c in range(3,n+1)}
    for p in setparts(list(range(n))):
        if len(p)<3: continue
        for L in LS[len(p)]:
            B=[]
            for t in itertools.combinations(range(len(p)),3):
                if any(set(t)<=set(l) for l in L): continue
                for x in itertools.product(*[p[i] for i in t]): B.append(sum(1<<i for i in x))
            yield tuple(sorted(B))
def reps(ms,n):
    seen=set(); out=[]; PT=[[sum(1<<p[i] for i in range(n) if t>>i&1) for t in range(1<<n)] for p in itertools.permutations(range(n))]
    for m in ms:
        if m in seen: continue
        out.append(m); seen|={tuple(sorted(T[b] for b in m)) for T in PT}
    return out
if __name__=='__main__':
    sys.path.insert(0,'..'); from sbo_strict import is_sbo
    n=int(sys.argv[1]); part,parts=int(sys.argv[2]),int(sys.argv[3]); ms=list(allm(n)); R=reps(ms,n); print('labelled',len(ms),'types',len(R),flush=True)
    sb={}
    from collections import Counter
    C=Counter(); j=0
    for i,A in enumerate(R):
        sa=is_sbo(list(A),n)
        for B in ms:
            j+=1
            if j%parts!=part: continue
            if len(set(A)&set(B))<2: continue
            r=Lev(n,list(A),list(B)).run(maxit=300)[0]; C[(sa,r)]+=1
            if r!='PROVED': print(i,sa,is_sbo(list(B),n),r,n,len(A),*A,len(B),*B,flush=True)
    print(C)

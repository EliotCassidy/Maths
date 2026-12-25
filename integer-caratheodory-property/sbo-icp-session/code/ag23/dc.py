"""all relabellings of a matroid B (n elements) up to Aut(M1): prints 'n k1 M1 k2 sigma(B)' lines, one per Aut(M1)-orbit of labelled copies of B"""
import itertools,sys
def aut(B,n):
    Bs=set(B); r=bin(B[0]).count('1'); non=[v for v in itertools.combinations(range(n),r) if sum(1<<x for x in v) not in Bs]; NS=set(sum(1<<x for x in v) for v in non); G=[]
    # backtracking on nonbases
    by=[[v for v in non if max(v)==i] for i in range(n)]
    deg=[sum(1 for v in non if x in v) for x in range(n)]
    def rec(i,p,used):
        if i==n: G.append(tuple(p)); return
        for y in range(n):
            if used>>y&1 or deg[y]!=deg[i]: continue
            p.append(y)
            if all(sum(1<<p[x] for x in v) in NS for v in by[i]): rec(i+1,p,used|1<<y)
            p.pop()
    rec(0,[],0); return G
def copies(B,n,G):
    """orbits under G of labelled copies of B; copies found by BFS over adjacent transpositions"""
    def im(S,p): 
        r=0; x=0
        while S>>x:
            if S>>x&1: r|=1<<p[x]
            x+=1
        return r
    r=bin(B[0]).count('1'); Bs=set(B); non=frozenset(m for m in (sum(1<<x for x in v) for v in itertools.combinations(range(n),r)) if m not in Bs)
    tr=[]
    for i in range(n-1):
        p=list(range(n)); p[i],p[i+1]=i+1,i; tr.append([im(S,p) for S in range(1<<n)])
    gt=[[im(S,g) for S in range(1<<n)] for g in G]
    seen={non}; st=[non]
    while st:
        a=st.pop()
        for t in tr:
            b=frozenset(t[s] for s in a)
            if b not in seen: seen.add(b); st.append(b)
    tot=len(seen); reps=[]
    while seen:
        a=min(seen,key=lambda s:0) if 0 else next(iter(seen)); reps.append(a)
        for t in gt: seen.discard(frozenset(t[s] for s in a))
    allb=[sum(1<<x for x in v) for v in itertools.combinations(range(n),r)]
    return tot,[[b for b in allb if b not in a] for a in reps]

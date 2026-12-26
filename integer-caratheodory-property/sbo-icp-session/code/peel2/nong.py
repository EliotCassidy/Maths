"""sufficient test for NOT being a gammoid: a simple rank-3 minor of M or M* on q points with sum over lines (|L|-2) > q-3 (Mason alpha argument of peel_REPORT section 1). Gammoids are closed under minors and duality."""
import itertools,sys
pc=lambda x:bin(x).count('1')
def test(n,B):
    full=(1<<n)-1
    for D,name in ((B,'M'),([full^b for b in B],'M*')):
        r=pc(D[0]); 
        for c in itertools.combinations(range(n),r-3):
            C=sum(1<<i for i in c); N=[b^C for b in D if b&C==C]
            if not N: continue
            S=set(N); rest=[e for e in range(n) if not C>>e&1 and any(b>>e&1 for b in N)]
            for q in range(6,len(rest)+1):
                for X in itertools.combinations(rest,q):
                    m=sum(1<<i for i in X); T=[b for b in N if b&~m==0]
                    if not T: continue
                    TS=set(T); dep=[t for t in itertools.combinations(X,3) if sum(1<<i for i in t) not in TS]
                    # simple: every pair is independent
                    if any(not any(b>>x&1 and b>>y&1 for b in T) for x,y in itertools.combinations(X,2)): continue
                    lines=set()
                    for x,y in itertools.combinations(X,2):
                        L=frozenset([x,y]+[z for z in X if z not in (x,y) and sum(1<<i for i in (x,y,z)) not in TS])
                        if len(L)>2: lines.add(L)
                    s=sum(len(L)-2 for L in lines)
                    if s>q-3: return name,'contract',c,'restrict',X,'lines',[tuple(sorted(L)) for L in lines]
    return None
if __name__=='__main__':
    from gam import kind
    for f in sys.argv[1:]:
        a=list(map(int,open(f).read().split())); n=a[0]; print(f,kind(a[2:],n) or 'neither strict gammoid nor transversal','| non-gammoid certificate:',test(n,a[2:]),flush=True)
    U=[b for b in range(128) if pc(b)==3]; print('control U(3,7)',test(7,U)); print('control M(K4)',test(6,[b for b in range(64) if pc(b)==3 and b not in (7,49,42,28)]))

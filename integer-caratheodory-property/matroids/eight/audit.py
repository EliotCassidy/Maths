"""Independent check on random labelled pairs. z3 decides whether some rational target strictly inside all facets has no
base whose removal ends on a slack-one facet. Uses neither the critical-family lists nor cover.cpp. Expected: always unsat."""
import sys,random,time
from multiprocessing import Pool
from z3 import *
sys.argv=sys.argv[:4]; SEC=float(sys.argv[3])
import patterns as P
N,R,T=P.N,P.R,P.T
def one(a):
    x,y,seed=a; rnd=random.Random(seed)
    p=list(range(N)); rnd.shuffle(p); mv=lambda t:sum(1<<p[e] for e in range(N) if t>>e&1)
    yb={mv(t) for t,c in zip(T,y) if c=='1'}; y2=''.join('01'[t in yb] for t in T)
    A,B=P.info(x),P.info(y2); C=[b for b in A[0] if b in yb]
    if not C: return 'skip'
    w=[Real(f'w{i}') for i in range(N)]; k=Real('k'); S=SolverFor('QF_LRA'); S.set('timeout',20000); fs=[(w[i],[b>>i&1 for b in C]) for i in range(N)]
    if any(len(set(d))==1 for _,d in fs): return 'skip'
    for _,r,comp,F in (A,B):
        for c in comp: S.add(Sum([w[i] for i in range(N) if c>>i&1])==r[c]*k)
        for f in F: fs.append((r[f]*k-Sum([w[i] for i in range(N) if f>>i&1]),[r[f]-P.pc(f&b) for b in C]))
    if any(max(d)==0 for _,d in fs): return 'skip'
    S.add([s>0 for s,_ in fs])
    for v in range(len(C)): S.add(Or([And([s<d[v]*o for o,e in fs if e[v]==1]) for s,d in fs if d[v]>1]))
    return str(S.check())
if __name__=='__main__':
    L=[l.split()[1] for l in open(sys.argv[1]) if l[0]=='M']; rnd=random.Random(5); t0=time.time(); h={}
    # half of the sample is biased to matroids with few bases, where failures are likelier
    L.sort(key=lambda s:s.count('1'))
    def gen():
        i=0
        while time.time()-t0<SEC: i+=1; m=len(L) if i%2 else len(L)//3; yield L[rnd.randrange(m)],L[rnd.randrange(m)],i
    with Pool(7) as Q:
        for r in Q.imap_unordered(one,gen()): h[r]=h.get(r,0)+1
    print('audit',h); raise SystemExit('sat' in h)

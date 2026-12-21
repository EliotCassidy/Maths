"""Independent audit. Usage: audit.py SECONDS SEED SBO_LIST_RANK3_7 [TWO_FILE]
TWO_FILE holds the output of grid.cpp on nine elements. A random pair for which one base does not suffice must be listed there."""
import sys,random,itertools as I,time
from z3 import *
secs,seed=float(sys.argv[1]),int(sys.argv[2]); rnd=random.Random(seed); t0=time.time()
T3=[tuple(e for e in range(7) if x>>e&1) for x in range(128) if bin(x).count('1')==3]
L=[[t for t,c in zip(T3,l.strip()) if c=='1'] for l in open(sys.argv[3])]
def matroid(side,q=5):
    """bases of N_i + class; R=0..4, a,b=5,6, c,d=7,8"""
    p=list(range(7)); rnd.shuffle(p); sp=(7,8) if side==0 else (5,6); cl=(5,6) if side==0 else (7,8)
    f=lambda e:p[e] if p[e]<5 else sp[p[e]-5]
    return {frozenset([f(e) for e in b]+[c]) for b in rnd.choice(L) for c in cl}
def rank(B,F): return max(len(b&F) for b in B)
def grid(B,side):
    """positions of the elements of R read from the rank function; -1 loop, 0 on the line of both, else line number"""
    sp=(7,8) if side==0 else (5,6); r=lambda *x:rank(B,frozenset(x)); o=[]
    for z,zz in (sp,sp[::-1]):
        row=[]; reps=[]
        for e in range(5):
            if r(z,e)==1: row.append(-1); continue
            if r(z,zz)==2 and r(z,zz,e)==2: row.append(0); continue
            for i,g in enumerate(reps):
                if r(z,e,g)==2: row.append(i+1); break
            else: reps.append(e); row.append(len(reps))
        o.append(row)
    return o
def pairs(g): return {(r,s,z) for r,s in I.combinations(range(len(g[0])),2) for z in (0,1) if g[z][r]>=0 and g[z][s]>=0 and g[z][r]!=g[z][s]}
def ineqs(g,sp,q):
    R=range(q); F=[(frozenset([r]),0) for r in R if g[0][r]<0 and g[1][r]<0]   # parallel to both, in no common base
    for r in R: F.append((frozenset(s for s in R if (g[0][s],g[1][s])==(g[0][r],g[1][r]) or (g[0][r]<=0 and g[1][r]<=0 and g[0][s]<=0 and g[1][s]<=0)),1))
    for z in (0,1):
        P=frozenset(s for s in R if g[z][s]<0); F.append((P|{sp[z]},1))
        for i in set(g[z]): 
            if i>0: F.append((P|{sp[z]}|{s for s in R if g[z][s]==i},2))
    return list(set(F))
def common(g1,g2,q):
    A,B=pairs(g1),pairs(g2); return [frozenset((r,s,q+2+z,q+y)) for r,s,z in A for y in (0,1) if (r,s,y) in B]
def failing(C,F,n,q,tmo=20000):
    """a target strictly inside all facets, in which no base can be removed down to a new facet"""
    w=[Real(f'w{e}') for e in range(n)]; k=Real('k'); S=Solver(); S.set('timeout',tmo)
    S.add(k==1,Sum(w[:q])==2*k,w[q]+w[q+1]==k,w[q+2]+w[q+3]==k); H=[]
    for e in range(n):
        if len({e in b for b in C})<2: return None
        H.append((w[e],[int(e in b) for b in C]))
    for f,r in F:
        d=[r-len(b&f) for b in C]
        if min(d)<0: raise SystemExit('invalid inequality')
        if max(d)==0: S.add(r*k==Sum([w[e] for e in f])); continue
        H.append((r*k-Sum([w[e] for e in f]),d))
    S.add([h>0 for h,_ in H])
    for j in range(len(C)):
        v=Real(f'v{j}'); S.add([v<=h for h,d in H if d[j]==1]); S.add(Or([h<d[j]*v for h,d in H if d[j]>1]+[BoolVal(False)]))
    return S.check()
def canon(g1,g2,q):
    """normal form under permuting R, exchanging the special elements of a side and renaming lines"""
    def name(row):
        m={}; return tuple(x if x<=0 else m.setdefault(x,len(m)+1) for x in row)
    return min(tuple(min((name([h[z][e] for e in p]),name([h[1-z][e] for e in p])) for z in (0,1)) for h in (g1,g2)) for p in I.permutations(range(q)))
n1=same=0; cnt={}; listed=set()
if len(sys.argv)>4:   # the pairs reported to need two bases must fail
    for l in open(sys.argv[4]):
        g=[[tuple(map(int,x.split(','))) for x in p.split()] for p in l.split('|')[1:]]; g=[[[x[t] for x in p] for t in (0,1)] for p in g]; q=len(g[0][0]); listed.add((q,canon(*g,q)))
        cnt['listed',str(failing(common(*g,q),ineqs(g[0],(q+2,q+3),q)+ineqs(g[1],(q,q+1),q),q+4,q))]=cnt.get(('listed','sat'),0)+1
while time.time()-t0<secs:
    if rnd.random()<.5:   # real matroids on nine elements: same common bases, and the grid inequalities imply all rank inequalities
        A,B=matroid(0),matroid(1); q=5; g=grid(A,0),grid(B,1); C=common(*g,q)
        assert set(C)==A&B; same+=1; F=ineqs(g[0],(7,8),5)+ineqs(g[1],(5,6),5)
        if rnd.random()<.1:
            w=[Real(f'w{e}') for e in range(9)]; S=Solver(); S.add([x>=0 for x in w]); S.add(Sum(w[:5])==2,w[5]+w[6]==1,w[7]+w[8]==1); S.add([Sum([w[e] for e in f])<=r for f,r in F])
            S.add(Or([Sum([w[e] for e in X])>rank(M,frozenset(X)) for M in (A,B) for m in range(1,9) for X in I.combinations(range(9),m)])); assert S.check()==unsat; n1+=1
    else:
        q=rnd.choice((5,6,7)); g=[]
        while len(g)<2:
            z=[rnd.choice(((-1,0),(0,-1),(0,0))) if rnd.random()<.12 else (rnd.randint(1,rnd.choice((2,3,4))),rnd.randint(1,3)) for _ in range(q)]; pt=set(z)
            if any(a[0]>0<d[0] and a[0]!=d[0] and a[1]!=d[1] and a[1]>0<d[1] and (a[0],d[1]) in pt and (d[0],a[1]) in pt for a in pt for d in pt): continue
            g.append([[x[0] for x in z],[x[1] for x in z]])
        C=common(*g,q); F=ineqs(g[0],(q+2,q+3),q)+ineqs(g[1],(q,q+1),q)
        x=failing(C,F,q+4,q) if C else None; key=(q+4,'reducible' if x is None else 'unsat' if x==unsat else 'sat, listed' if x==sat and (q,canon(*g,q)) in listed else 'NOT LISTED '+str((x,g))); cnt[key]=cnt.get(key,0)+1
print('seed',seed,'basis sets agree',same,'inequalities agree',n1,dict(sorted(cnt.items(),key=str)))

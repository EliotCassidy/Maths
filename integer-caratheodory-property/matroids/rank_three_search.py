"""Bounded end-to-end test of the peeling claim in rank_three.md. Requires ortools. NOT part of the proof.

For two given families of critical lines and each minimal bit f it asks CP-SAT for a pair of rank-three matroids without
M(K4), weights and a degree k<=KMAX for which NO single eligible base and NO two-base mixture with an integral tight count
meets all demands. INFEASIBLE means there is none within the bound. The case analysis of the proof is not used.

Usage: rank_three_search.py SECONDS SHAPExSHAPE ...   Shapes: 2ab = two critical lines with a,b classes off their
intersection, 1cn = one critical line with c of n classes, T1 triangle, T2 star, T3 star with transversal. A final n drops
the conclusion (control). Bits: r = omitted class of side one, c = of side two, e = included element.
Environment: KMAX (default 40), MINEL (default 8), SLICE=lo,hi restricts the list of bits, for parallel runs.
"""
import sys, itertools as I
from ortools.sat.python import cp_model
import os
MAXEL=int(os.environ.get('MAXEL','99'))
KMAX=int(os.environ.get('KMAX','40'))
MINEL=int(os.environ.get('MINEL','8'))
K4=[]
_e=list(I.combinations(range(4),2)); _tri=[[_e.index(x) for x in I.combinations(t,2)] for t in I.combinations(range(4),3)]
for perm in I.permutations(range(6)):
    L=frozenset(frozenset(perm[x] for x in t) for t in _tri)
    if L not in K4: K4.append(L)
def solve(n1,c1,n2,c2,bit,strong=False,goal=True,kmax=KMAX,secs=20,workers=2,scale=None):
    M=cp_model.CpModel(); k=M.NewIntVar(3,kmax,''); m=M.NewIntVar(1,kmax//3,''); M.Add(k>=3*m)
    cells=list(I.product(range(n1),range(n2)))
    s={c:M.NewBoolVar('') for c in cells}; w={c:M.NewIntVar(0,kmax,'') for c in cells}
    for c in cells: M.Add(w[c]==0).OnlyEnforceIf(s[c].Not()); M.Add(w[c]>=m).OnlyEnforceIf(s[c])
    M.Add(sum(w.values())==3*k); M.Add(sum(s.values())>=MINEL); M.Add(sum(s.values())<=MAXEL)
    W=[[sum(w[i,j] for j in range(n2)) for i in range(n1)],[sum(w[i,j] for i in range(n1)) for j in range(n2)]]
    for side in W:
        for x in side: M.Add(x<=k-m); M.Add(x>=m)
    def mat(side,n,crit):
        d={t:M.NewBoolVar('') for t in I.combinations(range(n),3)}; D=lambda *t:d[tuple(sorted(t))]
        for q in I.combinations(range(n),4):
            T=list(I.combinations(q,3))
            for a,b in I.combinations(T,2):
                for c in T:
                    if c not in(a,b): M.AddBoolOr([d[a].Not(),d[b].Not(),d[c]])
        for six in I.combinations(range(n),6):
            for L in K4:
                o=next(t for t in I.combinations(range(6),3) if frozenset(t) not in L)
                M.AddBoolOr([D(*[six[x] for x in t]).Not() for t in L]+[D(*[six[x] for x in o])])
        for L in crit:
            for t in I.combinations(range(n),3):
                q=sum(x in L for x in t)
                if q==3: M.Add(d[t]==1)
                elif q==2: M.Add(d[t]==0)
            M.Add(sum(W[side][x] for x in L)>=2*k-2*m+1); M.Add(sum(W[side][x] for x in L)<=2*k-1)
        for i,j in I.combinations(range(n),2):
            if any(i in L and j in L for L in crit): continue
            ys=[]
            for x in range(n):
                if x in(i,j): continue
                y=M.NewIntVar(0,kmax,''); M.Add(y>=W[side][x]).OnlyEnforceIf(D(i,j,x)); ys.append(y)
            M.Add(W[side][i]+W[side][j]+sum(ys)<=2*k-2*m)
        return D
    D1=mat(0,n1,c1); D2=mat(1,n2,c2)
    if bit[0]=='r': M.Add(W[0][bit[1]]==k-m)
    if bit[0]=='c': M.Add(W[1][bit[1]]==k-m)
    if bit[0]=='e': M.Add(w[bit[1:]]==m); M.Add(s[bit[1:]]==1)
    crit=[(0,L) for L in c1]+[(1,L) for L in c2]
    d=[]
    for side,L in crit:
        x=M.NewIntVar(1,2*kmax,''); M.Add(x==2*m-2*k+sum(W[side][i] for i in L)); d.append(x)
    E={}
    for R in I.combinations(range(n1),3):
        if any(set(R)<=set(L) for L in c1): continue
        for Q in I.combinations(range(n2),3):
            if any(set(Q)<=set(L) for L in c2): continue
            v=tuple(len(set(R)&set(L)) for L in c1)+tuple(len(set(Q)&set(L)) for L in c2)
            for P in I.permutations(Q):
                T=list(zip(R,P))
                if bit[0]=='r' and bit[1] in R or bit[0]=='c' and bit[1] in Q or bit[0]=='e' and bit[1:] not in T: continue
                if v not in E: E[v]=M.NewBoolVar('')
                M.AddBoolOr([s[c].Not() for c in T]+[D1(*R),D2(*Q),E[v]])
    def viol(expr):  # literal implying expr<0
        b=M.NewBoolVar(''); M.Add(expr<=-1).OnlyEnforceIf(b); return b
    H=range(len(crit))
    if goal:
        for v in E: M.AddBoolOr([E[v].Not()]+[viol(m*v[h]-d[h]) for h in H if v[h]<2])
        for v,u in I.permutations(E,2):      # a copies of u, m-a of v, tight on h where u_h=v_h+1
            for h in H:
                if u[h]!=v[h]+1: continue
                A=d[h]-m*v[h]
                M.AddBoolOr([E[v].Not(),E[u].Not(),viol(A),viol(m-A)]+[viol(m*v[g]+A*(u[g]-v[g])-d[g]) for g in H if g!=h and min(v[g],u[g])<2])
    S=cp_model.CpSolver(); S.parameters.max_time_in_seconds=secs; S.parameters.num_workers=workers
    r=S.Solve(M); st=S.StatusName(r); wit=None
    if st in('OPTIMAL','FEASIBLE'): wit=(S.Value(k),S.Value(m),{c:S.Value(w[c]) for c in cells if S.Value(s[c])},[t for t in I.combinations(range(n1),3) if S.Value(D1(*t))],[t for t in I.combinations(range(n2),3) if S.Value(D2(*t))])
    return st,wit
# side shapes on 7 classes: p=0,a=1,a2=2,b=3,b2=4,o1=5,o2=6
T1=[[0,1,2],[0,3,4],[1,3,5]]; T2=[[0,1,2],[0,3,4],[0,5,6]]; T3=T2+[[1,3,5]]
def two(x,y): return [[0]+list(range(1,1+x)),[0]+list(range(1+x,1+x+y))], 3+x+y
shapes={'T1':(7,T1),'T2':(7,T2),'T3':(7,T3)}
def side2(name):
    if name in shapes: return shapes[name]
    if name[0]=='2': c,n=two(int(name[1]),int(name[2])); return n,c
    if name[0]=='0': return int(name[1:]),[]
    return int(name[2]),[list(range(int(name[1])))]     # 1<size><n>
if __name__=='__main__':
    import time; t0=time.time(); lim=float(sys.argv[1]); 
    for a in sys.argv[2:]:
        x,y=a.split('x'); strong=False; NG=y.endswith('n'); y=y.rstrip('n'); n1,c1=side2(x); n2,c2=side2(y); res={}
        bits=[('r',i) for i in range(n1)]+[('c',j) for j in range(n2)]+[('e',i,j) for i in range(n1) for j in range(n2)]
        lo,hi=map(int,os.environ.get('SLICE','0,9999').split(',')); bits=bits[lo:hi]
        for b in bits:
            if time.time()-t0>lim: res.setdefault('SKIPPED',[]).append(b); continue
            st,wit=solve(n1,c1,n2,c2,b,strong,not NG); res.setdefault(st,[]).append(b)
            if wit and len(res[st])<=2: print(a,b,st,wit,flush=True)
        print(a,{q:(len(v) if q=='INFEASIBLE' else v[:12]) for q,v in res.items()},f'{time.time()-t0:.0f}s',flush=True)

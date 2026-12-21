"""Relaxation for disjoint classes on at least eleven elements, see ../twin_classes.md#eleven-or-more-elements.

build(j,q,t,gz,sbo,gap,fail) returns a z3 system in linear real arithmetic. A failing target with at least q elements in R
gives a solution, so "unsat" excludes failures. Elements 0..j-1 of R are the j lightest (weights a_0<=...<=a_{j-1}, k=1).
The other elements of R enter only through the total weight x of each region, a pair (line through the first special
element, line through the second). A line is N<i> (through named element i), E<i> (one of at most t further lines of
slack below 2a_{j-1}), O (all remaining lines, lumped), P (parallel to that special element) or Z (on the line of both).
gz: a missed line only blocks a base whose special element is heavier than half its slack (always used).
sbo: no M(K4) pattern among the labelled lines. gap: a region of positive weight weighs at least a_{j-1}.
fail=0 omits the failure condition, for the bound in general_bound.py and the test in general_embed.py.
Usage: general.py j q t gz sbo gap seconds
"""
import sys,itertools as I,time
from z3 import *
def build(j,q,t,gz=0,sbo=0,gap=0,fail=1):
    S=SolverFor('QF_LRA'); a=[Real(f'a{i}') for i in range(j)]; k=Real('k'); S.add(k==1,a[0]>0,*[a[i]<=a[i+1] for i in range(j-1)])
    J=range(j); N=[('N',i) for i in J]; X=[('E',i) for i in range(t)]; O=('O',0);P=('P',0);Z=('Z',0)
    regs=[(u,v) for u in N+X+[O] for v in N+X+[O]]+[(P,Z),(Z,P),(Z,Z)]
    masks=range(1<<j); out=[]
    for sd in (0,1):
        g=[Real(f'g{sd}{z}') for z in (0,1)]; S.add(g[0]+g[1]==k,g[0]>0,g[1]>0)
        x={r:Real(f'x{sd}_{r[0][0]}{r[0][1]}_{r[1][0]}{r[1][1]}') for r in regs}
        for v in x.values(): S.add(Or(v==0,v>=a[-1]) if gap else v>=0)
        S.add(Sum(list(x.values()))+Sum(a)==2*k,Sum(list(x.values()))>=(q-j)*a[-1])
        at=[[{l:Bool(f'at{sd}{z}_{i}_{l[0]}{l[1]}') for l in N[:i+1]+[P,Z]} for i in J] for z in (0,1)]
        for z in (0,1):
            for i in J:
                S.add(PbEq([(b,1) for b in at[z][i].values()],1))
                for m in range(i): S.add(Implies(at[z][i][N[m]],at[z][m][N[m]]))
        for i in J:
            S.add(Implies(at[0][i][P],at[1][i][Z]),Implies(at[1][i][P],at[0][i][Z]),Implies(at[0][i][Z],Or(at[1][i][Z],at[1][i][P])),Implies(at[1][i][Z],Or(at[0][i][Z],at[0][i][P])))
        A=lambda z,i,l:at[z][i].get(l,BoolVal(False))
        for r in regs:
            for z in (0,1):
                if r[z][0]=='N': S.add(Implies(Not(A(z,r[z][1],r[z])),x[r]==0))
        def W(z,l): return Sum([x[r] for r in regs if r[z]==l]+[If(A(z,i,l),a[i],0) for i in J if l[0] in 'NPZ'])
        Pw=[W(z,P) for z in (0,1)]
        S.add(*[Pw[z]<=g[1-z] for z in (0,1)]); S.add(x[(P,Z)]+x[(Z,P)]+x[(Z,Z)]+Sum([If(Or(A(0,i,Z),A(0,i,P)),a[i],0) for i in J])<=k)
        for u in N+X:
            for v in N+X: S.add(x[(u,v)]+Sum([If(And(A(0,i,u),A(1,i,v)),a[i],0) for i in J if u[0]==v[0]=='N'])<=k)
        sl=[{},{}]; crit={}   # slack of line l through z: 2k-g_z-w(L)
        for z in (0,1):
            for l in N+X:
                s=Real(f's{sd}{z}{l[0]}{l[1]}'); S.add(s==2*k-g[z]-W(z,l)-Pw[z]); sl[z][l]=s
                ex=A(z,l[1],l) if l[0]=='N' else Bool(f'ex{sd}{z}{l[1]}')
                S.add(Implies(ex,s>=0))
                if l[0]=='E': S.add(Implies(ex,s<2*a[-1])); S.add(*[Implies(Not(ex),x[r]==0) for r in regs if r[z]==l])
                for i in J:
                    c=Bool(f'c{sd}{z}{l[0]}{l[1]}_{i}'); S.add(c==And(ex,s<2*a[i],s<2*g[1-z] if gz else True)); crit[z,l,i]=c
            for i in range(t-1): S.add(Implies(Bool(f'ex{sd}{z}{i+1}'),And(Bool(f'ex{sd}{z}{i}'),sl[z][X[i]]<=sl[z][X[i+1]])))
        if sbo:
            nz=lambda u,v: Or(x[(u,v)]>0,*[And(A(0,i,u),A(1,i,v)) for i in J])
            for u,u2 in I.combinations(N+X,2):
                for v,v2 in I.combinations(N+X,2): S.add(Not(And(nz(u,v),nz(u,v2),nz(u2,v),nz(u2,v2))))
        def bad(i,on):   # on(z,l): is the partner on line l through z ; i named, threshold a_i
            op=[]
            for z in (0,1):
                o=1-z; c=[Not(A(z,i,P)),Not(on(z,P)),Not(And(A(z,i,Z),on(z,Z)))]+[Not(And(A(z,i,l),on(z,l))) for l in N]
                c+=[Implies(crit[o,l,i],Or(A(o,i,l),A(o,i,P),on(o,l),on(o,P))) for l in N+X]
                op.append(And(c))
            return Not(Or(op))
        B={r:[bad(i,lambda z,l,r=r:BoolVal(r[z]==l)) for i in J] for r in regs}
        nb={(m,i):bad(m,lambda z,l,i=i:A(z,i,l)) for m,i in I.combinations(J,2)}
        p=[Sum([If(And([B[r][i]==bool(mk>>i&1) for i in J]),x[r],0) for r in regs]) for mk in masks]
        out.append((p,nb,g,x,at,sl))
    if not fail: return S,a,k,out,{}
    y={(u,v):Real(f'y{u}_{v}') for u in masks for v in masks if u|v==(1<<j)-1}; S.add([v>=0 for v in y.values()])
    for u in masks: S.add(out[0][0][u]==Sum([y[u,v] for v in masks if (u,v) in y]),out[1][0][u]==Sum([y[v,u] for v in masks if (v,u) in y]))
    for m in out[0][1]: S.add(Or(out[0][1][m],out[1][1][m]))
    return S,a,k,out,y
def show(S,a,k,out,y):
    m=S.model(); f=lambda e:str(m.eval(e,model_completion=True)); print('  a',[f(e) for e in a])
    for p,nb,g,x,at,sl in out:
        print('   g',[f(e) for e in g],'named',[[''.join(map(str,l)) for l,b in at[z][i].items() if is_true(m.eval(b,model_completion=True))][0] for i in range(len(a)) for z in (0,1)],'regions',{''.join(map(str,r[0]+r[1])):f(v) for r,v in x.items() if f(v)!='0'},'p',[f(e) for e in p])
if __name__=='__main__':
    j,q,t,gz,sbo,gap=map(int,sys.argv[1:7]); t0=time.time(); r=build(j,q,t,gz,sbo,gap); r[0].set('timeout',int(sys.argv[7])*1000); c=r[0].check(); print(sys.argv[1:7],c,f'{time.time()-t0:.0f}s',flush=True)
    if c==sat: show(*r)

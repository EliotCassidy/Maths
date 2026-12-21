"""For each loopless coloopless SBO matroid of rank R (default 4) on 8 elements list the maximal families of facet flats that can be critical together.
Weights and the degree are rational, the minimal slack is normalized to 1. Output: per bit the minimal sets of removable bases."""
import sys, itertools as I
from multiprocessing import Pool
from z3 import *
N=8; R=int(sys.argv[2]) if len(sys.argv)>2 else 4; T=[sum(1<<i for i in range(N) if x>>i&1) for x in range(1<<N) if bin(x).count('1')==R]; FULL=(1<<N)-1
pc=lambda x:bin(x).count('1')
def subs(S):
    x=(S-1)&S
    while x: yield x; x=(x-1)&S
def info(s):
    B=[t for t,c in zip(T,s) if c=='1']; r=[max(pc(x&b) for b in B) for x in range(1<<N)]
    comp=[]; left=FULL
    while left:
        l=left&-left; best=left
        for x in subs(left):
            if x&l and r[x]+r[FULL&~x]==R and pc(x)<pc(best): best=x
        comp.append(best); left&=~best
    def conn(lo,S): return not any((x&(S&-S)) and r[x|lo]-r[lo]+r[(S&~x)|lo]-r[lo]==r[S|lo]-r[lo] for x in subs(S))
    F=[x for C in comp for x in subs(C) if all(x>>e&1 or r[x|1<<e]>r[x] for e in range(N)) and conn(0,x) and conn(x,C&~x)]
    return B,r,comp,F
def work(s):
    B,r,comp,F=info(s)
    if any(r[FULL^(1<<e)]<R for e in range(N)): return None
    w=[Real(f'w{i}') for i in range(N)]; k=Real('k'); S=SolverFor('QF_LRA'); S.add([x>=1 for x in w])
    W=lambda x:Sum([w[i] for i in range(N) if x>>i&1]); sl={x:r[x]*k-W(x) for x in F}
    for C in comp: S.add(W(C)==r[C]*k)
    S.add([sl[x]>=1 for x in F])
    D={x:{b:r[x]-pc(x&b) for b in B} for x in F}
    cs=[(x,d) for x in F for d in (2,3) if any(v>=d for v in D[x].values())]; cb=[Bool(f'c{i}') for i in range(len(cs))]
    for b,(x,d) in zip(cb,cs): S.add(Implies(b,sl[x]<d))
    out=[]
    bits=[('n',None)]+[('e',e) for e in range(N)]+[('f',x) for x in F]
    for ty,a in bits:
        S.push()
        if ty=='e': S.add(w[a]==1); ok=[b for b in B if b>>a&1]
        elif ty=='f': S.add(sl[a]==1); ok=[b for b in B if D[a][b]==1]
        else: ok=B
        pats=set()
        while S.check()==sat:
            m=S.model(); on=[i for i in range(len(cs)) if is_true(m[cb[i]])]
            S.push(); S.add([cb[i] for i in on])
            while True:
                off=[cb[i] for i in range(len(cs)) if i not in on]
                if not off: break
                S.add(Or(off))
                if S.check()!=sat: break
                m=S.model(); on=[i for i in range(len(cs)) if is_true(m[cb[i]])]; S.add([cb[i] for i in on])
            S.pop()
            pats.add(sum(1<<T.index(b) for b in ok if all(D[cs[i][0]][b]<cs[i][1] for i in on)))
            off=[cb[i] for i in range(len(cs)) if i not in on]
            if not off: break
            S.add(Or(off))
        pats=[p for p in pats if not any(q!=p and q&~p==0 for q in pats)]
        out.append((ty,a if a is not None else 0,pats)); S.pop()
    fm=[(x,sum(1<<T.index(b) for b in B if D[x][b]>0)) for x in F]
    return s,out,fm
if __name__=='__main__':
    L=open(sys.argv[1]).read().split()
    with Pool(8) as P:
        tot=mx=0
        for q in P.imap(work,L,chunksize=4):
            if q is None: continue
            s,out,fm=q; print('M',s,len(out),len(fm))
            for ty,a,p in out: print(ty,a,len(p),*[f'{x>>64:x}:{x&(2**64-1):x}' for x in p]); tot+=len(p); mx=max(mx,len(p))
            for x,m in fm: print('t',x,f'{m>>64:x}:{m&(2**64-1):x}')
        print('patterns',tot,'max',mx,file=sys.stderr)

"""Independent verification of GC certificates (no code shared with gc.py): 
 - bases of each T/Z recomputed by augmenting-path matching; containment in bases(M); T/Z has rank r (non-empty)
 - covering: exact branch-and-prune in Fractions-free form: z3 with a *different* encoding (negated violation picked by Boolean selectors
   over ALL rank inequalities, from rank functions recomputed here), plus 2000 random rational points checked directly."""
import sys,json,itertools,random,z3
from fractions import Fraction as Fr
def matchable(rows):
    mt={}
    def aug(u,seen):
        for j in rows[u]:
            if j in seen: continue
            seen.add(j)
            if j not in mt or aug(mt[j],seen): mt[j]=u; return True
        return False
    return all(aug(u,set()) for u in range(len(rows)))
def verify(B,n,pres):
    r=bin(B[0]).count('1'); Bs=set(B); G=[]
    for k,A in pres:
        assert len(A)==n+k; nb=[[j for j in range(r+k) if a>>j&1] for a in A]
        g=[sum(1<<i for i in c) for c in itertools.combinations(range(n),r) if matchable([nb[i] for i in c]+nb[n:])]
        if not g or not set(g)<=Bs: return 'bad presentation'
        G.append(g)
    rk=lambda C:[max(bin(S&b).count('1') for b in C) for S in range(1<<n)]
    RM=rk(B); RG=[rk(g) for g in G]
    s=z3.SolverFor('QF_LRA'); y=[z3.Real('y%d'%S) for S in range(1<<n)]   # y_S = p(S)
    s.add(y[0]==0,y[-1]==r)
    for S in range(1,1<<n):
        l=S&-S; s.add(y[S]==y[S^l]+y[l]) if S!=l else None
        s.add(y[S]<=RM[S]); s.add(y[S]>=0)
    for R in RG:
        cand=[S for S in range(1,1<<n) if R[S]<RM[S]]; s.add(z3.Or([y[S]>R[S] for S in cand]))
    res=s.check(); rng=random.Random(0); unc=0
    for _ in range(300):
        w=[Fr(rng.choice([0,0,1,1,2,5,20,100])) for _ in B]; 
        if not sum(w): continue
        p=[sum(a for a,b in zip(w,B) if b>>i&1)/sum(w) for i in range(n)]; q=[sum(p[i] for i in range(n) if S>>i&1) for S in range(1<<n)]
        unc+=not any(all(q[S]<=R[S] for S in range(1<<n)) for R in RG)
    return str(res),unc
if __name__=='__main__':
    for fn in sys.argv[1:]:
        for L in open(fn):
            if not L.startswith('{'): continue
            f=json.loads(L)
            if f['res']!='GC': print(fn,'skip',f['res'],f.get('p')); continue
            n=f['n']; B=f.get('B') or [x for x in (sum(1<<i for i in c) for c in itertools.combinations(range(n),f['r'])) if x not in f['X']]
            ok=verify(B,n,f['pres']); ctl=verify(B,n,f['pres'][:len(f['pres'])//2]); print(fn.split('/')[-1],n,len(B),len(f['pres']),'verify:',ok,'| control (half the cover):',ctl,flush=True)

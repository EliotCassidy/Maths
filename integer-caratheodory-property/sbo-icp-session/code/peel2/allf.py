"""LCf on ALL faces of Q at once (exact CEGAR, z3 over Q).  Scale: m = min positive slack = 1, k = 1/m >= 2 (non-vertices).  Every inequality g has s_g = 0 or s_g >= 1,
f has s_f = 1.  Rule: bases with f(v)=1; one base v with g(v) <= s_g for all g, or an odd triple (u,v,g).  UNSAT for every f => kappa(p) <= 2 at every non-vertex p of Q => WUC on every face (Lemma K).
Options: 'T' also with the parameter t (property T_f on all faces)."""
from lev import *
import time
class AllF:
    def __init__(s,n,A,B,tmo=60000,seed=0):
        s.n=n; s.Q,s.r,s.I,s.H=system(n,A,B); s.S=z3.Solver(); s.S.set('timeout',tmo); s.S.set('random_seed',seed)
        s.w=[z3.Real('w%d'%i) for i in range(n)]; k=s.k=z3.Real('k'); s.S.add(z3.Sum(s.w)==s.r*k,k>=2); s.sl=[]
        for t,S,q in s.I:
            e=z3.Sum([s.w[j] for j in range(n) if S>>j&1]); e=e if t=='x' else q*k-e; s.sl.append(e); s.S.add(z3.Or(e==0,e>=1))
        for M in (A,B):
            R=rk(M,n)
            for S in range(1,1<<n):
                if all(pc(b&S)==R[S] for b in s.Q): s.S.add(z3.Sum([s.w[j] for j in range(n) if S>>j&1])==int(R[S])*k)
        for e in range(n):
            if not any(b>>e&1 for b in s.Q): s.S.add(s.w[e]==0)
    def slacks(s,M):
        f=lambda x: M.eval(x,model_completion=True).as_fraction(); w=[f(x) for x in s.w]; k=f(s.k); W=lambda S: sum(w[j] for j in range(s.n) if S>>j&1)
        return [W(S) if t=='x' else q*k-W(S) for t,S,q in s.I],w,k
    def find(s,sv,H,maxn,rng):
        L=1
        for x in sv: L=lcm(L,x.denominator)
        big=L>10**14; a=np.array([int(x*L) for x in sv],dtype=object if big else np.int64); H=H.astype(object) if big else H; N=len(H)
        ok=(H*L<=a).all(1)
        if ok.any(): c=np.where(ok)[0]; return [('1',int(v)) for v in rng.sample(list(c),min(maxn,len(c)))]
        z=(H[:,a==0]==0).all(1); out=[]; hm=H.max(0)
        for g in rng.sample(range(len(sv)),len(sv)):
            fl,fr=divmod(int(a[g]),L)
            if fr==0 or fl<1 or fl>=hm[g]: continue
            for v in np.where(z&(H[:,g]==fl))[0]:
                U=np.where(z&(H[:,g]==fl+1))[0]
                if not len(U): break
                good=(fr*H[U]+(L-fr)*H[v]<=a).all(1); out+=[('2',int(u),int(v),g) for u in U[good]]
                if len(out)>=4*maxn: return rng.sample(out,maxn)
        return rng.sample(out,min(maxn,len(out)))
    def clause(s,t,H):
        E=s.sl
        if t[0]=='1': return z3.Or([E[i]<int(H[t[1],i]) for i in range(len(E)) if H[t[1],i]>=1])
        _,u,v,g=t; b=int(H[v,g]); lam=E[g]-b; o=[lam<=0,lam>=1]
        for i in range(len(E)):
            x,y=int(H[u,i]),int(H[v,i])
            if i==g or max(x,y)<1: continue
            o.append(E[i]==0 if max(x,y)==1 else E[i]<y+lam*(x-y) if x!=y else E[i]<y)
        return z3.Or(o)
    def runf(s,fi,maxit=3000,maxn=12,rng=random.Random(1)):
        E=np.where(s.H[:,fi]==1)[0]; H=s.H[E]; s.S.push(); s.S.add(s.sl[fi]==1); it=0; res=('MAXIT',None)
        while it<maxit:
            it+=1; r=s.S.check()
            if r==z3.unsat: res=('PROVED',None); break
            if r!=z3.sat: res=('UNKNOWN',None); break
            sv,w,k=s.slacks(s.S.model()); I=s.find(sv,H,maxn,rng) if len(E) else []
            if not I: res=('FAIL',([str(x) for x in w],str(k))); break
            for t in I: s.S.add(s.clause(t,H))
        s.S.pop(); s.it=it; return res
def pair(n,A,B,part=0,parts=1,verbose=0,tmo=60000):
    L=AllF(n,A,B,tmo=tmo); bad=[]; its=0; mx=0
    for fi in range(len(L.I)):
        if fi%parts!=part: continue
        t=time.time(); r=L.runf(fi); its+=L.it; mx=max(mx,L.it)
        if verbose: print('  f',fi,L.I[fi],r,L.it,round(time.time()-t,1),flush=True)
        if r[0]!='PROVED': bad.append((L.I[fi],r))
    return bad,its,mx,len(L.I)
if __name__=='__main__':
    part,parts=int(sys.argv[2]),int(sys.argv[3])
    for i,l in enumerate(open(sys.argv[1])):
        if i%parts!=part: continue
        n,A,B=read(l); t=time.time(); b,its,mx,m=pair(n,A,B); print(i,n,pc(A[0]),'ineq',m,'ALL-FACES','PROVED' if not b else 'NOT',len(b),'its',its,'max',mx,b[:2] if b else '',round(time.time()-t,1),flush=True)

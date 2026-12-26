"""LC / LCf for a DIRECT SUM of components, exact CEGAR.  Level m=1, common scale k.  Rule at level 1: in every component a base v_i (single), or (u_i,v_i) and a common
l in (0,1) feasible everywhere, with one component i having a tight g, |g(u_i)-g(v_i)|=1.  f: None (external level, LC) or (comp,index): slack f equals 1 and bases of that comp need f(v)=1."""
from lev import *
import time
class Sum:
    def __init__(s,comps,tmo=60000,f=None,seed=0):
        s.L=[Lev(*c) for c in comps]; s.S=z3.Solver(); s.S.set('timeout',tmo); s.S.set('random_seed',seed); s.k=z3.Real('k'); s.sl=[]; s.H=[L.Hc for L in s.L]
        for i,L in enumerate(s.L):
            sub=[(L.w[j],z3.Real(f'w{i}_{j}')) for j in range(L.n)]
            for a in L.S.assertions(): s.S.add(z3.substitute(a,*sub))
            s.sl.append([z3.substitute(L.sl[j],*sub) for j in L.crit]); L.ws=[y for _,y in sub]
        if f:
            i,g=f; L=s.L[i]; s.S.add(z3.substitute(L.sl[g],*[(L.w[j],L.ws[j]) for j in range(L.n)])==1); s.H[i]=L.Hc[L.H[:,g]==1]
    def slack(s,M):
        fr=lambda x: M.eval(x,model_completion=True).as_fraction(); return [[fr(e) for e in E] for E in s.sl], ([[str(fr(x)) for x in L.ws] for L in s.L],str(fr(s.k)))
    def feas(s,j,a,L,lam,LL):
        """pairs (u,v) in comp j feasible at l=lam/LL"""
        H=s.H[j]; A=lam*H; B=(LL-lam)*H
        ok=(A[:,None,:]+B[None,:,:]<=a[j][None,None,:]*1).all(2); return np.argwhere(ok)
    def find(s,sv,maxn=8,rng=random,full=False):
        D=1
        for x in sv:
            for y in x: D=lcm(D,y.denominator)
        a=[np.array([int(y*D) for y in x],dtype=np.int64 if D<10**12 else object) for x in sv]; H=s.H; c=len(H)
        ok=[np.where((H[j]*D<=a[j]).all(1))[0] for j in range(c)]
        if all(len(o) for o in ok): return [('1',tuple(int(rng.choice(list(o))) for o in ok)) for _ in range(maxn)]
        lams={}
        for j in range(c):
            for g in range(H[j].shape[1]):
                fr=int(a[j][g])%D
                if fr==0 or a[j][g]//D>=H[j][:,g].max(): continue
                lams.setdefault(fr,[]).append((j,g,int(a[j][g]//D)))
        out=[]; items=list(lams.items()); rng.shuffle(items); W={}
        for lam,src in items:
            fe=[None]*c
            good=True
            order=sorted(range(c),key=lambda j:0 if any(x[0]==j for x in src) else 1)
            for j in range(c):
                fe[j]=s.feas(j,a,None,lam,D)
                if not len(fe[j]): good=False;break
            if not good: continue
            for j,g,b in src:
                F=fe[j]; od=F[(H[j][F[:,0],g]==b+1)&(H[j][F[:,1],g]==b)]
                for t in range(min(4,len(od))):
                    P=[tuple(map(int,rng.choice(list(fe[i])))) for i in range(c)]; P[j]=tuple(map(int,od[rng.randrange(len(od))])); out.append(('2',j,g,b,tuple(P)))
            if len(out)>=maxn*2: break
        return rng.sample(out,min(maxn,len(out)))
    def clause(s,t):
        o=[]
        if t[0]=='1':
            for j,v in enumerate(t[1]): h=s.H[j][v]; o+=[s.sl[j][i]<int(h[i]) for i in range(len(h)) if h[i]>=2]
            return z3.Or(o)
        _,j0,g,b,P=t; lam=s.sl[j0][g]-b; o=[lam<0,lam>1]
        for j,(u,v) in enumerate(P):
            hu,hv=s.H[j][u],s.H[j][v]
            for i in range(len(hu)):
                x,y=int(hu[i]),int(hv[i])
                if (j,i)==(j0,g) or max(x,y)<2: continue
                o.append(s.sl[j][i]<y+lam*(x-y))
        return z3.Or(o)
    def run(s,maxit=3000,rng=random.Random(1),verbose=0):
        s.it=0
        while s.it<maxit:
            s.it+=1; r=s.S.check()
            if r==z3.unsat: return 'PROVED',None
            if r!=z3.sat: return 'UNKNOWN',None
            sv,pt=s.slack(s.S.model()); I=s.find(sv,rng=rng)
            if not I: return 'FAIL',pt
            for t in I: s.S.add(s.clause(t))
            if verbose and s.it%verbose==0: print('it',s.it,flush=True)
        return 'MAXIT',None
if __name__=='__main__':
    rd=lambda f: read(open(f).readline()); u=(6,[b for b in range(64) if pc(b)==3])
    for nm,cs in (('k4',['k4.in']),('k4+u63',['k4.in','u63.in']),('p7',['p7.in']),('p7+p7',['p7.in','p7.in']),('p7+u84',['p7.in','u84.in']),('p7+p7+p7',['p7.in']*3)):
        t=time.time(); S=Sum([rd(c) for c in cs]); print(nm,S.run(maxit=300),S.it,round(time.time()-t,1),flush=True)

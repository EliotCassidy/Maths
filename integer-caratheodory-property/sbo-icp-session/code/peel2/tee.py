"""Property T (exact CEGAR).  Scale: level m=1, k=1/m.  For all p relint, all levels m<=min positive slack, all t in [0,1/2]:
 some pair (u,v) (u=v allowed) is feasible at weights (t,1-t), or there is an odd triple (u,v,g), |g(u)-g(v)|=1, feasible with equality at g at weights (l,1-l), t<l<=1/2.
 T_f: additionally slack f = 1 and only bases with f(v)=1 are used."""
from lev import *
import time
class Tee(Lev):
    def __init__(s,*a,**k):
        super().__init__(*a,**k); s.t=z3.Real('t'); s.S.add(s.t>=0,2*s.t<=1)
    def findT(s,sv,t,maxn=8,rng=random):
        sv=[sv[i] for i in s.crit]; D=2*t.denominator
        for x in sv: D=lcm(D,x.denominator)
        big=D>10**13; a=np.array([int(x*D) for x in sv],dtype=object if big else np.int64); H=s.Hc.astype(object) if big else s.Hc; T=int(t*D); N=len(H); hm=H.max(0)
        def feas(l):   # (u,v) feasible with weights l,D-l
            A=l*H; B=(D-l)*H; o1=np.where((A<=a).all(1))[0] if l else np.arange(N); o2=np.where((B<=a).all(1))[0]
            if not len(o1) or not len(o2): return np.zeros((0,2),int)
            z=(A[o1][:,None,:]+B[o2][None,:,:]<=a).all(2); q=np.argwhere(z); return np.stack([o1[q[:,0]],o2[q[:,1]]],1) if len(q) else np.zeros((0,2),int)
        F=feas(T)
        if len(F):
            q=[tuple(map(int,F[i])) for i in rng.sample(range(len(F)),min(len(F),maxn))]; return [('t',u,v) for u,v in q]
        lam={}
        for g in range(len(sv)):
            fl,fr=divmod(int(a[g]),D)
            if fr==0 or fl>=hm[g] : continue
            for l,su in ((fr,1),(D-fr,-1)):     # weight l on u: su=1: h(u)=fl+1,h(v)=fl ; su=-1: h(v)=fl+1,h(u)=fl
                if T<l<=D//2: lam.setdefault(l,[]).append((g,fl,su))
        out=[]
        for l in rng.sample(sorted(lam),len(lam)):
            F=feas(l)
            for g,b,su in lam[l]:
                x,y=(b+1,b) if su==1 else (b,b+1)
                G=F[(H[F[:,0],g]==x)&(H[F[:,1],g]==y)] if len(F) else F
                for i in rng.sample(range(len(G)),min(4,len(G))): out.append(('o',int(G[i][0]),int(G[i][1]),g,b,su))
            if len(out)>=2*maxn: break
        return rng.sample(out,min(maxn,len(out)))
    def clauseT(s,c):
        H=s.Hc; E=[s.sl[i] for i in s.crit]; u,v=c[1],c[2]; o=[]
        if c[0]=='t': l=s.t; g=-1
        else:
            _,u,v,g,b,su=c; l=E[g]-b if su==1 else 1-(E[g]-b); o=[l<=s.t,2*l>1]
        for i in range(len(E)):
            x,y=int(H[u,i]),int(H[v,i])
            if i==g or max(x,y)<2: continue
            o.append(E[i]<y+l*(x-y) if x!=y else E[i]<y)
        return z3.Or(o)
    def runT(s,maxit=400,rng=random.Random(1)):
        s.it=0
        while s.it<maxit:
            s.it+=1; r=s.S.check()
            if r==z3.unsat: return 'PROVED',None
            if r!=z3.sat: return 'UNKNOWN',None
            M=s.S.model(); f=lambda x: M.eval(x,model_completion=True).as_fraction(); w=[f(x) for x in s.w]; k=f(s.k); t=f(s.t)
            sv=[(sum(w[j] for j in range(s.n) if S>>j&1) if ty=='x' else q*k-sum(w[j] for j in range(s.n) if S>>j&1)) for ty,S,q in s.I]
            I=s.findT(sv,t,rng=rng)
            if not I: return 'FAIL',([str(x) for x in w],str(k),str(t))
            for c in I: s.S.add(s.clauseT(c))
        return 'MAXIT',None
    def runTf(s,maxit=400):
        H=s.Hc; bad=[]; its=0
        for fi in range(len(s.I)):
            E=np.where(s.H[:,fi]==1)[0]; s.S.push(); s.S.add(s.sl[fi]==1)
            if len(E): s.Hc=H[E]; r=s.runT(maxit)
            else: q=s.S.check(); r=('PROVED',None) if q==z3.unsat else ('NOELIG',str(q))
            its+=s.it; s.S.pop(); s.Hc=H
            if r[0]!='PROVED': bad.append((s.I[fi],r))
        return bad,its
if __name__=='__main__':
    part,parts=int(sys.argv[2]),int(sys.argv[3]); do_f=len(sys.argv)>4
    for i,l in enumerate(open(sys.argv[1])):
        if i%parts!=part: continue
        n,A,B=read(l); t=time.time(); L=Tee(n,A,B,tmo=20000); r=L.runT(); q=L.it; b=L.runTf() if do_f else ''
        print(i,n,pc(A[0]),len(L.Q),len(L.I),'T',r[0],q,r[1] or '',('Tf-bad',len(b[0]),b[1],b[0][:2]) if do_f else '',round(time.time()-t,1),flush=True)

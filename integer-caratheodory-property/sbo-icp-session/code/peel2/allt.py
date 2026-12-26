"""Properties T (external level) and T_f on ALL faces of Q (exact CEGAR, z3): every positive slack >=1 (level 1), k>=2 (T: k>=1 is not needed, vertices are trivial), 0<=t<=1/2."""
from allf import *
class AllT(AllF):
    def __init__(s,*a,**k):
        super().__init__(*a,**k); s.t=z3.Real('t'); s.S.add(s.t>=0,2*s.t<=1)
    def findT(s,sv,t,H,maxn,rng):
        D=2*t.denominator
        for x in sv: D=lcm(D,x.denominator)
        big=D>10**13; a=np.array([int(x*D) for x in sv],dtype=object if big else np.int64); T=int(t*D); H=H.astype(object) if big else H; hm=H.max(0) if len(H) else None
        idx=np.where((H[:,a==0]==0).all(1))[0] ; single=np.where((H*D<=a).all(1))[0]
        if len(single): return [('t',int(v),int(v)) for v in rng.sample(list(single),min(maxn,len(single)))]
        def feas(l):
            A=l*H; B_=(D-l)*H; o1=idx[(A[idx]<=a).all(1)]; o2=idx[(B_[idx]<=a).all(1)]
            if not len(o1) or not len(o2): return np.zeros((0,2),int)
            q=np.argwhere((A[o1][:,None,:]+B_[o2][None,:,:]<=a).all(2)); return np.stack([o1[q[:,0]],o2[q[:,1]]],1) if len(q) else np.zeros((0,2),int)
        F_=feas(T) if T else []
        if len(F_): return [('t',int(F_[i][0]),int(F_[i][1])) for i in rng.sample(range(len(F_)),min(len(F_),maxn))]
        lam={}
        for g in range(len(sv)):
            fl,fr=divmod(int(a[g]),D)
            if fr==0 or fl<1 or fl>=hm[g]: continue
            for l,su in ((fr,1),(D-fr,-1)):
                if T<l<=D//2: lam.setdefault(l,[]).append((g,fl,su))
        out=[]
        for l in rng.sample(sorted(lam),len(lam)):
            Fe=feas(l)
            if not len(Fe): continue
            for g,b,su in lam[l]:
                x,y=(b+1,b) if su==1 else (b,b+1); G=Fe[(H[Fe[:,0],g]==x)&(H[Fe[:,1],g]==y)]
                out+=[('o',int(G[i][0]),int(G[i][1]),g,b,su) for i in rng.sample(range(len(G)),min(4,len(G)))]
            if len(out)>=2*maxn: break
        return rng.sample(out,min(maxn,len(out)))
    def clauseT(s,c,H):
        E=s.sl; u,v=c[1],c[2]; o=[]; g=-1
        if c[0]=='t': l=s.t
        else:
            _,u,v,g,b,su=c; l=E[g]-b if su==1 else 1-(E[g]-b); o=[l<=s.t,2*l>1]
        for i in range(len(E)):
            x,y=int(H[u,i]),int(H[v,i])
            if i==g or max(x,y)<1: continue
            o.append(E[i]==0 if max(x,y)==1 else E[i]<y+l*(x-y) if x!=y else E[i]<y)
        return z3.Or(o)
    def runTT(s,fi=None,maxit=3000,maxn=12,rng=random.Random(1)):
        H=s.H if fi is None else s.H[np.where(s.H[:,fi]==1)[0]]; s.S.push(); it=0; res=('MAXIT',None)
        if fi is not None: s.S.add(s.sl[fi]==1)
        while it<maxit:
            it+=1; r=s.S.check()
            if r==z3.unsat: res=('PROVED',None); break
            if r!=z3.sat: res=('UNKNOWN',None); break
            M=s.S.model(); sv,w,k=s.slacks(M); t=M.eval(s.t,model_completion=True).as_fraction(); I=s.findT(sv,t,H,maxn,rng) if len(H) else []
            if not I: res=('FAIL',([str(x) for x in w],str(k),str(t))); break
            for c in I: s.S.add(s.clauseT(c,H))
        s.S.pop(); s.it=it; return res
if __name__=='__main__':
    part,parts=int(sys.argv[2]),int(sys.argv[3])
    for i,l in enumerate(open(sys.argv[1])):
        if i%parts!=part: continue
        n,A,B=read(l); t=time.time(); L=AllT(n,A,B); r=L.runTT(); its=L.it; bad=[]
        for fi in range(len(L.I)):
            q=L.runTT(fi); its+=L.it
            if q[0]!='PROVED': bad.append((L.I[fi],q))
        print(i,n,pc(A[0]),'ineq',len(L.I),'T all faces',r[0],r[1] or '','T_f all faces','PROVED' if not bad else ('NOT',len(bad),bad[:2]),'its',its,round(time.time()-t,1),flush=True)

# Independent exact check of the refutation of Conjecture Peel (peel_REPORT.md). Only the instance DATA is taken from code/peel (parsed as text).
# Own code: ranks by subset DP, integer arithmetic only. For a common base v in the minimal face, Rule 1' applies iff min_{h(v)>0} h(p)/h(v)
# is attained by an h with h(v)=1. Rule 2 (relaxed: any weights l,m-l with remainder in Q) is an interval test, multiplied by 420=lcm(1..7).
# usage: peel_check.py case     case = nongam gam free single9 glue ctrl    (strict SBO of the pieces is tested by peel_sbo.cpp)
import re,sys,os,itertools,subprocess
import numpy as np
from fractions import Fraction as F
from splitlat_min import index_of
H=os.path.dirname(os.path.abspath(__file__)); P=H+'/../peel/'
def lst(fn,name): return eval(re.search(r'^'+name+r'\s*=\s*(\[[\d,\s]*\])',open(P+fn).read(),re.M).group(1))
pc=np.array([bin(i).count('1') for i in range(1<<15)])
def lines(s): L=[sum(1<<int(c) for c in x) for x in s.split()]; return [b for b in range(128) if pc[b]==3 and b not in L]
A7,B7=lines('012 034 135 236 456'),lines('013 245 236 146 056'); G1,G2=lines('012 034 135'),lines('245 236 146 056')
TA,TB=lst('refute.py','T8A'),lst('refute.py','T8B'); W8=[19,19,19,20,16,20,15,16]
U=lambda n,r:[b for b in range(1<<n) if pc[b]==r]
ds=lambda X,Y,s=7:[x|y<<s for x in X for y in Y]
def rank(M,n):   # independent sets by downward closure, then rank by DP (not the agent's max |S&b|)
    ind=np.zeros(1<<n,bool); ind[M]=True
    for e in range(n):
        S=np.arange(1<<n); up=S[(S>>e&1)==1]; ind[up^(1<<e)]|=ind[up]
    r=np.where(ind,pc[:1<<n],0)
    for e in range(n): S=np.arange(1<<n); up=S[(S>>e&1)==1]; r[up]=np.maximum(r[up],r[up^(1<<e)])
    return r
def run(name,n,M1,M2,w,k,rule2=True):
    N=1<<n; S=np.arange(N); Q=np.array(sorted(set(M1)&set(M2))); w=np.array(w); R=[rank(M1,n),rank(M2,n)]
    x=sum(((S>>i&1)*w[i] for i in range(n)),np.zeros(N,int)); assert x[-1]==k*R[0][-1]==k*R[1][-1]
    sl=np.concatenate([w]+[(r*k-x)[1:] for r in R]); assert sl.min()>=0       # p in Q
    X=np.array([[b>>i&1 for i in range(n)] for b in Q])
    HH=np.concatenate([X]+[np.array([(r-pc[S&b])[1:] for b in Q]) for r in R],axis=1).astype(np.int8)
    conn=[bool((r+r[::-1]>r[-1])[1:-1].all()) for r in R]
    mf=~((HH[:,sl==0]>0).any(1)); Q,X,HH=Q[mf],X[mf],HH[mf]; r1=0; lam=[]
    for h in HH:
        best={a:int(sl[h==a].min()) for a in set(h[h>0].tolist())}; l=min(F(s,a) for a,s in best.items()); lam.append(l); r1+=(1 in best and best[1]==l)
    fs={}                                                    # functionals x_e, 1-x(K)
    for e in range(n):
        if w[e]: fs.setdefault(int(w[e]),[]).append(('x',e,X[:,e]==1))
    for i,r in enumerate(R):
        for T in {int(S[r[S|(1<<e)]==1][-1]) for e in range(n)}:
            T=max(int(t) for t in S[r==1] if t&T==T)
            if k-x[T]>0: fs.setdefault(int(k-x[T]),[]).append((f'K{i+1}',T,np.array([(int(b)&T)==0 for b in Q])))
    m=min(fs); out=[]
    if rule2:
        for ty,T,ok in fs[m]:
            E=np.where(ok)[0]; C,ix=np.unique(HH[E],axis=1,return_inverse=True); s=np.full(C.shape[1],1<<40); np.minimum.at(s,ix.ravel(),sl); C=C.astype(np.int64); cnt=0
            for a in range(len(E)):
                d=C[a][None]-C[a:]; t=420*(s[None]-m*C[a:])       # need l*d <= t/420
                bad=((d==0)&(t<0)).any(1); q=np.where(d!=0,d,1)
                hi=np.where(d>0,t//q,420*m).min(1); lo=np.where(d<0,-((-t)//q),0)   # t divisible by |d| up to sl: use exact test below
                lo=np.where(d<0,t//q,0).max(1); assert ((t%q)==0).all()
                cnt+=int((~bad&(lo<=hi)&(lo<=420*m)&(hi>=0)).sum())
            out.append((ty,T,len(E),cnt))
    print(f"{name}: n={n} bases {len(M1)},{len(M2)} connected {conn} common {len(mf)} min face {len(Q)} | Rule 1' bases {r1} max amount {max(lam)} | m={F(m,k)} Rule 2 (f, eligible, pairs): {out if rule2 else [g[:2] for g in fs[m]]}",flush=True)
def simp(name,n,M1,M2,w,k,sx):
    q=set(M1)&set(M2); ok=all(b in q and c>0 for b,c in sx) and sum(c for _,c in sx)==k and all(sum(c for b,c in sx if b>>i&1)==w[i] for i in range(n))
    print(f'{name}: listed simplex ({len(sx)} bases): combination of p correct {ok}, index in saturation {index_of([[1]+[b>>i&1 for i in range(n)] for b,_ in sx])}',flush=True)
def sx(fn,key,occ=0):
    l=[z for z in open(P+'out/'+fn) if key in z][occ]; return [(int(a),int(b)) for a,b in re.findall(r"\((\d+), '(\d+)'\)",l)]
def free(A,B,n1,n2):   # free product, from its rank function r(S)=min over split -> bases: S∩E1 independent in A, S∩E2 spanning in B, |S|=r
    ra,rb=rank(A,n1),rank(B,n2); r=ra[-1]+rb[-1]
    return [s|t<<n1 for s in range(1<<n1) if ra[s]==pc[s] for t in range(1<<n2) if rb[t]==rb[-1] and pc[s]+pc[t]==r]
def sbo(M,n,parts=6):
    inp=f'{n} {len(M)} '+' '.join(map(str,M)); ps=[subprocess.Popen([os.environ['SBO'],str(i),str(parts)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) for i in range(parts)]
    for p in ps: p.stdin.write(inp); p.stdin.close()
    t=[list(map(int,p.stdout.read().split())) for p in ps]; t=[sum(z) for z in zip(*t)]; return f'{len(M)} bases, pairs {t[0]}, exchange failures {t[1]}, SBO failures {t[2]}'
if __name__=='__main__':
    c=sys.argv[1]; w,k=[108]*7+[7*x for x in W8],252
    if c=='nongam': M=ds(A7,TA),ds(B7,TB); run('non-gammoid sum',15,*M,w,k); simp('non-gammoid sum',15,*M,w,k,sx('refute_nongammoid_full.txt','saturated'))
    if c=='gam': M=ds(G1,TA),ds(G2,TB); run('gammoid sum',15,*M,w,k); simp('gammoid sum',15,*M,w,k,sx('refute_gammoid.txt','saturated'))
    if c=='free': run('connected free products',15,free(A7,TA,7,8),free(B7,TB,7,8),w,k)
    if c=='single9': M=lst('single9.py','A'),lst('single9.py','B'); run('n=9 r=4',9,*M,[4]+[3]*8,7); simp('n=9 r=4',9,*M,[4]+[3]*8,7,sx('single9.txt','saturated'))
    if c=='glue':
        T1,T2=lst('glue.py','T9A'),lst('glue.py','T9B'); W=[264,275,300,233,231,205,215,293]
        def sw(b,l):
            for a,c in l:
                if (b>>a^b>>c)&1: b^=1<<a|1<<c
            return b
        for i,(l,v) in enumerate([([(0,10)],[233,214,213,213,213,213,213]),([(3,10),(6,12)],[215,215,215,233,215,214,205])]):
            M=ds(A7,T1),[sw(b,l) for b in ds(B7,T2)]; run(f'glued {l}',15,*M,v+W,504); simp(f'glued {l}',15,*M,v+W,504,sx('glue.txt','links',i+1))
    if c=='ctrl':
        run('control U(3,7) + T8',15,ds(U(7,3),TA),ds(U(7,3),TB),w,k)
        run('P7 alone',7,A7,B7,[3]*7,7); run('T8 alone',8,TA,TB,W8,36); run('U(3,7)',7,U(7,3),U(7,3),[3]*7,7)
        K4=[b for b in U(6,3) if b not in (7,49,42,28)]; run('M(K4) x pairs',6,K4,[sum(1<<i for i in c) for c in itertools.product((0,3),(1,4),(2,5))],[1]*6,2)
    if c=='sbo':
        for nm,M,n in (('P7 M1',A7,7),('P7 M2',B7,7),('gam P7 M1',G1,7),('gam P7 M2',G2,7),('T8 M1',TA,8),('T8 M2',TB,8),('T8b M1',lst('glue.py','T9A'),8),('T8b M2',lst('glue.py','T9B'),8),('n9 M1',lst('single9.py','A'),9),('n9 M2',lst('single9.py','B'),9),('AG-free K4 control',[b for b in U(6,3) if b not in (7,49,42,28)],6)): print(nm,sbo(M,n),flush=True)
    if c=='sbofree':
        for nm,M in (('free product 1',free(A7,TA,7,8)),('free product 2',free(B7,TB,7,8))): print(nm,sbo(M,15),flush=True)

# Own exact point test of Property T, T_f, LC_f (peel2_REPORT 2), no z3, no code from code/peel2. SAMPLING over points, exact at each point.
# At p with slacks s_g (integers over k) and level m=min positive slack (times lam=num/den<=1): for each base pair (u,v) in the minimal face the set
# {t: m(t g(u)+(1-t)g(v))<=s_g} is an interval with rational ends; t is odd iff an active g has |g(u)-g(v)|=1, which forces t to be an end.
# T holds iff (t_odd,1/2] lies in W, t_odd = largest odd point <=1/2 (or all of [0,1/2] if none).  usage: t_check.py seed seconds file...
import sys,random,time
from collections import Counter
from peel_check import *
def system(n,M1,M2):
    N=1<<n; S=np.arange(N); Q=sorted(set(M1)&set(M2)); R=[rank(M1,n),rank(M2,n)]; col=[]; vec=[]
    for i in range(n): vec.append(([int(j==i) for j in range(n)],0)); col.append([b>>i&1 for b in Q])
    for r in R:
        for T in range(1,N):
            if all(T>>x&1 or r[T|1<<x]>r[T] for x in range(n)): vec.append(([-(T>>j&1) for j in range(n)],int(r[T]))); col.append([int(r[T])-int(pc[T&b]) for b in Q])
    return Q,np.array(col,dtype=np.int64).T,np.array([b for b,_ in vec]),np.array([c for _,c in vec])
L=60
def Tpoint(H,s,num=1,den=1,f=None):
    """returns (T holds, LC holds, 0 in W); H bases x ineqs, s integer slacks (any common scale)"""
    H=H[(H[:,s==0]==0).all(1)]; s=s*den; m=int(s[s>0].min())//den*num     # level m, integers
    if f is not None: H=H[H[:,f]==1]
    if not len(H): return False,False,False
    H=H[:,s>0]; s=s[s>0]
    H=np.unique(H,axis=0); iv=[]; odd=[]                                    # t in units 1/(L*m)
    for v in H:
        d=H-v; rhs=L*(s-m*v)                                                # t*m*d <= s-m*v ; tau=t*m*L
        q=np.where(d!=0,d,1); assert (rhs%q==0).all()
        z=rhs//q; bad=((d==0)&(rhs<0)).any(1); hi=np.where(d>0,z,L*m).min(1); lo=np.where(d<0,z,0).max(1)
        ok=~bad&(lo<=hi)&(hi>=0)&(lo<=L*m)
        for i in np.where(ok)[0]:
            l,h=max(0,int(lo[i])),min(L*m,int(hi[i]))
            iv.append((l,h))
            for t in {l,h}:
                if 0<t<L*m and ((np.abs(d[i])==1)&(z[i]==t)).any(): odd.append(min(t,L*m-t))
    iv=sorted(set(iv)|{(L*m-b,L*m-a) for a,b in iv}); half=L*m/2; zero=any(a==0 for a,_ in iv); to=max(odd,default=None)
    c=0 if to is None else to; T=(to is not None)                           # need (to,1/2] in W, or [0,1/2] in W
    if to is None:
        if not zero: return False,False,False
        T=True
    while 2*c<L*m:                                                          # extend coverage from c to 1/2
        if to is not None and c==to: nx=[b for a,b in iv if a<=c and b>c]    # W closed: points just right of c
        else: nx=[b for a,b in iv if a<=c and b>c]
        if not nx: T=False; break
        c=max(nx)
    return T,zero or to is not None,zero
def ctrl():
    K4=[b for b in U(6,3) if b not in (7,49,42,28)]; O=[sum(1<<i for i in c) for c in itertools.product((0,3),(1,4),(2,5))]
    Q,H,A,c=system(6,K4,O); print('M(K4) x pairs centroid (T, LC, single):',Tpoint(H,A@np.ones(6,int)+2*c))
    Q,H,A,c=system(7,A7,B7); s=A@np.full(7,3)+7*c; print('P7 centroid:',Tpoint(H,s))
def main(seed,sec,files):
    rng=random.Random(seed); P=[]
    for fn in files:
        for l in open(fn):
            l,_,sp=l.partition(' p '); a=list(map(int,l.split()))
            if fn.endswith('hard144.txt'):
                n=a[0]; M1=a[2:2+a[1]]; a=a[2+a[1]:]; M2=a[1:1+a[0]]; P.append((n,M1,M2,sp))
            else: n=a[0]; M1=a[2:2+a[1]]; a=a[2+a[1]:]; P.append((n,M1,a[1:1+a[0]],None))
    rng.shuffle(P); st=Counter(); t0=time.time(); sysm={}
    while time.time()-t0<sec:
        j=rng.randrange(len(P)); n,M1,M2,start=P[j]
        if j not in sysm:
            Q,H,A,c=system(n,M1,M2); sysm[j]=(Q,H,A,c,[None,-1])
            if start:                                                       # agent's blocked start point, if it rounds to an exact point of Q
                x=[F(z).limit_denominator(3000) for z in start.split()]; k=int(np.lcm.reduce([z.denominator for z in x])); p=np.array([int(z*k) for z in x])
                if sum(x)==int(pc[M1[0]]) and k<10**5 and (A@p+k*c).min()>=0 and (A@p+k*c)[H.max(0)==0].max(initial=0)==0: sysm[j][4][0]=(p,k); st['starts used']+=1
        Q,H,A,c,best=sysm[j]; X=np.array([[b>>i&1 for i in range(n)] for b in Q])
        def rnd(face=None):
            I=list(range(len(Q))) if face is None else face; q=rng.sample(I,min(len(I),rng.choice([3,4,5,6,8,12]))); w=np.array([rng.randint(1,30) for _ in q]); return w@X[q],int(w.sum())
        mode=rng.random()
        if mode<.6 and best[0] is not None: b,k=best[0]; w,k2=rnd(); e=rng.choice([3,8,20,60]); p,k=b*e*k2+w*k,(e+1)*k*k2
        elif mode<.8:                                                        # a face: bases vanishing on a random inequality
            g=rng.randrange(H.shape[1]); face=[i for i in range(len(Q)) if H[i,g]==0]
            if len(face)<3: continue
            p,k=rnd(face)
        else: p,k=rnd()
        g=int(np.gcd.reduce(np.append(p,k))); p,k=p//g,k//g; s=A@p+k*c; assert s.min()>=0
        if k>10**8 or all(int(x) in (0,k) for x in p): continue
        num,den=rng.choice([(1,1),(1,1),(9,10),(97,100)]); T,LC,z=Tpoint(H,s,num,den); st['points']+=1; st['faces']+=bool(((s==0)&(H.max(0)>0)).any())
        inv=float(F(k,int(s[s>0].min())))
        if not z:
            st['blocked']+=1; st['maxinv*100']=max(st['maxinv*100'],int(100*inv))
            if num==den: best[0]=(p,k)
        if not T: st['T FAILS']+=1; print('T FAILS',j,n,p.tolist(),k,num,den,flush=True)
        if num==den:
            m=s[s>0].min(); fs=[i for i in np.where(s==m)[0]]; f=rng.choice(fs); T,LC,z=Tpoint(H,s,1,1,f); st['Tf tests']+=1; st['Tf blocked']+=not z
            if not z and best[0] is None: best[0]=(p,k)
            if not T: st['Tf FAILS']+=1; print('Tf FAILS',j,n,p.tolist(),k,'f',f,flush=True)
            if not LC: st['LCf FAILS (kappa<=2 not shown)']+=1
    print('pairs used',len(sysm),dict(st),flush=True)
if __name__=='__main__':
    if sys.argv[1]=='ctrl': ctrl()
    else: main(int(sys.argv[1]),float(sys.argv[2]),sys.argv[3:])

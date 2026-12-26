# Own exact checks of convt_REPORT.md (no code from code/convt; only instance data). usage: convt_check.py f12 | levels | sum | r14 | ctrl | f4
# All inequalities: x_e, 1-x_e, r_i(S)-x(S) for ALL subsets S. Window arithmetic in Fractions/integers, own code.
import sys,json,itertools
from fractions import Fraction as F
from peel_check import rank,U,A7,B7
import numpy as np
D='../convt/instances/'
def transversal(sets,n):          # bases of the transversal matroid of a set system (matchings)
    c={0}
    for A in sets: c={S|1<<x for S in c for x in A if not S>>x&1}
    return sorted(c)
def cons(n,M1,M2,w,k):            # distinct inequalities on the common bases of the minimal face, slack scaled by k
    N=1<<n; pc=np.array([bin(i).count('1') for i in range(N)]); S=np.arange(N); Q=np.array(sorted(set(M1)&set(M2)))
    x=sum(((S>>i&1)*int(w[i]) for i in range(n)),np.zeros(N,dtype=np.int64)); X=np.array([[b>>i&1 for i in range(n)] for b in Q]); w=np.array(w,dtype=np.int64)
    G=[X,1-X]; s=[w,k-w]
    for M in (M1,M2):
        r=rank(M,n); assert x[-1]==k*r[-1]; G.append(np.array([(r-pc[S&b])[1:] for b in Q])); s.append((r*k-x)[1:])
    G=np.concatenate(G,1); s=np.concatenate(s); assert s.min()>=0 and G.min()>=0; mf=(G[:,s==0]==0).all(1); G=G[mf]; Q=Q[mf]; keep=G.max(0)>0; G=G[:,keep]; s=s[keep]
    d={}
    for j in range(G.shape[1]): v=tuple(G[:,j].tolist()); d[v]=min(d.get(v,1<<62),int(s[j]))
    return [int(b) for b in Q],np.array(list(d),dtype=np.int64),np.array(list(d.values()),dtype=np.int64)   # rows = inequalities
def windows(G,s,mu,E):            # mu=F(level*k): list (a,b,lo,hi,diffs tight at lo, diffs tight at hi), a,b in E
    P,q=mu.numerator,mu.denominator; out=[]                                 # condition P*(t gu+(1-t) gv) <= q*s
    sq=[q*int(z) for z in s]
    for a in E:
        for b in E:
            u,v=G[:,a],G[:,b]; d=u-v; rhs=q*s-P*v
            if ((d==0)&(rhs<0)).any() or ((d>0)&(rhs<0)).any() or ((d<0)&(rhs<P*d)).any(): continue
            lo,hi=F(0),F(1)
            for di,ri in set(zip(d.tolist(),rhs.tolist())):
                if di>0: hi=min(hi,F(ri,P*di))
                elif di<0: lo=max(lo,F(ri,P*di))
            if lo>hi: continue
            T=[sorted({abs(di) for di,ri in zip(d.tolist(),rhs.tolist()) if di and F(ri,P*di)==t}) for t in (lo,hi)]
            out.append((a,b,lo,hi,T[0],T[1]))
    return out
def prop(W):                      # (T holds, single base feasible, #odd points)
    iv=sorted({(l,h) for _,_,l,h,_,_ in W}|{(1-h,1-l) for _,_,l,h,_,_ in W}); odd=set()
    for _,_,l,h,A,B in W:
        for t,Z in ((l,A),(h,B)):
            if 0<t<1 and 1 in Z: odd.add(min(t,1-t))
    single=any(l==0 for l,_ in iv); to=max(odd,default=None)
    if to is None and not single: return False,False,0
    c=F(0) if to is None else to
    while c<F(1,2):
        nx=[h for l,h in iv if l<=c and h>c]
        if not nx: return False,single,len(odd)
        c=max(nx)
    return True,single,len(odd)
sup={0:'a',1:'b',2:'c',3:'d',10:'e',11:'g',4:'ab',6:'cd',8:'dg',5:'bde',7:'ace',9:'bcg'}
M1=transversal([[x for x in sup if c in sup[x]] for c in 'abcdeg'],12); M2=[sum(1<<i for i in c) for c in itertools.product(*[(i,i+6) for i in range(6)])]
w=[35,29,36,33,29,29,29,35,28,31,35,35]
st=lambda b:' '.join(str(i) for i in range(20) if b>>i&1)
def fast(G,s,mu,E):               # same as prop(windows(...)), vectorised; t in units 1/(L*P), L=420 divides by all differences <=7
    P,q=mu.numerator,mu.denominator; L=420; E=list(E); H=np.unique(G[:,E].T,axis=0) if E else None
    if H is None: return False,False,0
    U=L*P; iv=set(); odd=set()
    for v in H:
        d=H-v; assert np.abs(d).max()<=7; rhs=L*(q*s-P*v); z=rhs//np.where(d!=0,d,1)
        ok=~((d==0)&(rhs<0)).any(1); hi=np.minimum(np.where(d>0,z,U).min(1),U); lo=np.maximum(np.where(d<0,z,0).max(1),0); ok&=lo<=hi
        for i in np.where(ok)[0]:
            l,h=int(lo[i]),int(hi[i]); iv|={(l,h),(U-h,U-l)}; one=np.abs(d[i])==1
            for t in {l,h}:
                if 0<t<U and (one&(z[i]==t)).any(): odd.add(min(t,U-t))
    single=any(l==0 for l,_ in iv); to=max(odd,default=None)
    if to is None and not single: return False,False,0
    c=to or 0
    while 2*c<U:
        nx=[h for l,h in iv if l<=c and h>c]
        if not nx: return False,single,len(odd)
        c=max(nx)
    return True,single,len(odd)
def Sprime(G,s,k,nl=17):          # S' with f any of the inequalities; lower levels sampled at multiples of 1/nl
    seen=None
    for mu in sorted({int(z) for z in s if 0<z<k}):
        if not fast(G,s,F(mu),range(G.shape[1]))[0]: return False,mu,'T fails'
        for f in [j for j in range(len(s)) if s[j]==mu]:
            if fast(G,s,F(mu),[a for a in range(G.shape[1]) if G[f,a]==1])[0]:
                z=fast(G,s,F(mu),range(G.shape[1]))
                low='all levels (a single base works)' if z[1] else all(fast(G,s,F(mu*j,nl),range(G.shape[1]))[0] for j in range(1,nl))
                return True,mu,low
    return False,None,'no f'
def parse(l):
    a,p=l.split('|')[-1].split(' p '); a=list(map(int,a.split())); n=a[0]; A=a[2:2+a[1]]; a=a[2+a[1]:]; return n,A,a[1:1+a[0]],p.split()
if __name__=='__main__':
    c=sys.argv[1]
    if c=='f12':
        Q,G,s=cons(12,M1,M2,w,64); m=int(s.min()); fs=[j for j in range(len(s)) if s[j]==m]; print('bases',len(M1),len(M2),'common',len(Q),'inequalities',len(s),'m',F(m,64),'attained by',len(fs),'function(s); equals x8:',[all(G[f,a]==(Q[a]>>8&1) for a in range(len(Q))) for f in fs])
        for f in fs:
            E=[a for a in range(len(Q)) if G[f,a]==1]; W=windows(G,s,F(m),E); print('f-bases',len(E),'feasible pairs',len(W),'(T_f, single, odd)',prop(W))
            for a,b,l,h,A,B in W:
                if l+h>1 or (l+h==1 and a<b): print('  ',st(Q[a]),'|',st(Q[b]),'| [%s, %s] diffs %s %s'%(l,h,A,B))
        print('T over all bases at m:',prop(windows(G,s,F(m),range(len(Q))))); print("S':",Sprime(G,s,64))
        for a in range(len(Q)):
            lam=min(F(int(s[j]),int(G[j,a])) for j in range(len(s)) if G[j,a]); 
            if lam>=m and any(G[j,a]==1 and s[j]==lam for j in range(len(s))): print("Rule 1' base",st(Q[a]),'amount',lam/64)
    if c=='ctrl':
        K4=[b for b in U(6,3) if b not in (7,49,42,28)]; O=[sum(1<<i for i in c) for c in itertools.product((0,3),(1,4),(2,5))]
        for nm,n,A,B,p,k in (('M(K4) x pairs centroid',6,K4,O,[1]*6,2),('P7 centroid',7,A7,B7,[3]*7,7)):
            Q,G,s=cons(n,A,B,p,k); m=int(s[s>0].min()); print(nm,'T_f per f:',[prop(windows(G,s,F(m),[a for a in range(len(Q)) if G[f,a]==1]))[0] for f in range(len(s)) if s[f]==m],"S'",Sprime(G,s,k))
    if c=='sum':                 # F12 + (V8,V8), point (p,1/2): exact window intersection, inequalities of a sum = sums g1+g2
        cd=[{0,1,2,3},{0,1,4,5},{2,3,4,5},{2,3,6,7},{4,5,6,7}]; V=[b for b in U(8,4) if {i for i in range(8) if b>>i&1} not in cd]
        Q,G,s=cons(12,M1,M2,w,64); m=int(s.min()); f=[j for j in range(len(s)) if s[j]==m][0]; W1=windows(G,s,F(m),[a for a in range(len(Q)) if G[f,a]==1])
        Q2,G2,s2=cons(8,V,V,[32]*8,64); print('V8',len(V),'min slack part 2',s2.min()); W2=windows(G2,s2,F(m),range(len(Q2))); feas=odd=0
        for a,b,l,h,_,_ in W1:
            d1=G[:,a]-G[:,b]; r1=s-m*G[:,b]
            for a2,b2,l2,h2,_,_ in W2:
                L,H=max(l,l2),min(h,h2)
                if L>H: continue
                feas+=1; odd+=(L==0 or H==1)
                for t in {L,H}:
                    if 0<t<1:
                        z=lambda d,r:{0}|set(d[(t.numerator*m*d)==r*t.denominator].tolist())
                        d2=G2[:,a2]-G2[:,b2]; odd+=any(abs(x+y)==1 for x in z(d1,r1) for y in z(d2,s2-m*G2[:,b2]))
        print('sum: ordered feasible pairs',feas,'odd or single',odd)
    if c=='r14':
        for q in json.load(open(D+'r14.json')):
            n,k=q['n'],q['k']; T=[[[x for x in range(n) if A>>x&1] for A in q[t]] for t in ('T1','T2')]; A,B=(transversal(t,n) for t in T); Q,G,s=cons(n,A,B,q['w'],k); r1=0; big=0; m=int(s.min())
            for a in range(len(Q)):
                g=G[:,a]; nz=g>0; lam=min(F(int(x),int(y)) for x,y in zip(s[nz],g[nz])); r1+=any(y==1 and x==lam for x,y in zip(s.tolist(),g.tolist())); big+=lam>=m
            print('n',n,'common',len(Q),"Rule 1' bases",r1,'removable at m',big,'min slack>0',m>0,flush=True)
    if c=='f4':
        for l in open(D+sys.argv[2]):
            if ' p ' not in l: continue
            n,A,B,p=parse(l); print(n,len(A),len(B),p[:4],'...',len(p))
    if c=='sprime':              # own S' test: seed part parts seconds. blocked points near the start points of the 144 hard pairs, plus r14 points
        import random,time
        part,parts,sec=map(int,sys.argv[2:5]); rng=random.Random(part); t0=time.time(); st={'points':0,'blocked':0,'LCf false, S ok':0,'S fails':0}
        J=[]
        for l in open('../peel2/hard144.txt'):
            a,_,sp=l.partition(' p '); a=list(map(int,a.split())); n=a[0]; A=a[2:2+a[1]]; a=a[2+a[1]:]; J.append((n,A,a[1:1+a[0]],[F(z).limit_denominator(3000) for z in sp.split()]))
        for i,(n,A,B,x) in enumerate(J):
            if i%parts!=part or time.time()-t0>sec: continue
            Q=sorted(set(A)&set(B)); k=int(np.lcm.reduce([z.denominator for z in x])); r=bin(A[0]).count('1'); cand=[]
            if sum(x)==r and k<10**5: cand.append(([int(z*k) for z in x],k))
            X=np.array([[b>>e&1 for e in range(n)] for b in Q])
            for _ in range(2):
                q=rng.sample(range(len(Q)),min(len(Q),6)); cw=np.array([rng.randint(1,12) for _ in q]); y=cw@X[q]; k2=int(cw.sum())
                if cand and rng.random()<.8: p,k1=cand[0]; e=rng.choice([8,20]); cand.append(([a*e*k2+int(b)*k1 for a,b in zip(p,y)],(e+1)*k1*k2))
                else: cand.append((y.tolist(),k2))
            for p,k in cand:
                try: Q1,G,s=cons(n,A,B,p,k)
                except AssertionError: continue
                if not len(s) or int(s.min())>=k: continue
                m=int(s.min()); W=fast(G,s,F(m),range(len(Q1))); z=Sprime(G,s,k,5); st['points']+=1; st['blocked']+=not W[1]
                lcf=all(fast(G,s,F(m),[a for a in range(len(Q1)) if G[f,a]==1])[0] for f in range(len(s)) if s[f]==m)
                if z[0] and not lcf: st['LCf false, S ok']+=1
                if not z[0] or z[2] is False: st['S fails']+=1; print('S FAILS',i,p,k,z,flush=True)
        print(part,st,'last pair index reached in',round(time.time()-t0),'s',flush=True)
    if c=='sprime14':
        for q in json.load(open(D+'r14.json')):
            n,k=q['n'],q['k']; T=[[[x for x in range(n) if A>>x&1] for A in q[t]] for t in ('T1','T2')]; A,B=(transversal(t,n) for t in T); Q,G,s=cons(n,A,B,q['w'],k); print("n=14: S'",Sprime(G,s,k,9),'m',int(s.min()),flush=True)
    if c=='same':                 # fast == slow on F12 and controls, many levels
        K4=[b for b in U(6,3) if b not in (7,49,42,28)]; O=[sum(1<<i for i in z) for z in itertools.product((0,3),(1,4),(2,5))]; nt=0
        for n,A,B,p,k in ((12,M1,M2,w,64),(6,K4,O,[1]*6,2),(7,A7,B7,[3]*7,7)):
            Q,G,s=cons(n,A,B,p,k); m=int(s.min())
            for j in (5,7,8,9,10):
                for E in [range(len(Q))]+[[a for a in range(len(Q)) if G[f,a]==1] for f in range(0,len(s),max(1,len(s)//6))]:
                    x,y=prop(windows(G,s,F(m*j,8),E)),fast(G,s,F(m*j,8),E); assert x==y,(n,j,x,y); nt+=1
        print('fast == slow in',nt,'cases')

"""For a point p of B(M) (p outside all small gammoids of M): run through random vertices of the transportation polytope p -> r unit bins;
each gives a transversal matroid N with p in B(N).  Pair (M,N): p in B(M) cap B(N).  Test V at p exactly (vmain eval)."""
import sys,json,itertools,random,subprocess,z3,math
import numpy as np
from fractions import Fraction as Fr
from scipy.optimize import linprog
def forests(p,r,cnt,rng):
    n=len(p); seen=set(); A=np.zeros((n+r,n*r))
    for i in range(n):
        for j in range(r): A[i,i*r+j]=1; A[n+j,i*r+j]=1
    b=np.array([float(x) for x in p]+[1]*r)
    for _ in range(cnt):
        c=np.array([rng.gauss(0,1) for _ in range(n*r)]); x=linprog(c,A_eq=A,b_eq=b,bounds=(0,None),method='highs').x
        s=tuple(sorted(sum(1<<i for i in range(n) if x[i*r+j]>1e-9) for j in range(r)))
        if s not in seen: seen.add(s); yield s
def trans(sets,n,r):
    B={0}
    for s in sets: B={b|1<<i for b in B for i in range(n) if s>>i&1 and not b>>i&1}
    return sorted(B)
def weights(V,p):
    s=z3.Solver(); w=[z3.Real('w%d'%i) for i in range(len(V))]
    for x in w: s.add(x>=0)
    s.add(z3.Sum(w)==1)
    for j in range(len(p)): s.add(z3.Sum([w[i] for i in range(len(V)) if V[i]>>j&1]+[z3.RealVal(0)])==z3.RealVal(str(p[j])))
    if s.check()!=z3.sat: return None
    m=s.model(); W=[m.eval(x,model_completion=True) for x in w]; d=math.lcm(*[x.denominator_as_long() for x in W]); return [x.numerator_as_long()*(d//x.denominator_as_long()) for x in W]
def run(M,n,r,p,cnt,rng):
    st=dict(pairs=0,notinQ=0,Vfail=0); worst=(9,None); Ms=set(M)
    for s in forests(p,r,cnt,rng):
        N=trans(s,n,r); V=[b for b in M if b in set(N)]; w=weights(V,p)
        if w is None: st['notinQ']+=1; continue
        o=subprocess.run(['./vmain','eval','1','0'],input=' '.join(map(str,[n,len(M),*M,len(N),*N,*w]))+'\n',capture_output=True,text=True).stdout
        if 'f=' not in o: st['skip']=st.get('skip',0)+1; continue
        f=float(o.split('f=')[1].split()[0]); st['pairs']+=1
        if f<0: st['Vfail']+=1; print('V FAILS',s,[str(x) for x in p],o)
        if f<worst[0]: worst=(f,s)
    return st,worst
if __name__=='__main__':
    rng=random.Random(1)
    # control: M(K4), centroid
    K4=[b for b in (sum(1<<i for i in c) for c in itertools.combinations(range(6),3)) if b not in (0b010101^0,)]
    E=[(0,1),(2,3),(0,2),(1,3),(0,3),(1,2)]
    tri=[sum(1<<i for i in c) for c in itertools.combinations(range(6),3) if len({x for i in c for x in E[i]})==3]
    K4=[b for b in (sum(1<<i for i in c) for c in itertools.combinations(range(6),3)) if b not in tri]
    print('control',run(K4,6,3,[Fr(1,2)]*6,40,rng))
    for fn in sys.argv[1:]:
        for L in open(fn):
            try: f=json.loads(L)
            except Exception: continue
            if f['res']!='stuck': continue
            n,r=f['n'],f['r']; M=[b for b in (sum(1<<i for i in c) for c in itertools.combinations(range(n),r)) if b not in f['X']]
            print(fn,f['nX'],run(M,n,r,[Fr(x) for x in f['p']],150,rng),flush=True)

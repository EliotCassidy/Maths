"""Is a family V of 0/1 vectors the set of common bases of a matroid (an SBO matroid) on r pairs? SAT with lazily added SBO clauses."""
import itertools,sys,time
from multiprocessing import Pool
from pysat.solvers import Cadical153
def setup(r):
    E=range(2*r); S=[sum(1<<e for e in c) for c in itertools.combinations(E,r)]; ix={s:i+1 for i,s in enumerate(S)}; C=[]
    for A in S:
        for B in S:
            if A==B: continue
            bs=[b for b in E if B>>b&1 and not A>>b&1]
            for a in E:
                if A>>a&1 and not B>>a&1: C.append([-ix[A],-ix[B]]+[ix[A^1<<a^1<<b] for b in bs])
    return S,ix,C
CACHE={}
def sbo_fail(A,B,bases,r):
    """None if a strong bijection exists, else the exchange sets that are not bases"""
    a=[1<<e for e in range(2*r) if A>>e&1 and not B>>e&1]; b=[1<<e for e in range(2*r) if B>>e&1 and not A>>e&1]; k=len(a)
    def go(i,cur,used):
        if i==k: return True
        for j in range(k):
            if not used>>j&1:
                new=[X^a[i]^b[j] for X in cur]
                if all(X in bases for X in new) and go(i+1,cur+new,used|1<<j): return True
        return False
    if go(0,[A],0): return None
    out=set()
    for s in range(1,k):
        for x in itertools.combinations(a,s):
            for y in itertools.combinations(b,s):
                X=A^sum(x)^sum(y)
                if X not in bases: out.add(X)
    return out
def test(arg):
    V,r,lim=arg; t0=time.time()
    if r not in CACHE: CACHE[r]=setup(r)
    S,ix,C=CACHE[r]; s=Cadical153(bootstrap_with=C); W=set(V)
    for X in range(1<<r):
        m=sum(1<<(2*i+(X>>i&1)) for i in range(r)); s.add_clause([ix[m] if X in W else -ix[m]])
    if not s.solve(): return 'no matroid',None,0
    it=0
    while time.time()-t0<lim:
        bases={S[i-1] for i in s.get_model() if i>0}; bad=0; L=sorted(bases)
        for i,A in enumerate(L):
            for B in L[i+1:]:
                z=sbo_fail(A,B,bases,r)
                if z is not None: s.add_clause([-ix[A],-ix[B]]+[ix[X] for X in z]); bad+=1
                if bad>=40: break
            if bad>=40: break
        if not bad: return 'SBO',L,it
        it+=1
        if not s.solve(): return 'matroid, not SBO',None,it
    return 'undecided',None,it
if __name__=="__main__":
    from collections import Counter
    r=int(sys.argv[2]); L=[tuple(map(int,l.split())) for l in open(sys.argv[1])]; L=[l for l in L if l][:int(sys.argv[3])]
    with Pool(4) as P: R=P.map(test,[(V,r,float(sys.argv[4])) for V in L],chunksize=2)
    print(sys.argv[1],Counter(x[0] for x in R),"rounds",max(x[2] for x in R))
    for V,x in zip(L,R):
        if x[0]!='no matroid': print(x[0],*V);
        if x[0]=='SBO': print('bases',*x[1])

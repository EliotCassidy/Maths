"""Pure set-system version of (I): families T of 2/3-subsets of [n] with a positive solution of x(K)=1.
Face lattice of P=conv chi(T) (faces <-> closed subsets).  Look for: span(T) non-regular, P not a simplex,
every proper face regular  (= counterexample to the pure version of (I))."""
import sys, random, itertools
import numpy as np
from scipy.optimize import linprog
from k4f_lib import equimodular

def is_face(vecs, A):
    m,n=vecs.shape
    # variables g (n), t ; maximize t
    Aeq=[list(vecs[i])+[0] for i in A] or None
    beq=[0]*len(A) or None
    Aub=[list(vecs[i])+[1] for i in range(m) if i not in A]
    bub=[0]*len(Aub)
    if not Aub: return True
    res=linprog(c=[0]*n+[-1],A_ub=Aub,b_ub=bub,A_eq=Aeq,b_eq=beq,bounds=[(-10,10)]*n+[(None,1)],method='highs')
    return res.status==0 and -res.fun>1e-7

def faces(vecs):
    m=len(vecs); out=[]
    for k in range(0,m):
        for A in itertools.combinations(range(m),k):
            if is_face(vecs,set(A)): out.append(A)
    return out

def bad(vecs,A):
    if not A: return False
    return not equimodular([list(vecs[i]) for i in A])

def positive_sol(vecs):
    m,n=vecs.shape
    res=linprog(c=[0]*n,A_eq=vecs,b_eq=[1]*m,bounds=[(1e-3,None)]*n,method='highs')
    return res.status==0

if __name__=="__main__":
    random.seed(int(sys.argv[1])); N=int(sys.argv[2])
    found=0; tested=0
    for it in range(N):
        n=random.randint(5,8)
        m=random.randint(n-2,n+2)
        allsets=[s for k in (2,3) for s in itertools.combinations(range(n),k)]
        T=random.sample(allsets,m)
        # antichain
        if any(set(a)<set(b) for a in T for b in T): continue
        vecs=np.array([[1 if v in K else 0 for v in range(n)] for K in T])
        if np.linalg.matrix_rank(vecs)==m: continue      # want non-simplicial
        if not positive_sol(vecs): continue
        if not bad(vecs,range(m)): continue
        tested+=1
        F=faces(vecs)
        if all(not bad(vecs,A) for A in F):
            found+=1
            print("PURE_COUNTEREX n=%d"%n, T, "rank",np.linalg.matrix_rank(vecs),flush=True)
    print("tested",tested,"found",found)

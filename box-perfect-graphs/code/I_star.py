"""(*) : d full support, |d| non-constant; Q = family of zero-sum 2/3-subsets spanning d^perp, |Q| >= |D|
(i.e. linearly dependent). Claim: exists u with |d| non-constant on D-u and rank{K in Q: u not in K} = |D|-2.
Exhaustive over small cases: all d in {+-1,+-2,+-3}^n up to symmetry (n<=6), all minimal 'just dependent' Q?
Here: random subfamilies + exhaustive for n<=5."""
import sys, random, itertools
import numpy as np
from collections import Counter

def check(n,d,T):
    vecs=np.array(T)
    for u in range(n):
        du=[d[k] for k in range(n) if k!=u]
        if len(set(abs(x) for x in du))==1: continue
        A=[i for i in range(len(T)) if T[i][u]==0]
        if A and np.linalg.matrix_rank(vecs[A])==n-2: return u
    return None

if __name__=='__main__':
  mode=sys.argv[1]
  cnt=Counter()
  if mode=='exh':
      n=int(sys.argv[2])
      seen=set()
      for d in itertools.product([1,-1,2,-2,3,-3],repeat=n):
          if d[0]<0: continue
          key=tuple(sorted(d))
          if key in seen: continue
          seen.add(key)
          if len(set(abs(x) for x in d))==1: continue
          allv=[v for v in itertools.product([0,1],repeat=n) if 2<=sum(v)<=3 and sum(a*b for a,b in zip(v,d))==0]
          if len(allv)<n: continue
          A=np.array(allv)
          # enumerate subfamilies of size n (dependent, minimal size) and n+1 spanning d^perp
          for m in (n,n+1):
              for T in itertools.combinations(allv,m):
                  vecs=np.array(T)
                  if np.linalg.matrix_rank(vecs)<n-1: continue
                  cnt['tested']+=1
                  if check(n,d,T) is None:
                      cnt['fail']+=1
                      if cnt['fail']<=10: print("FAIL",d,[[k for k in range(n) if v[k]] for v in T])
  else:
      rng=random.Random(int(sys.argv[2])); N=int(sys.argv[3])
      for it in range(N):
          n=rng.randint(5,10)
          d=[rng.choice([1,1,2,3,-1,-1,-2,-3,4,-4,5]) for _ in range(n)]
          if len(set(abs(x) for x in d))==1: continue
          allv=[v for v in itertools.product([0,1],repeat=n) if 2<=sum(v)<=3 and sum(a*b for a,b in zip(v,d))==0]
          if len(allv)<n: continue
          for rep in range(10):
              m=rng.randint(n,min(len(allv),n+5))
              T=rng.sample(allv,m)
              if np.linalg.matrix_rank(np.array(T))<n-1: continue
              cnt['tested']+=1
              if check(n,d,T) is None:
                  cnt['fail']+=1
                  if cnt['fail']<=10: print("FAIL",d,[[k for k in range(n) if v[k]] for v in T])
  print(cnt)

"""general two-base rule (Rule 2*): common bases u,v in the minimal face, l,q>0, inequalities a,b vanishing at the remainder, |det|=1.
find(Q,sl,H): first instance (exact integers) or None after exhausting all pairs.  Inequalities are deduplicated by their slack vector."""
import numpy as np
def find(Q,sl,H,order=None,count=False):
    good=[i for i in range(len(Q)) if not (H[i][sl==0]>0).any()]; H=H[good]; keep=(H>0).any(0)&(sl>0); sl=sl[keep]; H=H[:,keep]
    _,ix=np.unique(np.vstack([sl[None,:],H]).T,axis=0,return_index=True); sl=sl[ix]; H=H[:,ix].astype(np.int64); N=len(good); cnt=0
    idx=np.arange(N) if order is None else np.random.default_rng(order).permutation(N)
    for x in range(N):
        for y in range(x):
            u,v=H[idx[x]],H[idx[y]]; r=np.where((u>0)|(v>0))[0]
            # keep only Pareto candidates: unique (u,v) types with their smallest slack
            T={}
            for i in r:
                t=(int(u[i]),int(v[i])); s=int(sl[i])
                if t not in T or s<T[t]: T[t]=s
            L=[(a,b,s) for (a,b),s in T.items()]
            for i in range(len(L)):
                for j in range(i):
                    a,b,s=L[i]; c,d,t=L[j]; D=a*d-b*c
                    if abs(D)!=1: continue
                    l=(s*d-t*b)*D; q=(a*t-c*s)*D
                    if l>=0 and q>=0 and all(l*e+q*f<=z for e,f,z in L):
                        if not count: return Q[good[idx[x]]],Q[good[idx[y]]],l,q,(a,b,s),(c,d,t)
                        cnt+=1
    return cnt if count else None

"""Classify circuits (minimal linear dependencies) of tight clique vectors in full-support faces."""
import sys, random, itertools
from collections import Counter
from I_explore import *

def circuits(vecs, maxk=8):
    m=len(vecs); out=[]
    A=np.array(vecs,dtype=float)
    def r(idx): return np.linalg.matrix_rank(A[list(idx)])
    indep_cache={}
    for k in range(2,min(m,maxk)+1):
        for sub in itertools.combinations(range(m),k):
            if r(sub)==k-1 and all(r(sub[:i]+sub[i+1:])==k-1 for i in range(k)):
                out.append(sub)
    return out

def is_square(Ks):
    if len(Ks)!=4: return False
    for a,b,c,d in [(0,1,2,3),(0,2,1,3),(0,3,1,2)]:
        # Ka+Kb = Kc+Kd as multisets? sets are 0/1 so check vector sums
        if sorted(list(Ks[a])+list(Ks[b]))==sorted(list(Ks[c])+list(Ks[d])): return True
    return False

if __name__=="__main__":
    random.seed(int(sys.argv[1])); N=int(sys.argv[2]); mode=sys.argv[3]
    cnt=Counter(); ex={}
    mins=[l.split()[0] for m in (6,8,10) for l in open("../data/k4f_minimal_%d.txt"%m)]
    for it in range(N):
        if mode=='ext':
            s=random.choice(mins[:7]); n0,a0=g6_decode(s)
            r=random_k4f_perfect_ext(n0,a0,random.randint(1,3))
            if r is None: continue
            n,adj=r
        else:
            n=random.randint(7,10)
            while True:
                p=random.uniform(0.25,0.5)
                n,adj=from_edges(n,[(u,v) for u in range(n) for v in range(u+1,n) if random.random()<p])
                if is_connected(n,adj) and is_k4free(n,adj) and is_perfect(n,adj): break
        st,info,Q=analyse(n,adj,open('/dev/null','w'))
        for cl,(T,bad,simp) in info.items():
            if simp or len(T)>14: continue
            vecs=[[(Q[c]>>v)&1 for v in range(n)] for c in T]
            for circ in circuits(vecs):
                Ks=[frozenset(v for v in range(n) if Q[T[i]]>>v&1) for i in circ]
                key=(len(circ),'sq' if is_square(Ks) else 'other', 'bad' if bad else 'good')
                cnt[key]+=1
                if key[1]=='other' and key not in ex: ex[key]=(g6_encode(n,adj),[''.join(map(str,sorted(K))) for K in Ks])
    for k,v in sorted(cnt.items()): print(k,v)
    for k,v in ex.items(): print(k,v)

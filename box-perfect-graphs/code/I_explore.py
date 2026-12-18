"""Explore statement (I): full-support faces, their tight sets, badness, simpliciality, lattice.
For each graph: list all full-support clique faces (closed tight sets), find non-simplicial bad faces,
and check (H1): every non-simplicial bad face has a bad face directly above it (cover in the face lattice)."""
import sys, random, itertools
import numpy as np
from fractions import Fraction
from conjK_lib import *

def rank(M):
    return 0 if len(M)==0 else np.linalg.matrix_rank(np.array(M,dtype=float))

def faces_full(n, adj, S, Q):
    nS=len(S); tight=[]
    for q in Q:
        b=0
        for i,s in enumerate(S):
            if popcount(s&q)==1: b|=1<<i
        tight.append(b)
    full=(1<<nS)-1; allV=(1<<n)-1
    seen={}; stack=[full] + [tight[c] for c in range(len(Q))]
    # closed sets: intersections of tight[c]
    res={}
    stack=[tight[c] for c in range(len(Q))]
    while stack:
        vs=stack.pop()
        T=tuple(c for c in range(len(Q)) if tight[c]&vs==vs)
        cl=full
        for c in T: cl&=tight[c]
        if cl in res or cl==0: continue
        U=0;x=cl
        while x:
            b=x&-x; U|=S[b.bit_length()-1]; x^=b
        res[cl]=(T, U==allV)
        for c in range(len(Q)):
            if c in T: continue
            sub=cl&tight[c]
            if sub and sub not in res: stack.append(sub)
    return res

def analyse(n, adj, out):
    S=stable_masks(n,adj); Q=maximal_cliques(n,adj)
    F=faces_full(n,adj,S,Q)
    info={}
    for cl,(T,fs) in F.items():
        if not fs: continue
        M=[[(Q[c]>>v)&1 for v in range(n)] for c in T]
        bad = not equimodular(M) if T else False
        simp = rank(M)==len(T)
        info[cl]=(T,bad,simp)
    stats=dict(bad=0,nonsimp_bad=0,maxbad_nonsimp=0,H1fail=0)
    for cl,(T,bad,simp) in info.items():
        if not bad: continue
        stats['bad']+=1
        above=[c2 for c2 in info if c2!=cl and c2&cl==cl]
        badabove=[c2 for c2 in above if info[c2][1]]
        if not simp:
            stats['nonsimp_bad']+=1
            if not badabove:
                stats['maxbad_nonsimp']+=1
                out.write("COUNTEREX_I %s T=%s\n"%(g6_encode(n,adj),[bin(Q[c]) for c in T]))
            else:
                # covers: above faces with no face strictly between
                covers=[c2 for c2 in above if not any(c3!=c2 and c3&cl==cl and c2&c3==c3 and c3!=cl for c3 in above)]
                if not any(info[c][1] for c in covers):
                    stats['H1fail']+=1
                    out.write("H1FAIL %s\n"%g6_encode(n,adj))
    return stats, info, Q

if __name__=="__main__":
    seed=int(sys.argv[1]); N=int(sys.argv[2])
    random.seed(seed)
    mins=[l.split()[0] for m in (6,8,10) for l in open("../data/k4f_minimal_%d.txt"%m)]
    tot={}
    for it in range(N):
        s=random.choice(mins[:7] if random.random()<0.6 else mins)
        n0,a0=g6_decode(s)
        r=random_k4f_perfect_ext(n0,a0,random.randint(1,3 if n0<10 else 2))
        if r is None: continue
        n,adj=r
        st,_,_=analyse(n,adj,sys.stdout)
        for k,v in st.items(): tot[k]=tot.get(k,0)+v
    print(tot)

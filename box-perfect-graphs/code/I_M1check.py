"""Sanity check of Lemma M1 on graphs: for every maximal bad full-support face F, every bad circuit d of lin F
(circuit = minimal support kernel vector, bad = |d| non-constant on support) has |supp d| = rank(T_F)+1."""
import itertools, random, sys
import numpy as np, sympy as sp
from conjK_lib import *
def kernel_circuits(M,n):
    out=[]
    A=sp.Matrix(M)
    for k in range(2,n+1):
        for S in itertools.combinations(range(n),k):
            if any(set(c)<=set(S) for c,_ in out): continue
            ns=A[:,list(S)].nullspace()
            if len(ns)==1 and all(x!=0 for x in ns[0]): out.append((S,ns[0]))
    return out
random.seed(1); res={'faces':0,'badcirc':0,'viol':0}
mins=[l.split()[0] for m in (6,8) for l in open("../data/k4f_minimal_%d.txt"%m)]
graphs=[g6_decode(s) for s in mins]
for _ in range(15):
    s=random.choice(mins); n0,a0=g6_decode(s)
    r=random_k4f_perfect_ext(n0,a0,1)
    if r: graphs.append(r)
for n,adj in graphs:
    S=stable_masks(n,adj); Q=maximal_cliques(n,adj)
    mx,_=maximal_bad_faces(n,adj,S,Q)
    for cl,T in mx:
        M=[[(Q[c]>>v)&1 for v in range(n)] for c in T]
        r=sp.Matrix(M).rank(); res['faces']+=1
        for Sup,vec in kernel_circuits(M,n):
            if len(set(abs(x) for x in vec))>1:
                res['badcirc']+=1
                if len(Sup)!=r+1: res['viol']+=1; print("VIOL",g6_encode(n,adj),Sup,vec.T,r)
print(res)

"""Second program (all subsets, integers, no import of search code) for 'Rule 1' fails at n=14, r=7'. M1 transversal by its set system, M2 by its set system. A base v is a Rule 1' base iff lambda*(v)=min g(p)/g(v) is attained by a g with g(v)=1."""
import json,itertools
from fractions import Fraction as F
import numpy as np
def tr(T,n):
    c={0}
    for A in T: c={S|1<<x for S in c for x in range(n) if A>>x&1 and not S>>x&1}
    return sorted(c)
for q in json.load(open('r14.json')):
    n,w,K=q['n'],q['w'],q['k']; B=[tr(q['T1'],n),tr(q['T2'],n)]; Q=sorted(set(B[0])&set(B[1])); S=np.arange(1<<n); pc=np.array([bin(x).count('1') for x in range(1<<n)]); wS=[0]*(1<<n)
    for x in range(1,1<<n): b=(x&-x).bit_length()-1; wS[x]=wS[x&(x-1)]+w[b]
    rk=[np.max([pc[b&S] for b in M],axis=0) for M in B]; sl=[[int(r)*K-y for r,y in zip(R,wS)] for R in rk]; assert min(map(min,sl))>=0; m=min(min(x for x in t if x>0) for t in sl); r1=0; lm=[]
    for v in Q:
        lam=None; one=False
        for R,t in zip(rk,sl):
            g=(R-pc[v&S]).tolist()
            for a,b in zip(g,t):
                if a:
                    if lam is None or b*lam[1]<lam[0]*a: lam=(b,a); one=(a==1)
                    elif b*lam[1]==lam[0]*a and a==1: one=True
        for e in range(n):
            if v>>e&1:
                if w[e]*lam[1]<lam[0]: lam=(w[e],1); one=True
                elif w[e]*lam[1]==lam[0]: one=True
        r1+=one; lm.append(F(*lam))
    print('n',n,'|B|',len(B[0]),len(B[1]),'|Q|',len(Q),'zero slack x_e',sum(x==0 for x in w),"Rule 1' bases",r1,' bases removable with weight >= m:',sum(x>=m for x in lm),' max lambda*/m = %.3f'%float(max(lm)/m),flush=True)

import sys, random
sys.path.insert(0,'/private/tmp/claude-501/s/818939804822/scratchpad/w2')
sys.path.insert(0,'/Users/cassidy/Documents/Maths/sbo-icp-session/code/dim4')
import numpy as np, core as C, lib
from fractions import Fraction as Fr
L=open('/Users/cassidy/Documents/Maths/sbo-icp-session/code/cand15b.txt').read().split('\n')
n=int(L[0]); A=list(map(int,L[1].split()[2:])); B=list(map(int,L[2].split()[2:]))
P=C.Pair(n,A,B); Cm=sorted(set(A)&set(B))
p=[Fr(1,2),Fr(81,172),Fr(85,172),Fr(91,258),Fr(1,2),Fr(91,258),Fr(87,172),Fr(0),Fr(81,172),Fr(91,258)]
def run(e,q1):
    sp=C.Split(P,p,e); oth=sp.oth
    q1=[Fr(x) for x in q1]; q0=sp.q0_of(q1)
    # minimal faces by vertex support: G_i = vertices of F_i lying on every supporting face through q_i:
    # use: v in G_i iff q_i + eps (q_i - v) in F_i for small eps  <=> v in minimal face. Test with LP-free exact criterion:
    # minimal face of q in conv(W) = conv of {w : q - eps (w - q) in conv W}; use lib.facets of F_i
    out=[]
    for lev,q in ((0,q0),(1,q1)):
        W=[tuple((b>>i)&1 for i in oth) for b in Cm if ((b>>e)&1)==lev]
        dim,eqs,fs=lib.facets(W)
        tight=[(a,bb) for a,bb,F in fs if sum(ai*qi for ai,qi in zip(a,q))==bb]
        G=[w for w in W if all(sum(ai*wi for ai,wi in zip(a,w))==bb for a,bb in tight)]
        out.append(G)
    G0,G1=out
    D0=[[a-b for a,b in zip(v,G0[0])] for v in G0[1:]]; D1=[[a-b for a,b in zip(v,G1[0])] for v in G1[1:]]
    r0=lib.rank(D0) if D0 else 0; r1=lib.rank(D1) if D1 else 0; r01=lib.rank(D0+D1)
    ix=lib.detdiv(D0+D1)//(lib.detdiv(D0)*lib.detdiv(D1))
    print('e',e,'|G0|',len(G0),'dimG0',r0,'|G1|',len(G1),'dimG1',r1,'independent',r01==r0+r1,'index',ix)
    print('  G0',G0); print('  G1',G1)
run(0,['199/387','302/387','188/387','0','103/774','85/387','0','125/774','91/129'])
run(1,['137/486','67/243','349/486','349/486','0','176/243','0','67/243','1/162'])

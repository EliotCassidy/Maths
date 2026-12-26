"""Exact check: a pair of CONNECTED strictly SBO matroids, n=9, r=4, and the point (4,3,3,3,3,3,3,3,3)/7 strictly inside every inequality,
at which no single common base can be peeled (Rule 1' fails).  Uses only refute.py (every subset S, integers)."""
from refute import *
A=[15,23,27,29,30,39,43,45,51,53,54,57,58,60,75,77,78,83,85,86,89,90,92,99,101,102,105,106,108,139,141,147,149,153,154,156,163,165,169,178,180,184,202,204,210,212,216,226,228,232,263,267,269,275,277,278,281,282,284,293,297,305,308,312,323,325,326,330,332,337,340,344,353,356,360,387,389,401,402,404,417,432,450,452,464,480]
B=[15,23,29,39,43,51,53,57,71,77,78,86,92,99,101,102,105,106,114,116,120,135,139,141,142,147,149,150,153,156,163,165,166,169,170,177,178,180,184,195,197,198,201,202,204,210,212,216,225,226,228,232,240,263,267,269,270,275,278,281,284,291,293,294,297,298,305,306,308,312,323,326,329,330,332,338,344,353,354,356,360,368,387,389,390,393,396,401,404,417,418,420,424,432,449,450,452,456,464,480]
def connected(M,n):
    """no nontrivial S with rank(S)+rank(E-S)=r"""
    N=1<<n; r=[max(bin(S&b).count('1') for b in M) for S in range(N)]
    return all(r[S]+r[N-1-S]>r[N-1] for S in range(1,N-1))
if __name__=='__main__':
    w,k=[4]+[3]*8,7
    for M in (A,B): print('bases',len(M),'matroid',is_matroid(M,9),'strictly SBO',is_sbo(M,9),'connected',connected(M,9))
    a=ineqs(9,A,B,w,k); Q,sl,H_,rk=a; tight=[i for i in range(len(sl)) if sl[i]==0 and (H_[:,i]>0).any()]
    r,L=rule1p(Q,sl,H_); m,f=bits(9,*a,w,k); print('common bases',len(Q),'inequalities tight at p but not on all of Q:',len(tight),"| Rule 1' bases",len(r),'max lambda*',L/k,'m',F(m,k),'bits attaining it',len(f))
    print('two-base windows (Rule 2) for the first bit:',len(windows(Q,sl,H_,f[0],m)[1])); print('saturated simplex:',simplex(9,Q,w,k))

"""Level rule at one exact point of a direct sum (own evaluation of W_i and odd points; Theorem D illustrated), then direct verification of kappa<=2 with peel2_check-style data."""
from refute import P7,T8A,T8B
from lev import system,pc
from fractions import Fraction as F
import numpy as np
def comp(n,A,B,w,k):
    Q,r,I,H=system(n,A,B); s=np.array([(sum(w[j] for j in range(n) if S>>j&1) if t=='x' else q*k-sum(w[j] for j in range(n) if S>>j&1)) for t,S,q in I]); return Q,I,H,s
def windows(H,s,m,sel=None):
    """union of windows in t (weight m t on u, m(1-t) on v) as intervals, and odd points"""
    E=[i for i in range(len(H)) if (sel is None or sel[i]) and not (H[i][s==0]>0).any()]; iv=set(); od={}
    for a in E:
        for b in E:
            lo,hi=F(0),F(1); ok=True
            for x,y,z in zip(H[a],H[b],s):
                x,y,z=int(x),int(y),F(int(z),m)
                if x==y: ok&= y<=z
                elif x>y: hi=min(hi,(z-y)/(x-y))
                else: lo=max(lo,(y-z)/(y-x))
                if not ok or lo>hi: ok=False;break
            if not ok: continue
            iv.add((lo,hi))
            for g,(x,y,z) in enumerate(zip(H[a],H[b],s)):
                x,y=int(x),int(y)
                if abs(x-y)==1:
                    t=(F(int(z),m)-y)/(x-y)
                    if lo<=t<=hi and 0<t<1: od.setdefault(t,(a,b,g))
    U=[]
    for lo,hi in sorted(iv):
        if U and lo<=U[-1][1]: U[-1][1]=max(U[-1][1],hi)
        else: U.append([lo,hi])
    return U,od
if __name__=='__main__':
    k=252; w1=[108]*7; w2=[7*x for x in (19,19,19,20,16,20,15,16)]
    for kind in ('nongammoid','gammoid'):
        C1=comp(7,*P7[kind],w1,k); C2=comp(8,T8A,T8B,w2,k); m=min(int(x) for C in (C1,C2) for x in C[3] if x>0)
        print(kind,'true minimal slack m =',F(m,k),'P7 own',F(int(min(C1[3][C1[3]>0])),k),'T8 own',F(int(min(C2[3][C2[3]>0])),k))
        U1,O1=windows(C1[2],C1[3],m); f=[i for i in range(len(C2[3])) if C2[3][i]==m]
        print(' W(P7) =',[(str(a),str(b)) for a,b in U1],'odd points',sorted(map(str,O1)))
        for g in f:
            U2,O2=windows(C2[2],C2[3],m,sel=C2[2][:,g]==1); print(' f =',C2[1][g],'W_f(T8) =',[(str(a),str(b)) for a,b in U2],'odd',sorted(map(str,O2))[:6])
            for t,(a,b,h) in sorted(O1.items()):
                if any(lo<=t<=hi for lo,hi in U2):
                    H,s=C2[2],C2[3]; E=[i for i in range(len(H)) if H[i][g]==1]
                    for x in E:
                        for y in E:
                            if all(F(int(p))*t+F(int(q))*(1-t)<=F(int(z),m) for p,q,z in zip(H[x],H[y],s)):
                                u=C1[0][a]|C2[0][x]<<7; v=C1[0][b]|C2[0][y]<<7; print('   Rule 2*: u,v =',u,v,'amounts',t*m/k,(1-t)*m/k,'rows (1,1) from',C2[1][g],'and',(int(C1[2][a][h]),int(C1[2][b][h])),'from',C1[1][h]); break
                        else: continue
                        break
                    else: continue
                    break


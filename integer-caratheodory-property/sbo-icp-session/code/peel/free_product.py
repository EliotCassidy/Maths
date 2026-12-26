"""free products M = A # C (bases: r-sets B with B&E1 independent in A and B&E2 spanning in C); M|E1=A, M/E1=C, so {x(E1)=r(A)} is the face B(A) x B(C).
prints the two free products for the refuting pair as input for sbochk, or (argv check) tests connectivity and the refuting point in the big pair."""
import sys; from refute import *
def free(A,n1,C,n2):
    r1=bin(A[0]).count('1'); r=r1+bin(C[0]).count('1')
    ind=[any(S&~b==0 for b in A) for S in range(1<<n1)]; sp=[any(b&~S==0 for b in C) for S in range(1<<n2)]; pc=lambda x:bin(x).count('1')
    return [S|T<<n1 for S in range(1<<n1) if ind[S] for T in range(1<<n2) if sp[T] and pc(S)+pc(T)==r]
if __name__=='__main__':
    A7,B7=P7['nongammoid']; M=[free(A7,7,T8A,8),free(B7,7,T8B,8)]
    if sys.argv[1]!='check': b=M[int(sys.argv[1])]; print(15,len(b),*b)
    else:
        w=[108]*7+[x*7 for x in W8]; k=252; a=ineqs(15,M[0],M[1],w,k); Q,sl,H_,rk=a
        for r in rk: print('connected:',all(r[S]+r[32767-S]>7 for S in range(1,32767)))
        r,L=rule1p(Q,sl,H_); m,f=bits(15,*a,w,k); F0=[i for i in range(len(Q)) if not (H_[i][sl==0]>0).any()]
        print('common bases',len(Q),'in the minimal face',len(F0),"Rule 1' bases",len(r),'m',F(m,k),f,'eligible, windows:',[(lambda z:(z[0],len(z[1])))(windows(Q,sl,H_,g,m)) for g in f])

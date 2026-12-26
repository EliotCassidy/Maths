"""exact LC / LC_f test near a float point: p rounded to a rational convex combination of common bases"""
import sys
from sysx import *
from scipy.optimize import linprog
def rat(Q,n,p,D=10**9):
    X=np.array([[b>>i&1 for i in range(n)] for b in Q],float).T; k=len(Q)
    # min L1 error
    A=np.block([[X,-np.eye(n),np.eye(n)],[np.ones((1,k)),np.zeros((1,2*n))]]); b=np.append(p,1); r=linprog(np.append(np.zeros(k),np.ones(2*n)),A_eq=A,b_eq=b,method='highs')
    l=np.array([round(x*D) for x in r.x[:k]]); return (l@X.T.astype(int)).astype(int),int(l.sum()),r.fun
def test(n,M1,M2,p,D=10**9):
    Q,H,A,c,nm=system(n,M1,M2); w,k,err=rat(Q,n,p,D); s=A@w+k*c; assert s.min()>=0; m=int(s[s>0].min()); fs=[int(i) for i in np.where(s==m)[0]]
    return Q,H,A,c,nm,w,k,s,m,fs,err
if __name__=='__main__':
    for l in open(sys.argv[1]):
        n,M1,M2,p=parse(l); Q,H,A,c,nm,w,k,s,m,fs,err=test(n,M1,M2,p)
        a=windows(H,s,m); print(l.split()[0],'1/m',round(k/m,4),'err',round(err,6),'LC',a,'| LC_f',[(nm[f],windows(H,s,m,f)) for f in fs][:4],flush=True)

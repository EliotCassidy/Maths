"""Property S' at a point: smallest f(p)=mu with T_f(p,mu) (or LC_f), and T(p,mu') at sampled levels mu'<=mu. exact at each level."""
import sys
from win import *
def Sp(H,s,k,nl=24):
    m=int(s[s>0].min()); lev=sorted(set(int(z) for z in s if 0<z<k)); out=[]
    for mu in lev:
        U,o=W(H,s,mu)
        if not Tok(U,o): return ('T stops at',mu/k,out)
        for f in [i for i in range(len(s)) if s[i]==mu and H[:,i].max()>0]:
            U,o=W(H,s,mu,f)
            if Tok(U,o):
                bad=[j for j in range(1,nl) if not Tok(*W(H,s*nl,mu*j))]
                return ('OK',round(mu/k,4),'m',round(m/k,4),'rank of level',lev.index(mu),f,'bad lower levels',bad)
        out.append(round(mu/k,4))
    return ('none',out)
if __name__=='__main__':
    for l in open(sys.argv[1]):
        if ' p ' not in l: continue
        n,M1,M2,p=parse(l); Q,H,A,c,nm,w,k,s,m,fs,err=test(n,M1,M2,p); K=(H[:,s==0]==0).all(1); H=H[K]
        z=Sp(H,s,k); print(z, nm[z[5]] if z[0]=='OK' else '',flush=True)

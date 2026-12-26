"""for blocked points: over all windows-feasible pairs in E_f, min |u-v|, and min over odd pairs; also number of feasible pairs"""
import sys,glob
from exact import *
from collections import Counter
def pairs(H,s,m,f):
    K=(H[:,s==0]==0).all(1)
    if f is not None: K&=H[:,f]==1
    I=np.where(K)[0]; h=H[I][:,s>0].astype(object); S=[int(z) for z in s[s>0]]; g=[j for j in range(h.shape[1]) if h[:,j].max()*m>S[j]]
    if any(all(h[i][j]*m<=S[j] for j in g) for i in range(len(I))): return None,I
    out=[]
    for a in range(len(I)):
        for b in range(a):
            lo,hi=F(0),F(1); go=gh=None; ok=True; ho=lo_=False
            for j in g:
                p,q=h[a][j],h[b][j]   # t p +(1-t) q <= S/m
                if p==q:
                    if p*m>S[j]: ok=False;break
                else:
                    t=F(S[j]-m*q,m*(p-q))
                    if p>q:
                        if t<hi: hi=t;ho=p-q==1
                        elif t==hi: ho|=p-q==1
                    else:
                        if t>lo: lo=t;lo_=q-p==1
                        elif t==lo: lo_|=q-p==1
                    if lo>hi: ok=False;break
            if ok: out.append((a,b,lo,hi,lo_,ho))
    return out,I
if __name__=='__main__':
    for fn in sys.argv[2:]:
        L=[l for l in open(fn) if ' p ' in l]; step=max(1,len(L)//int(sys.argv[1]))
        C=Counter()
        for l in L[::step]:
            n,M1,M2,p=parse(l); Q,H,A,c,nm,w,k,s,m,fs,err=test(n,M1,M2,p)
            for f in fs[:1]:
                o,I=pairs(H,s,m,f)
                if o is None: C['single']+=1; continue
                d=[pc(Q[I[a]]&~Q[I[b]]) for a,b,*_ in o]; od=[pc(Q[I[a]]&~Q[I[b]]) for a,b,lo,hi,x,y in o if x or y]
                C[('all',min(d,default=None),'odd',min(od,default=None))]+=1
        print(fn,dict(C),flush=True)

import sys
from dist import *
def W(H,s,m,f=None):
    """exact union of windows (as list of intervals) and odd points"""
    K=(H[:,s==0]==0).all(1)
    if f is not None: K&=H[:,f]==1
    I=np.where(K)[0]; h=H[I][:,s>0].tolist(); S=[int(z) for z in s[s>0]]; g=[j for j in range(len(S)) if max(r[j] for r in h)*m>S[j]]
    iv=set(); odd=set()
    for a in range(len(I)):
        for b in range(a+1):
            lo,hi=F(0),F(1); ok=True; el=[];eh=[]
            for j in g:
                p,q=h[a][j],h[b][j]
                if p==q:
                    if p*m>S[j]: ok=False;break
                else:
                    t=F(S[j]-m*q,m*(p-q))
                    if p>q:
                        if t<hi: hi=t;eh=[p-q]
                        elif t==hi: eh.append(p-q)
                    else:
                        if t>lo: lo=t;el=[q-p]
                        elif t==lo: el.append(q-p)
                    if lo>hi: ok=False;break
            if ok:
                iv|={(lo,hi),(1-hi,1-lo)}
                if 1 in el and 0<lo<1: odd|={lo,1-lo}
                if 1 in eh and 0<hi<1: odd|={hi,1-hi}
    U=[]
    for lo,hi in sorted(iv):
        if U and lo<=U[-1][1]: U[-1][1]=max(U[-1][1],hi)
        else: U.append([lo,hi])
    return U,sorted(o for o in odd if 2*o<=1)
def Tok(U,odd):
    if not any(lo<=F(1,2)<=hi for lo,hi in U): return False
    b=max(lo for lo,hi in U if lo<=F(1,2)); return b==0 or any(b<=o for o in odd)
if __name__=='__main__':
    for l in open(sys.argv[1]):
        n,M1,M2,p=parse(l); Q,H,A,c,nm,w,k,s,m,fs,err=test(n,M1,M2,p)
        for f in [None]+fs[:1]:
            U,o=W(H,s,m,f); print('1/m',round(k/m,3),'f',f,'W',[(round(float(a),4),round(float(b),4)) for a,b in U],'odd',[round(float(x),4) for x in o][:12],'T:',Tok(U,o),flush=True)

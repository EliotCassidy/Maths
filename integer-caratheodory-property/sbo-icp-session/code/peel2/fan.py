"""approach from the failing side: walk over pairs on which T (or T_f, or LC) FAILS, minimising the number of base pairs violating strong base orderability"""
import ctypes,random,sys,time,math
from tee import *
lib=ctypes.CDLL('./mvlib.so')
def arr(B): return (ctypes.c_int*len(B))(*B)
def mv(n,r,B):
    o=(ctypes.c_int*20000)(); k=lib.mv(n,r,len(B),arr(B),o); return list(o[:k])
def defect(n,r,B): return lib.defect(n,r,len(B),arr(B))
def fails(n,A,B):
    if len(set(A)&set(B))<3: return None
    try: L=Tee(n,A,B,tmo=3000)
    except ValueError: return None
    r=L.runT(80); return r[1] if r[0]=='FAIL' else None
def dsum(n1,A,n2,B): return [a|b<<n1 for a in A for b in B]
K4=[b for b in range(64) if pc(b)==3 and b not in (7,49,42,28)]; OP=[sum(1<<i for i in c) for c in itertools.product((0,3),(1,4),(2,5))]
if __name__=='__main__':
    seed,T,kind=int(sys.argv[1]),float(sys.argv[2]),sys.argv[3]; random.seed(seed); lib.seed(seed)
    n,A,B=6,K4,OP
    if kind!='6':
        for c in kind.split('+')[1:]:
            m,r=int(c[0]),int(c[1]); U=[b for b in range(1<<m) if pc(b)==r]; A=dsum(n,A,m,U); B=dsum(n,B,m,U); n+=m
    r=pc(A[0]); w=fails(n,A,B); assert w; d=[defect(n,r,A),defect(n,r,B)]; best=sum(d); print('start',n,r,d,flush=True); t0=time.time(); st=acc=fl=0
    while time.time()-t0<T:
        s=random.random()<.5; X=[A,B]; Y=mv(n,r,X[s]); 
        if not Y: continue
        st+=1; e=defect(n,r,Y); D=e+d[1-s]; tt=max(.05,1.5*(1-(time.time()-t0)/T))
        if D>d[0]+d[1] and random.random()>math.exp((d[0]+d[1]-D)/tt/ max(1,best**.5)): continue
        Z=[A,B]; Z[s]=Y; z=fails(n,*Z)
        if z is None: continue
        fl+=1; A,B=Z; d[s]=e; w=z
        if sum(d)<best: best=sum(d); print(round(time.time()-t0),'defect',d,'k',w[1],'t',w[2],'p',w[0],n,len(A),*A,len(B),*B,flush=True)
        if best==0: print('SBO FAILURE'); break
    print('END steps',st,'accepted',fl,'best',best,'final',d)

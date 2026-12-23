import sys, pickle, random
sys.path.insert(0,'/Users/cassidy/Documents/Maths/sbo-icp-session/code/dim4')
import lib
from kcube import *
random.seed(5); m=4
data=pickle.load(open('codes4.pkl','rb'))
def fpts(f,X,lev,e):
    if f[0]=='P': return [f[1]]
    if f[0]=='S': return [f[1]^(1<<i) for i in f[2]]
    S,b,rem=f[1],f[2],f[3]; out=[]
    for sub in range(1<<len(S)):
        v=b
        for j,i in enumerate(S):
            if (sub>>j)&1: v|=1<<i
        if v not in X: out.append(v)
    return out
def evalc(cons,p):
    for a,c,k in cons:
        v=sum(ai*pi for ai,pi in zip(a,p))+c
        if k=='=' and v!=0: return False
        if k=='>' and not v>0: return False
    return True
cache={}
def libin(pts,p):
    key=tuple(pts)
    if key not in cache: cache[key]=lib.facets(pts)
    dim,eqs,fs=cache[key]
    return all(sum(ci*xi for ci,xi in zip(c,p))==b for c,b in eqs) and all(sum(ai*xi for ai,xi in zip(a,p))<b for a,b,_ in fs)
mism=0; tot=0; pos=0
for mask,idp,N in data:
    X=set(mask2set(mask,m)); V=[v for v in range(1<<m) if v not in X]
    for e in range(m):
        J=joins(sorted(X),m,e)
        for f0,f1,ix,B0,B1 in random.sample(J,min(25,len(J))):
            pts=[bits(v,m) for v in fpts(f0,X,0,e)+fpts(f1,X,1,e)]
            cons=join_relint(f0,f1,sorted(X),m,e)
            for trial in range(4):
                src=pts if trial<2 else [bits(v,m) for v in V]
                w=[random.randint(1,9) for _ in src]; S=sum(w)
                p=[Fr(sum(wi*q[i] for wi,q in zip(w,src)),S) for i in range(m)]
                a=evalc(cons,p); b=libin(pts,p); tot+=1; pos+=b
                if a!=b: mism+=1; print('MISMATCH',mask,e,f0,f1,p,a,b)
print('tests',tot,'positives',pos,'mismatches',mism)

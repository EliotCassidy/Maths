"""1a test: number of pairs (u,v) of common bases (any, u=v allowed) with g(u)+g(v)<=ceil(g(p)/m) for all g; and t=1/2 in W"""
import sys
from exact import *
from collections import Counter
def w2(H,s,m):
    cl=-(-s//m); K=(H[:,s==0]==0).all(1); h=H[K]; N=len(h); c=0
    for a in range(N): c+=int(((h[a]+h[a:]<=cl).all(1)).sum())
    return c
if __name__=='__main__':
    C=Counter(); mn=10**9
    for fn in sys.argv[2:]:
        L=[l for l in open(fn) if ' p ' in l]; step=max(1,len(L)//int(sys.argv[1]))
        for l in L[::step]:
            n,M1,M2,p=parse(l); Q,H,A,c,nm,w,k,s,m,fs,err=test(n,M1,M2,p); z=w2(H,s,m); C[min(z,5)]+=1
            if z<=1: print(fn,z,'1/m',k/m,flush=True)
    print(dict(C))

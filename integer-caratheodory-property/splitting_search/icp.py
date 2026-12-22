"""Exact ICP check of one target: enumerate all integer decompositions w = sum m_B B (common bases B, sum m_B = k)
and test affine independence of each support exactly. Usage: icp.py file line"""
import sys
from split import *
line=open(sys.argv[1]).read().split('\n')[int(sys.argv[2]) if len(sys.argv)>2 else 0]
k=int(line.split('k=')[1].split()[0]); w=[int(x) for x in line.split('w=')[1].split('A=')[0].split()]
A=[int(x) for x in line.split('A=')[1].split('B=')[0].split()]; B=[int(x) for x in line.split('B=')[1].split()]
n=len(w); P=Pair(n,A,B); C=[b for b in P.C if all(w[i]>0 for i in range(n) if b>>i&1) and all(w[i]<k for i in range(n) if not b>>i&1)]
vec=lambda b:[b>>i&1 for i in range(n)]
decs=[]; 
def go(j,rem,left,cur):
    if left==0:
        if all(x==0 for x in rem): decs.append(dict(cur))
        return
    if j==len(C): return
    b=C[j]; mx=min([rem[i] for i in range(n) if b>>i&1]+[left])
    for m in range(mx,-1,-1):
        r2=[rem[i]-m*(b>>i&1) for i in range(n)]
        # remaining weight must be coverable: quick necessary check
        if m: cur[b]=m
        go(j+1,r2,left-m,cur)
        if m: del cur[b]
go(0,list(w),k,{})
indep=[d for d in decs if rank_q([[1]+vec(b) for b in d],n+1)==len(d)]
print('k',k,'w',w,'usable common bases',len(C),'integer decompositions',len(decs),'affinely independent ones',len(indep))
for d in decs[:5]: print('  ',{''.join(str(x) for x in vec(b)):m for b,m in d.items()})

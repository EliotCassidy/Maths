"""rigidf.py sbo pairs.in max : how many matroids / pairs of a file are split-rigid (no level split with both halves SBO, Theorem 6)"""
import sys, collections
from rigid import *
c=collections.Counter(); memo={}
def rig(n,B):
    k=(n,tuple(B))
    if k not in memo:
        sp=splits(n,B); 
        if not sp: memo[k]='rigid(no split)'
        else:
            memo[k]='rigid(SBO only)'
            for i in range(0,len(sp),8):
                ok=sbo(sys.argv[1],n,[h for S,k2 in sp[i:i+8] for h in halves(B,S,k2)])
                if any(ok[2*j] and ok[2*j+1] for j in range(len(ok)//2)): memo[k]='splits'; break
    return memo[k]
for i,l in enumerate(open(sys.argv[2])):
    if i>=int(sys.argv[3]): break
    a=list(map(int,l.split())); n=a[0]; A=a[2:2+a[1]]; B=a[3+a[1]:]
    if 2*pc(A[0])>n: A=dual(n,A); B=dual(n,B)
    c['pair',rig(n,A),rig(n,B)]+=1
print(sys.argv[2].split('/')[-1]); [print('  ',k,v) for k,v in c.items()]; print('   distinct matroids',dict(collections.Counter(memo.values())))

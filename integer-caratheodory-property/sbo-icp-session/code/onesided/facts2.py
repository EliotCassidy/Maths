"""facts2.py sbo : exact facts of the examples X1-X4 of glue2.py: strict SBO of both matroids, components, non-gammoid certificate, paving?"""
import sys, subprocess
from olib import *
import glue2
from rigid import sbo
def paving(n,B):
    r=pc(B[0]); I=set(trunc(B,r-1)); return len(I)==comb(n,r-1)
c=[(b,a) for a in range(9) for b in range(a)]
AG=glue2.AG; print('AG(2,3): each pair of points on exactly one 3-point line:',all(sum(1 for z in range(9) if z not in p and sum(1<<i for i in (*p,z)) not in set(AG))==1 for p in c),'-> not real-representable (Sylvester-Gallai), so no gammoid')
for nm,n,A,B,E1,s in glue2.examples():
    e2=next(b&~E1 for b in A if pc(b&~E1)==min(pc(x&~E1) for x in A)); 
    print(nm,'| comps',components(n,A),components(n,B),'| paving',paving(n,A),paving(n,dual(n,A)),'| dim Q',affdim([b for b in A if b in set(B)],n),'corank',n-pc(A[0]),flush=True)
    print('   SBO M1',sbo(sys.argv[1],n,[A]),'M2',sbo(sys.argv[1],n,[B]),flush=True)
# minors that certify: contract/delete inside E2 (and one point) of X1, X2, X3
n,A=glue2.examples()[0][1:3]
def find_minor(n,A,E1,ref,k):
    E2=((1<<n)-1)&~E1; r=pc(A[0]); seen=0
    for e in range(n):
        if not E2>>e&1: continue
        for b in A:
            C=b&E2&~(1<<e)
            if pc(C)!=r-pc(ref[0]): continue
            lab,X=minor(n,A,C,E2&~C&~(1<<e))
            if X==ref: return C,E2&~C&~(1<<e)
    return None
print('X1 has minor AG(2,3) (contract, delete masks):',find_minor(n,A,0xff,AG,9))
n,A=glue2.examples()[1][1:3]; print('X2 has minor AG(2,3) minus a point:',find_minor(n,A,0x7f,glue2.ML,8))
n,A=glue2.examples()[2][1:3]; X=next(b for b in A if pc(b&0x1ff)==3)&~0x1ff; print('X3 has minor AG(2,3): contract',X,minor(n,A,X,((1<<18)-1)&~0x1ff&~X)[1]==AG)

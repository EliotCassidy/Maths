import sys; sys.path.insert(0,'.')
from gsplit import *; from gpoly import Poly
from fractions import Fraction as Fr
V=[(0,0,0),(1,1,0),(1,0,1),(0,1,1)]
class W: pass
Q=Poly(V); fac=list(Q.fac.items())
# reuse pairs() pipeline with exact gpoly facets
import subprocess
n=3; d=Q.d
lines=['%d %d %d'%(n,d,len(V))]+[' '.join(map(str,v))+' '+' '.join(map(str,y)) for v,y in zip(Q.V,Q.Y)]+[str(len(fac))]+[' '.join(map(str,a))+' %d'%b for F,(a,b) in fac]
out=subprocess.run(['./gs'],input='\n'.join(lines)+'\n',capture_output=True,text=True).stdout.split('\n')
P=[]
for L in out:
    if L.startswith('G '):
        a,b,c=L[2:].split(':'); P.append((int(a),list(map(int,b.split())),list(map(int,c.split()))))
    elif L.startswith('#'): print(L)
for t in [Fr(1,2),Fr(1,3)]:
    res,y,ng=allbad(Q,fac,P,t); print('parity tetra t=',t,res,[str(c) for c in Q.ch.from_chart(y)] if y else None)

"""naive.py peelp : the n = 8 counterexample to the naive middle-slab reduction (report section 8): both pieces have a WUC, the glued pair fails IDP in degree 2"""
import sys, itertools
from olib import *
N1=[5,6,9,10,12]; N2=[7,11,13,14,19,21,26,28,35,38,41,44,49,50,52,56]      # last element = basepoint; blocks of N1: 0|1|2 ; of N2: {0,1} inside, 2|3|4
print('non-bases of N2',[t for t in itertools.combinations(range(6),3) if sum(1<<i for i in t) not in N2],'(four 3-point lines, two on each point: M(K4))')
n,A=twosum(4,N1,3,6,N2,5); B=partition([(3,4),(0,5),(1,6),(2,7)]); Q=sorted(set(A)&set(B)); print('glued: n',n,'r',pc(A[0]),'common bases',len(Q))
v=lambda b:tuple(b>>i&1 for i in range(n)); add=lambda x,y:tuple(a+b for a,b in zip(x,y)); s2={add(v(a),v(b)) for a in Q for b in Q}; m2={add(v(a),v(b)) for a in A for b in A}; bl=[(3,4),(0,5),(1,6),(2,7)]
bad=[w for w in m2 if all(w[i]+w[j]==2 for i,j in bl) and w not in s2]; print('integral points of 2Q that are no sum of two common bases:',bad)
for nm,(m,P),b in (('N1 + U24',twosum(4,N1,3,4,uniform(2,4),3),[(0,3),(1,4),(2,5)]),('N2 + U24',twosum(6,N2,5,4,uniform(2,4),3),[(0,1),(2,5),(3,6),(4,7)])):
    print('piece',nm,'n',m,'r',pc(P[0]),peelp(sys.argv[1],m,P,partition(b))[-1][:60])

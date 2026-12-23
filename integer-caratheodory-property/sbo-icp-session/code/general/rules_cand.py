import sys
from cands import cands
from rules2 import test
for idx in map(int,sys.argv[1].split(',')):
    name,n,A,B=cands(True)[idx]; C=sorted(set(A)&set(B)); V=[tuple((b>>i)&1 for i in range(n)) for b in C]
    test(V,name,rules=('R2s',))

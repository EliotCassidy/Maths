"""Conjecture R2s (exact z3, every facet region) on the dim-5 IDP {0,+-1}-cut masks flagged by the ssce sweep."""
import sys
sys.path.insert(0,'/Users/cassidy/Documents/Maths/sbo-icp-session/code/general')
from rules2 import test
k,K=int(sys.argv[1]),int(sys.argv[2])
L=[l.split() for l in open('/Users/cassidy/Documents/Maths/sbo-icp-session/code/ssce/ex5_printed_z3.txt') if l.startswith('C ')]
L+= [l.split() for l in open('/Users/cassidy/Documents/Maths/sbo-icp-session/code/ssce/ex5_partial_z3.txt') if l.startswith('C ')]
masks=sorted(set(int(x[1]) for x in L))
for i,m in enumerate(masks):
    if i%K!=k: continue
    V=[tuple((x>>j)&1 for j in range(5)) for x in range(32) if m>>x&1]
    test(V,'mask %d'%m,rules=('R2s',))

import sys
sys.path.insert(0,'/Users/cassidy/Documents/Maths/sbo-icp-session/code/general')
from famlib import *
from exD_load import load
F=Fr
n,B1,B2,V=load(); I=Inst(V)
x=[F(343,585),F(439,1170),F(257,585),F(163,390),F(242,585),F(79,195),F(328,585),F(0),F(19,45),F(74,195)]
print('ExD PY witness',I.test_x([x])); I.close()
L=open('/Users/cassidy/Documents/Maths/sbo-icp-session/code/general/cfdata/bghmw.txt').read().split('\n')
Vb=[tuple(map(int,l.split())) for l in L[1:11]]; I=Inst(Vb)
print('BGHMW J witness',I.test_x([[F(27,52),F(79,208),F(25,52),F(245,624),F(79,208)]]))
import itertools
T=[v for v in itertools.product((0,1),repeat=3) if sum(v)%2==0]; I=Inst(T); print('tetra',I.test_x([[F(1,2)]*3]))

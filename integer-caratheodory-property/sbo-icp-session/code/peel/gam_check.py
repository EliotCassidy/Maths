"""Mason's criterion for the matroids quoted in peel_REPORT; M(K4) is the control that must be neither."""
from refute import P7,T8A,T8B; from gam import kind; from pt import pc
import single9 as s
for nm,M,n in [('P7 %s M%d'%(k,i+1),P7[k][i],7) for k in P7 for i in (0,1)]+[('T8 M1',T8A,8),('T8 M2',T8B,8),('n=9 M1',s.A,9),('n=9 M2',s.B,9),('control M(K4)',[b for b in range(64) if pc(b)==3 and b not in (7,49,42,28)],6)]: print(nm,'|',kind(M,n) or 'neither strict gammoid nor transversal')

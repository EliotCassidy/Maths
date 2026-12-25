import sys; sys.path.insert(0,'.')
import zfast, sym, ev, itertools
from gpoly import Poly
zfast.FastPoly = lambda V, ineqs: Poly(V)
# odd parity class of the 5-cube (non-IDP control): V = even-weight complement? use odd-weight vectors
V=[v for v in itertools.product([0,1],repeat=5) if sum(v)%2==1]
n=5
Q,fac,E,PYJ,stats=zfast.zdump(V,None)
G=ev.groups_of(V,n); Aut=sym.autgroup(V,n); print('aut',len(Aut),'groups',G)
joins=[H for H,ph in E[0]]
r,y=sym.symquery(Q,fac,joins,Aut); print('odd parity 5-cube, symmetric query',r,[str(c) for c in Q.ch.from_chart(y)] if y else None)

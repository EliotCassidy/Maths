import sys, time, pickle
from cands import cands
from gpoly import *
from menu import classify
idx=int(sys.argv[1]); name,n,A,B=cands(True)[idx]
C=sorted(set(A)&set(B)); V=[tuple((b>>i)&1 for i in range(n)) for b in C]
t=time.time(); Q=Poly(V); fl=Q.face_lattice(); J=full_joins(Q)
print(name,'n',n,'dim',Q.d,'verts',len(V),'facets',len(Q.fac),'faces',len(fl),'full joins',len(J),
      'index hist',{k:sum(1 for x in J if x[2]==k) for k in sorted(set(x[2] for x in J))},round(time.time()-t,1),flush=True)
Cl=classify(Q,[j for j in J if j[2]==1]); pickle.dump((Q,Cl),open('cand%d.pkl'%idx,'wb'))
for mn in ('PY','SS','W1','J'):
    sel=[join_facets(Q,G0,G1) for G0,G1,ix,tags in Cl if (mn=='J' or mn in tags)]
    t=time.time(); r,y,eps=uncovered(Q,sel)
    print('  menu',mn,'saturated joins',len(sel),'uncovered-point query:',r,round(time.time()-t,1),
          ('x='+str([str(t) for t in Q.ch.from_chart(y)])+' eps='+str(eps)) if y else '',flush=True)

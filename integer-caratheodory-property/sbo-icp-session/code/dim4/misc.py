from lib import *
import pickle
from collections import Counter
D=pickle.load(open('enum4.pkl','rb')); R=pickle.load(open('run4.pkl','rb')); P=cube_pts(4)
c=Counter()
for m,o,w in D['nonidp']:
    c[(w[0], R[m]['union'] is None)]+=1
print('nonIDP by (failing degree, LemmaSS holds at interior):',c)
# vertex-count distribution of IDP orbits and orbit sizes
print('IDP orbit vertex counts',Counter(sum(m>>i&1 for i in range(16)) for m,o,w in D['idp']))
print('IDP labelled subsets', sum(o for m,o,w in D['idp']), 'full-dim labelled', sum(o for m,o in D['full']))
# max index over all joins of IDP polytopes
mx=Counter()
for m,o,w in D['idp']:
    V=[P[i] for i in range(16) if m>>i&1]
    for e in range(4):
        for G0,G1,ix in joins_at(V,e): mx[ix]+=1
print('index distribution over all joins (IDP):',mx)

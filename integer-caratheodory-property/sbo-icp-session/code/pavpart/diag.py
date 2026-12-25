import sys, re
from plib import *
spec=[tuple(map(int,t.split(':'))) for t in sys.argv[1].split(',')]
for line in open(sys.argv[2]):
    if not line.startswith('SAT'): continue
    K0=int(re.search(r'K0= (\d+)',line).group(1)); X=eval(re.search(r'X= (\[[^\]]*\])',line).group(1))
    p=[Fr(x) for x in eval(re.search(r'p= (\[.*\])',line).group(1))]
    I=Inst(spec,X); assert interior(p,I)
    shape=lambda H:[pc(H&b) for b in I.blocks]
    print('K0 shape',shape(K0),'boxes',[shape(H) for H in X if H!=K0], 'minslack', all(slack(p,K0,I)<=slack(p,H,I) for H in X))
    nb=[v for v in I.V if dist(v,K0)==1]
    good=[v for v in I.V if not captured_by(p,v,I)]
    print('  #V',len(I.V),'#nb',len(nb),'uncapt nb',len([v for v in nb if v in good]),'uncapt total',len(good))

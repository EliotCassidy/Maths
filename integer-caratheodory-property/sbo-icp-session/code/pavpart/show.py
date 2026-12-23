import sys, re
from plib import *
spec=[tuple(map(int,t.split(':'))) for t in sys.argv[1].split(',')]
lines=[l for l in open(sys.argv[2]) if l.startswith('SAT')]
line=lines[int(sys.argv[3])]
K0=int(re.search(r'K0= (\d+)',line).group(1)); X=eval(re.search(r'X= (\[[^\]]*\])',line).group(1))
p=[Fr(x) for x in eval(re.search(r'p= (\[.*\])',line).group(1))]
I=Inst(spec,X)
off=[0]
for s,c in spec: off.append(off[-1]+s)
def fmt(H): return '('+' '.join(''.join(str(e-off[j]) for e in range(off[j],off[j+1]) if H>>e&1) for j in range(len(spec)))+')'
print('p:',' | '.join(' '.join(str(p[e]) for e in range(off[j],off[j+1])) for j in range(len(spec))))
for H in X: print(('K0 ' if H==K0 else '   ')+fmt(H),'slack',slack(p,H,I))
for v in I.V:
    c=captured_by(p,v,I)
    print('  v',fmt(v),'d(K0)=',dist(v,K0),'m_v',mv(p,v,I),'capt by',[fmt(H) for H in c], 'TRUEGOOD' if true_good(p,v,I) else '')

# cross-check vt.cpp vertex counts against dpv.vertices (independent route: all split joins) 
import sys,random,subprocess
W='/private/tmp/claude-501/s/818939804822/scratchpad/w18/lib'; sys.path.insert(0,W)
import os; H=os.getcwd(); os.chdir(W)
import dpv, mats, sgen
from fractions import Fraction as Fr
rng=random.Random(5); ok=bad=0
for it in range(12):
    n,r=(6,3) if it%2 else (7,3)
    B1=mats.gammoid(rng,n,r,rng.randint(0,3),.5) if it%3 else sgen.sparse_from_CH(n,r,sgen.random_sparse_CH(rng,n,r,3))
    if not B1 or bin(B1[0]).count('1')!=r: continue
    B1=sorted(B1); w=[rng.randint(1,10**4) for _ in B1]
    line=' '.join(map(str,[n,len(B1),*B1,len(B1),*B1,*w]))
    o=subprocess.run([H+'/vmain','eval','1','0'],input=line+'\n',capture_output=True,text=True).stdout
    D=sum(w); p=[Fr(sum(a for a,b in zip(w,B1) if b>>j&1),D) for j in range(n)]
    try: VV=dpv.vertices(n,B1,p)
    except Exception as ex: print('skip',repr(ex)[:80]); continue
    mine={int(t.split(':')[0]):int(t.split(':')[1].split(',')[0].split('/')[1]) for t in o.split('|')[1].split()}
    d={e:len(L) for e,L in VV.items()}; e_ok=all(mine[e]==d.get(e,0) for e in range(n) if 0<p[e]<1)
    print(it,n,len(B1),e_ok,mine,d); ok+=e_ok; bad+=not e_ok
print(ok,bad)

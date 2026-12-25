"""feed the exceptional pairs of allpairs.sh output to ./peel (rules 1-3); tabulate by strict-SBO flags of (M1,N)"""
import sys,subprocess,collections,os
C=os.path.join(os.path.dirname(os.path.abspath(__file__)),".."); sys.path.insert(0,C)
from sbo_strict import is_sbo
def bases(n,cls,lin): return [v for v in range(1<<n) if bin(v).count('1')==3 and all(bin(v&c).count('1')<2 for c in cls) and not any(v&~l==0 for l in lin)]
SB='sbo' in sys.argv; sys.argv=[a for a in sys.argv if a!='sbo']; inp=[];tag=[];memo={}
for fn in sys.argv[1:]:
    for L in open(fn):
        w=L.split()
        if L.startswith('M1'):
            a=list(map(int,w[2:])); n=a[0]; k=a[1]; B1=bases(n,a[2:2+k],a[3+k:]); s1=int(w[1][-1]); M=(a[2:2+k],a[3+k:])
        elif L.startswith('EXC'):
            i=w.index('lin'); j=w.index('w'); N=(list(map(int,w[2:i])),list(map(int,w[i+1:j]))); B2=bases(n,*N)
            (not SB or (s1 and is_sbo(B2,n))) and inp.append(' '.join(map(str,[n,len(B1)]+B1+[len(B2)]+B2))); (not SB or (s1 and is_sbo(B2,n))) and tag.append((s1,int(is_sbo(B2,n)),M,N))
out=subprocess.run(['./peel'],input='\n'.join(inp)+'\n',capture_output=True,text=True).stdout
H=[l for l in out.split('\n') if l and l[0]!=' ']; R=[l.split()[1] for l in H]; print('pairs proved with rule 3 used, by flags:',collections.Counter(t[:2] for t,l in zip(tag,H) if 'PROVED' in l and not l.endswith('simplex 0'))); assert len(R)==len(tag)
c=collections.Counter((t[0],t[1],r) for t,r in zip(tag,R)); print('(SBO M1, SBO N, result):',dict(c))
for t,r in zip(tag,R):
    if r!='WUC-PROVED' and t[0] and t[1]: print('SBO FAILURE',t)
simple=collections.Counter(('M1 simple' if len(t[2][0])==n else 'M1 nonsimple',t[0],r) for t,r in zip(tag,R)); print(dict(simple))

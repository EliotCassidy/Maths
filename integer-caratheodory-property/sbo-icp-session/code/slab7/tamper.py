"""Damage a dimension-five slab certificate in many ways; the checker must refuse each. usage: tamper.py checker certificate"""
import subprocess,random,sys,os,tempfile
K,F=sys.argv[1:3]; L=open(F).read().split('\n'); rng=random.Random(1)
def run(L):
    with tempfile.NamedTemporaryFile('w',delete=False) as t: t.write('\n'.join(L))
    r=subprocess.run([K,'1',t.name],capture_output=True,text=True).stdout.strip().split('\n')[-1]; os.unlink(t.name); return r
print('unchanged:',run(L)); tot=bad=0; kinds={}
for i,l in enumerate(L):
    w=l.split()
    if not w or w[0] not in '125' : continue
    m=int(w[7]); p=8; ch=[]
    for _ in range(m): s=int(w[p]); ch.append(w[p:p+s+2]); p+=s+2
    j=rng.randrange(m); q=ch[:j]+ch[j+1:]; r=run(L[:i]+[' '.join(w[:7]+[str(m-1)]+[y for x in q for y in x])]+L[i+1:]); k=kinds.setdefault(w[0],[0,0]); k[0]+=1; k[1]+=r.startswith('REJ')
for k in sorted(kinds): print({'1':'sum of bases','2':'hyperplane','5':'height one'}[k],'nodes with one branch removed:',kinds[k][0],'refused:',kinds[k][1])
c=[i for i,l in enumerate(L) if l[:1]=='C']; n=int(L[c[0]].split()[-1]); r=run(L[:c[0]]+L[c[0]+1+n:]); print('first tree removed:',r)

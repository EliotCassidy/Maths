"""runp.py peelp pairs.in part parts timeout [v] : exact WUC decision (code/peel2/peelp.cpp) for each pair, with a summary line (v: one line per pair). Sequential; one child process at a time."""
import sys, collections
from olib import peelp
exe,f,a,m,t=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); c=collections.Counter(); st=0
for i,l in enumerate(open(f)):
    if i%m!=a: continue
    v=list(map(int,l.split())); A=v[2:2+v[1]]; B=v[3+v[1]:]
    r=peelp(exe,v[0],A,B,t); z='TIMEOUT' if r=='TIMEOUT' else ('WUC-PROVED' if 'WUC-PROVED' in r[-1] else 'NOT PROVED'); c[z]+=1
    if z!='WUC-PROVED' or len(sys.argv)>6: print('pair',i,z,'' if r=='TIMEOUT' else r[-1][:120],flush=True)
    elif 'strata' in r[-1]: st+=int(r[-1].split('strata')[1].split()[0])
print(f.split('/')[-1],'part',a,'of',m,dict(c),'strata',st,flush=True)

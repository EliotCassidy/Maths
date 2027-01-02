"""Join slab certificates: trees of the same slab are put one after another, and a simplex that is already there is skipped. Order within each file is kept."""
import sys
S={}
for f in sys.argv[2:]:
    L=open(f).read().split('\n'); i=0; cur=None
    while i<len(L):
        if L[i][:1]=='S': cur=S.setdefault(L[i],{}); i+=1
        elif L[i][:1]=='C':
            w=L[i].split(); n=int(w[-1]); b=L[i:i+1+n]
            if i+1+n>=len(L) or len(b)<n+1: break          # last tree cut off
            cur.setdefault(' '.join(w[1:-1]),b); i+=1+n
        else: break
with open(sys.argv[1],'w') as o:
    for s in sorted(S,key=lambda s:list(map(int,s.split()[1:]))):
        o.write(s+'\n')
        for b in S[s].values(): o.write('\n'.join(b)+'\n')

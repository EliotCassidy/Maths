import sys
from gam import kind,rk
for u in (87,990):
    for s in 'AB':
        a=list(map(int,open(f'u{u}{s}').read().split())); n=a[0]; B=a[2:]
        full=(1<<n)-1; r=rk(B,n); R=r[full]
        pc=lambda x: bin(x).count('1')
        conn=all(r[S]+r[full^S]>R for S in range(1,full))
        circ=[S for S in range(1,1<<n) if r[S]==pc(S)-1 and all(r[S^(1<<x)]==pc(S)-1 for x in range(n) if S>>x&1)]
        from collections import Counter
        # Ingleton violation over flats is expensive; report min circuit size, non-spanning circuits
        print(u,s,'bases',len(B),'kind:',kind(B,n) or 'neither strict gammoid nor transversal','connected',conn,'nonspanning circuits',Counter(pc(c) for c in circ if pc(c)<=R))

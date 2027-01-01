# Search for primitive points. args: file of 126-character base strings, shard, shards, points per type
import sys,random,time
import numpy as np
sys.dont_write_bytecode=True
from check import strong_fail
from pysat.solvers import Cadical153,Glucose4
f,sh,N,K=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); n,r=9,4
R=[s for s in range(512) if bin(s).count('1')==4]; L=[l.strip() for l in open(f)]; pc=np.array([[bin(a&b).count('1') for b in range(512)] for a in range(512)]); bitsm=np.array([[s>>e&1 for e in range(9)] for s in range(512)])
for i in range(sh,len(L),N):
    rng=np.random.default_rng(i); B=[b for b,c in zip(R,L[i]) if c=='1']; Bs=set(B); var={b:k+1 for k,b in enumerate(B)}; top=len(B); sel={}; s=Glucose4()
    for a in B:
        for b in B:
            out=[1<<q for q in range(n) if (b&~a)>>q&1]
            for p in range(n):
                if (a&~b)>>p&1:
                    c=a^1<<p; s.add_clause([-var[a],-var[b]]+[var[c|q] for q in out if c|q in Bs])
    s.add_clause([-v for v in var.values()]); rb=pc[:,B].max(1); cells=[]; V=bitsm[B]; res=None; calls=0
    for t in range(K):
        if t==0: x,D=np.full(9,4),9
        else:
            w=np.floor(40*rng.random(len(B))**rng.choice([1,1.5,3,6])).astype(int); x,D=w@V,int(w.sum())
            if D==0: continue
        y=bitsm@x
        if any((y<=D*q).all() for q in cells): continue
        need=-(-y//D); asm=[]
        for S in range(1,511):
            k=int(need[S])
            if k<=0 or k<=bin(S).count('1')+4-9: continue
            if (S,k) not in sel:
                top+=1; sel[S,k]=top; s.add_clause([-top]+[var[b] for b in B if pc[S,b]>=k])
            asm.append(sel[S,k])
        calls+=1; ok=False
        while s.solve(assumptions=asm):
            m=s.get_model(); M={b for b in B if m[var[b]-1]>0}; g=strong_fail(M,n)
            if g is None: ok=True; break
            a,b,Z=g; s.add_clause([-var[a],-var[b]]+[var[z] for z in Z if z in Bs])
        if not ok: res=(x,D); break
        # enlarge cell greedily to cover more: ask for a cell containing M
        cur=M
        for _ in range(6):
            add=[var[b] for b in cur]; top+=1; s.add_clause([-top]+[var[b] for b in B if b not in cur]); got=False
            while s.solve(assumptions=add+[top]):
                m=s.get_model(); M2={b for b in B if m[var[b]-1]>0}; g=strong_fail(M2,n)
                if g is None: got=True; break
                a,b,Z=g; s.add_clause([-var[a],-var[b]]+[var[z] for z in Z if z in Bs])
            if not got: break
            cur=M2
        cells.append(pc[:,sorted(cur)].max(1))
    s.delete(); print(i,len(B),'PRIM' if res else 'none',t,len(cells),calls,*( [res[1],*map(int,res[0])] if res else []),flush=True)

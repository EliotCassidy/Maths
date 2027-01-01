# all inclusion-maximal proper SBO cells of each type. out: type nbases hex cells(hex)...
import sys,json,time,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"../cells")); sys.dont_write_bytecode=True
from check import strong_fail
from pysat.solvers import Glucose4
sh,N=int(sys.argv[1]),int(sys.argv[2]); n=9; R=[s for s in range(512) if bin(s).count('1')==4]; idx={b:i for i,b in enumerate(R)}
hx=lambda M:hex(sum(1<<idx[b] for b in M))[2:]
for l in list(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"../cells/witnesses9.jsonl")))[sh::N]:
    t0=time.time(); d=json.loads(l); B=[b for b in R if b not in d['nonbases']]; BS=set(B); var={b:k+1 for k,b in enumerate(B)}; top=len(B); s=Glucose4(); ns=0
    for a in B:
        for b in B:
            out=[1<<q for q in range(n) if (b&~a)>>q&1]
            for p in range(n):
                if (a&~b)>>p&1:
                    c=a^1<<p; s.add_clause([-var[a],-var[b]]+[var[c|q] for q in out if c|q in BS])
    s.add_clause([-v for v in var.values()]); s.add_clause(list(var.values())); s.set_phases(list(var.values()))
    def get(asm):
        global ns
        while s.solve(assumptions=asm):
            m=s.get_model(); M={b for b in B if m[var[b]-1]>0}; g=strong_fail(M,n)
            if g is None: return M
            a,b,Z=g; ns+=1; s.add_clause([-var[a],-var[b]]+[var[z] for z in Z if z in BS])
    cells=[]
    while True:
        M=get([])
        if M is None: break
        while True:
            top+=1; s.add_clause([-top]+[var[b] for b in B if b not in M]); M2=get([top]+[var[b] for b in M])
            if M2 is None: break
            M=M2
        cells.append(M); s.add_clause([var[b] for b in B if b not in M])
    s.delete(); print(d['type'],len(B),hx(B),*map(hx,cells),flush=True); print(d['type'],len(cells),ns,round(time.time()-t0,1),file=sys.stderr,flush=True)

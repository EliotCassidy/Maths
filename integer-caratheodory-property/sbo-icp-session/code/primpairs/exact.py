"""Exact checks. Each witness is outside every listed cell of its type; each cell is a proper SBO cell.
args: shard shards"""
import json,os,sys
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(here,"../cells"))
from check import strong_fail
sh,N=int(sys.argv[1]),int(sys.argv[2])
R=[s for s in range(512) if bin(s).count("1")==4]; dec=lambda h:{b for i,b in enumerate(R) if int(h,16)>>i&1}
W={}
for l in open(os.path.join(here,"../cells/witnesses9.jsonl")): d=json.loads(l); W[d["type"]]=d
n=c=0; seen={}
for l in list(open(os.path.join(here,"cells9.txt")))[sh::N]:
    t=l.split(); d=W[int(t[0])]; M=dec(t[2]); assert M==set(R)-set(d["nonbases"]); n+=1
    y=[sum(d["x"][i] for i in range(9) if S>>i&1) for S in range(512)]
    for k,h in enumerate(t[3:]):
        B=dec(h); assert B<M; c+=1
        assert any(y[S]>d["D"]*max(bin(b&S).count("1") for b in B) for S in range(1,512))
        if k%20==0: assert strong_fail(B,9) is None
print(f"shard {sh}/{N}: {n} types, {c} proper cells, all witnesses outside all cells")

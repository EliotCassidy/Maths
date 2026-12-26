import re,sys,io,contextlib
s=open('../peel/cegar7.py').read(); s=s[:s.index("for j,(a,b) in enumerate(out)")]
with contextlib.redirect_stdout(sys.stderr): exec(s)
for a,b in out:
    A=[t for t in T if t not in a]; B=[t for t in T if t not in b]; print(7,len(A),*A,len(B),*B)

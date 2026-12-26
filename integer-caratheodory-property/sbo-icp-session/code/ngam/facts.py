"""Exact facts for the example T_4(AG(2,3)+U(2,3)) x T_4(pi AG(2,3)+U(2,3)), n=12, r=4, one pi per orbit, and for the 2-sum example. facts.py sbo-binary < output of pieces.py"""
import sys,subprocess
from mlib import *
def sbo(n,B): return subprocess.run([sys.argv[1]],input=f"{n} {len(B)} "+' '.join(map(str,B)),capture_output=True,text=True).stdout.strip()
def paving(n,B): rk=rank_table(n,B); r=pc(B[0]); return all(rk[s]==pc(s) for s in range(1<<n) if pc(s)<r)
AG=ag23(); S=set(AG); assert all(sum((1<<a|1<<b|1<<c) not in S for c in range(9) if c not in(a,b))==1 for a in range(9) for b in range(a)); print('AG(2,3): every pair of points lies on exactly one 3-point line, so (Sylvester-Gallai) not real-representable, so not a gammoid')
def show(nm,n,A,B,E1):
    Q=sorted(set(A)&set(B)); print(nm,'n',n,'r',pc(A[0]),'bases',len(A),len(B),'common',len(Q),'dim Q',affdim(Q,n),'components',components(n,A),components(n,B),'paving',paving(n,A),paving(n,B),'copaving',paving(n,dual(n,A)),paving(n,dual(n,B)),'product separation',product_sep(n,A,E1),product_sep(n,B,E1),'| SBO:',sbo(n,A),'|',sbo(n,B),flush=True)
for l in sys.stdin:
    a=list(map(int,l.split())); B=a[3+a[1]:]; N=[b for b in B if not b>>9&1]          # N = pi AG = T_3(piAG+e) minus e
    show('T4',12,trunc(dsum(9,AG,3,uniform(2,3))[1],4),trunc(dsum(9,N,3,uniform(2,3))[1],4),0x1ff)
show('2-sum AG,AG',16,twosum(9,AG,8,9,AG,8)[1],twosum(9,N,3,9,N,5)[1],0xff)

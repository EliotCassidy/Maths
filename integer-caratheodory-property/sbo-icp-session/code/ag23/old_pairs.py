import sys,os
C=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); sys.path.insert(0,C)
import itertools
def out(n,A,B): print(n,len(A),*A,len(B),*B)
for fn in ('cand15.txt','cand15b.txt'):
    L=[l for l in open(C+'/'+fn).read().split('\n') if l.strip()]; n=int(L[0].split()[0]) ; A=list(map(int,L[1].split()))[2:]; B=list(map(int,L[2].split()))[2:]; print(fn,L[0],len(A),len(B),file=sys.stderr); n=max(max(A),max(B)).bit_length(); out(n,A,B)
CH=[0b11110000]+[(0b1111&~(1<<i))|(1<<(4+i)) for i in range(4)]
A=[sum(1<<i for i in c) for c in itertools.combinations(range(8),4)]; A=[x for x in A if x not in CH]; B=[sum(1<<(i+4*s) for i,s in enumerate(ch)) for ch in itertools.product([0,1],repeat=4)]; out(8,A,B)
for fn in ('vfail1.txt','vfail2.txt'):
    a=list(map(int,open(C+'/vconj/'+fn).read().split())); n,k=a[0],a[1]; k2=a[2+k]; out(n,a[2:2+k],a[3+k:3+k+k2])

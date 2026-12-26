import sys
from fractions import Fraction as F
D=int(sys.argv[2]); L=open(sys.argv[1]).read().split('\n'); i=0
def bits(m): return [j for j in range(64) if m>>j&1]
def vs(m): return ' '.join(format(j,'0%db'%D)[::-1] for j in bits(m))
from collections import Counter
cnt=Counter()
while i<len(L) and L[i]:
    _,d,m,n=L[i].split(); n=int(n); T=[list(map(int,x.split())) for x in L[i+1:i+1+n]]; i+=1+n
    r=T[-1]; cnt[(int(d),r[0],n)]+=1
    if len(sys.argv)>3: print('index',d,'|',vs(int(m)),'|',{0:'direct',1:'IDP h=%s'%r[2:3+D],2:'hyp %s'%r[2:3+D]}[r[0]],'branches',n-1)
print(sorted(cnt.items()))

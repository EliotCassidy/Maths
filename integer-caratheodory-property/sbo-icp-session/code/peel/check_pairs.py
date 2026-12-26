import subprocess,sys
from collections import Counter
C=Counter()
def rk(B,n):
    r=[0]*(1<<n)
    for S in range(1<<n): r[S]=max(bin(S&b).count('1') for b in B)
    return r
seen={}
L=[l.split() for l in open(sys.argv[1])]; part=int(sys.argv[2])
for l in L[part::4]:
    a=list(map(int,l)); n=a[0]; k=a[1]; A=a[2:2+k]; B=a[3+k:]; assert len(B)==a[2+k]
    rs=[]
    for M in (A,B):
        o=subprocess.run(['./sbochk','0','1'],input=' '.join(map(str,[n,len(M),*M])),capture_output=True,text=True).stdout
        rs.append(rk(M,n)); C['sbo ok' if 'exchange ok SBO ok' in o else 'BAD '+o[:40]]+=1
    N=(1<<n)-1; r=rs[0][N]; c=[all(x[S]+x[N^S]>r for S in range(1,N)) for x in rs]; C['both matroids connected' if all(c) else 'a side disconnected']+=1
    C['common separator' if any(rs[0][S]+rs[0][N^S]==r and rs[1][S]+rs[1][N^S]==r for S in range(1,N)) else 'no common separator']+=1
print(dict(C))

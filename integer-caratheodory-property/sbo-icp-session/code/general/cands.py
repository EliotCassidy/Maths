"""Extract CANDPAIR entries (PY-failure candidates from the counterexample agent's climbfar runs) + cand15*.txt."""
import glob, os
HERE=os.path.dirname(os.path.abspath(__file__))
def cands(extra=False):
    out=[]
    files=sorted(glob.glob(os.path.join(HERE,'cfdata','cf_*.txt')))
    for f in files+(sorted(glob.glob(os.path.join(HERE,'cfdata','cf[67]_*.txt'))) if extra else []):
        L=open(f).read().split('\n')
        for i,l in enumerate(L):
            if l.startswith('CANDPAIR'):
                a=list(map(int,L[i+1].split())); b=list(map(int,L[i+2].split()))
                hdr=[x for x in L[:i] if x.startswith('LOW')][-1]
                n=int(hdr.split('n=')[1].split()[0])
                out.append((f.split('/')[-1]+':'+str(i),n,a[2:],b[2:]))
    if extra: return out
    for f in ['cand15.txt','cand15b.txt']:
        L=open('/Users/cassidy/Documents/Maths/sbo-icp-session/code/'+f).read().split('\n'); n=int(L[0])
        out.append((f,n,list(map(int,L[1].split()[2:])),list(map(int,L[2].split()[2:]))))
    return out
if __name__=='__main__':
    from sbolib import sbo
    for name,n,A,B in cands():
        C=sorted(set(A)&set(B))
        print(name,n,len(A),len(B),'common',len(C),'SBO1',sbo(A,n)[:6],'SBO2',sbo(B,n)[:6])

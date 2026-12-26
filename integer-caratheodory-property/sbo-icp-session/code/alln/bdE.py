# theorem BD (d=2,q=2) in all coordinates of E on the 144 hard pairs
import random; random.seed(5); H='/Users/cassidy/Documents/Maths/sbo-icp-session/code/peel2/hard144.txt'; tot=nt=bad=0
for l in open(H):
    t=l.split(); n=int(t[0]); a=int(t[1]); M1=set(map(int,t[2:2+a])); b=int(t[2+a]); M2=set(map(int,t[3+a:3+a+b])); V=[tuple(x>>i&1 for i in range(n)) for x in sorted(M1&M2)]
    S={tuple(p+q for p,q in zip(u,v)) for i,u in enumerate(V) for v in V[i:]}
    for _ in range(25):
        c=[random.choice(V) for _ in range(4)]; z=tuple(p+q for p,q in zip(c[0],c[1])); y=tuple(map(sum,zip(*c))); tot+=1
        nt+=any(abs(2*p-q)>1 for p,q in zip(z,y)); bad+=not any(all(abs(2*p-q)<=1 for p,q in zip(z,y)) and tuple(q-p for p,q in zip(z,y)) in S for z in S)
print('points',tot,'first split unbalanced',nt,'no balanced split',bad)

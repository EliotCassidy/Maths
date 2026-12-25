from fractions import Fraction as F
p=[[F(71,100),F(29,100)],[F(38,100),F(32,100),F(30,100)],[F(60,100),F(40,100)]]; Xc=[(0,0,0),(0,1,1)]; m=3
ham=lambda a,b:sum(x!=y for x,y in zip(a,b))
sl={x:sum(1-p[j][x[j]] for j in range(m))-1 for x in Xc}; x0=min(Xc,key=lambda x:sl[x])
mu,k,g=min((p[j][i],j,i) for j in range(m) for i in range(len(p[j])) if i!=x0[j]); w=list(x0); w[k]=g; w=tuple(w)
mw=min(p[j][w[j]] for j in range(m))
print('slacks',sl,'x0',x0,'w',w,'m_w',mw,[(x,ham(w,x),sl[x]/(ham(w,x)-1)) for x in Xc if ham(w,x)>=3])

#include <bits/stdc++.h>
using namespace std;typedef unsigned U;typedef vector<double> Vd;
struct Rng{mt19937_64 g;double u(){return (g()>>11)*(1.0/9007199254740992.0);}double n(){static thread_local normal_distribution<double>d;return d(g);}int i(int a){return g()%a;}};
struct DM{int n;vector<int>F;
 struct Side{vector<int>V;vector<array<signed char,10>>s;vector<int>f;vector<vector<signed char>>val;};vector<Side>S0,S1;
 void build(){S0.assign(n,{});S1.assign(n,{});for(int e=0;e<n;e++)for(int b=0;b<2;b++){Side&S=b?S1[e]:S0[e];for(int X:F)if((X>>e&1)==b)S.V.push_back(X);if(S.V.empty())continue;int T=1;for(int i=0;i<n-1;i++)T*=3;for(int c=0;c<T;c++){array<signed char,10>v{};int t=c;for(int i=0;i<n;i++)if(i!=e)v[i]=t%3-1,t/=3;vector<signed char>w;int m=-99;for(int X:S.V){int q=0;for(int i=0;i<n;i++)if(X>>i&1)q+=v[i];w.push_back(q);m=max(m,q);}S.s.push_back(v);S.f.push_back(m);S.val.push_back(w);}}}
};
// primal simplex on {lambda>=0, V lambda=p, sum=1}, basis kept as explicit inverse
struct Sx{int m;vector<int>B;vector<Vd>I;Vd x;const DM*D;
 static double en(int X,int i,int n){return i==n?1.:(X>>i&1);}
 bool init(const DM&d,const vector<int>&b,const Vd&p){D=&d;m=d.n+1;B=b;int n=d.n;vector<Vd>A(m,Vd(2*m,0));for(int i=0;i<m;i++){for(int j=0;j<m;j++)A[i][j]=en(d.F[B[j]],i,n);A[i][m+i]=1;}
  for(int c=0;c<m;c++){int q=c;for(int i=c;i<m;i++)if(fabs(A[i][c])>fabs(A[q][c]))q=i;if(fabs(A[q][c])<1e-9)return 0;swap(A[q],A[c]);double z=A[c][c];for(auto&y:A[c])y/=z;for(int i=0;i<m;i++)if(i!=c&&A[i][c]){double f=A[i][c];for(int j=0;j<2*m;j++)A[i][j]-=f*A[c][j];}}
  I.assign(m,Vd(m));x.assign(m,0);for(int i=0;i<m;i++){for(int j=0;j<m;j++){I[i][j]=A[i][m+j];x[i]+=I[i][j]*(j==n?1:p[j]);}if(x[i]<-1e-9)return 0;x[i]=max(x[i],0.);}return 1;}
 bool solve(const Vd&c){int n=D->n,N=D->F.size();for(int it=0;it<400;it++){Vd y(m,0);for(int j=0;j<m;j++)for(int i=0;i<m;i++)y[j]+=c[B[i]]*I[i][j];int k=-1;double best=-1e-9;for(int a=0;a<N;a++){double r=c[a]-y[n];for(int U_=D->F[a];U_;U_&=U_-1)r-=y[__builtin_ctz(U_)];if(r<best)best=r,k=a;}if(k<0)return 1;
   Vd d(m,0);for(int i=0;i<m;i++){d[i]=I[i][n];for(int U_=D->F[k];U_;U_&=U_-1)d[i]+=I[i][__builtin_ctz(U_)];}int l=-1;double t=1e18;for(int i=0;i<m;i++)if(d[i]>1e-9&&x[i]/d[i]<t-1e-13)t=x[i]/d[i],l=i;if(l<0)return 0;for(int i=0;i<m;i++)x[i]=i==l?t:max(0.,x[i]-t*d[i]);for(auto&z:I[l])z/=d[l];for(int i=0;i<m;i++)if(i!=l&&d[i]!=0)for(int j=0;j<m;j++)I[i][j]-=d[i]*I[l][j];B[l]=k;}return 0;}
};
inline int gf2(vector<int>v){int r=0;for(int b=0;b<12;b++){int q=-1;for(size_t i=r;i<v.size();i++)if(v[i]>>b&1){q=i;break;}if(q<0)continue;swap(v[q],v[r]);for(size_t i=r+1;i<v.size();i++)if(v[i]>>b&1)v[i]^=v[r];r++;}return r;}
inline int gf3(vector<array<int,10>>A,int n){int r=0;for(int c=0;c<n;c++){int q=-1;for(size_t i=r;i<A.size();i++)if(A[i][c]){q=i;break;}if(q<0)continue;swap(A[q],A[r]);for(size_t i=r+1;i<A.size();i++)if(A[i][c]){int k=A[i][c]*A[r][c]%3;for(int j=0;j<n;j++)A[i][j]=(A[i][j]+(3-k)*A[r][j])%3;}r++;}return r;}
inline void faceof(const DM::Side&S,const Vd&q,int n,vector<int>&out){size_t N=S.V.size();vector<char>k(N,1);for(size_t t=0;t<S.s.size();t++){double h=-S.f[t];for(int i=0;i<n;i++)h+=S.s[t][i]*q[i];if(h>-1e-7)for(size_t a=0;a<N;a++)k[a]&=S.val[t][a]==S.f[t];}out.clear();for(size_t a=0;a<N;a++)if(k[a])out.push_back(S.V[a]);}
// one random vertex of the split polytope: saturated?
inline int probe(const DM&D,Sx&s,const Vd&p,int e,Rng&R,vector<int>*F0o=0,vector<int>*F1o=0){int n=D.n;Vd l(n);for(auto&z:l)z=R.n();Vd c(D.F.size(),0);for(size_t a=0;a<D.F.size();a++)if(D.F[a]>>e&1)for(int i=0;i<n;i++)if(i!=e&&(D.F[a]>>i&1))c[a]+=l[i];if(!s.solve(c))return -1;
 Vd q0(n,0),q1(n,0);double w1=0;for(int i=0;i<=n;i++){int X=D.F[s.B[i]];bool b=X>>e&1;if(b)w1+=s.x[i];for(int j=0;j<n;j++)if(X>>j&1)(b?q1:q0)[j]+=s.x[i];}if(w1<1e-7||w1>1-1e-7)return -1;for(int j=0;j<n;j++)q1[j]/=w1,q0[j]/=1-w1;
 vector<int>f0,f1;faceof(D.S0[e],q0,n,f0);faceof(D.S1[e],q1,n,f1);if(f0.empty()||f1.empty())return -1;vector<int>v;vector<array<int,10>>A;auto ad=[&](vector<int>&f){for(int X:f)if(X!=f[0]){v.push_back(X^f[0]);array<int,10>a{};for(int i=0;i<n;i++)a[i]=((X>>i&1)-(f[0]>>i&1)+3)%3;A.push_back(a);}};ad(f0);ad(f1);if(F0o)*F0o=f0,*F1o=f1;int r=gf2(v);if(r==n-1)return 1;return r==gf3(A,n);}
// number of probes until a saturated split (0: none in N)
inline int first(const DM&D,Sx&s,const Vd&p,int e,Rng&R,int N){for(int t=1;t<=N;t++){int r=probe(D,s,p,e,R);if(r==1)return t;}return 0;}
inline bool randbasis(const DM&D,Rng&R,vector<int>&B){int N=D.F.size();for(int t=0;t<200;t++){B.clear();vector<Vd>E;vector<int>o(N);iota(o.begin(),o.end(),0);shuffle(o.begin(),o.end(),R.g);for(int a:o){Vd v(D.n+1);for(int i=0;i<=D.n;i++)v[i]=Sx::en(D.F[a],i,D.n);for(auto&r:E){int k=0;while(fabs(r[k])<1e-9)k++;double f=v[k]/r[k];for(int i=0;i<=D.n;i++)v[i]-=f*r[i];}double m=0;for(double z:v)m=max(m,fabs(z));if(m>1e-7){for(double&z:v)if(fabs(z)<1e-10)z=0;E.push_back(v);B.push_back(a);if((int)B.size()==D.n+1)return 1;}}}return 0;}

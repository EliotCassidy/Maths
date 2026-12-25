// Search SBO pairs for points of P not covered by any unimodular vertex simplex.
#include <vector>
#include <set>
#include <map>
#include <unordered_set>
#include <unordered_map>
#include <functional>
#include <random>
#include <algorithm>
#include <numeric>
#include <chrono>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <string>
#include <array>
#include <queue>
#include <iostream>
#include <tuple>
using namespace std;
typedef unsigned U; typedef long long ll;
mt19937_64 rng;
int ri(int a){return rng()%a;} double rd(){return (rng()>>11)*(1.0/9007199254740992.0);}
struct Mat{int n,r; vector<char> b; vector<U> L;
  void lst(){L.clear();for(U x=0;x<(1u<<n);x++)if(b[x])L.push_back(x);} };
bool axioms(const Mat&M){ for(U A:M.L)for(U B:M.L){U a=A&~B;for(U x=a;x;x&=x-1){U e=x&-x;bool ok=0;for(U y=B&~A;y;y&=y-1)if(M.b[(A^e)|(y&-y)]){ok=1;break;}if(!ok)return 0;}}return 1;}
bool sbo(const Mat&M){
  for(size_t i=0;i<M.L.size();i++)for(size_t j=i+1;j<M.L.size();j++){
    U A=M.L[i],B=M.L[j];int a[8],c[8],d=0,q=0;for(U x=A&~B;x;x&=x-1)a[d++]=__builtin_ctz(x);for(U x=B&~A;x;x&=x-1)c[q++]=__builtin_ctz(x);
    if(d<=1)continue;
    vector<U> S(1<<d);S[0]=A;int used=0;
    function<bool(int)> go=[&](int k)->bool{ if(k==d)return true;
      for(int t=0;t<d;t++)if(!(used>>t&1)){U sw=(1u<<a[k])|(1u<<c[t]);bool ok=1;for(int s=0;s<(1<<k);s++){U z=S[s]^sw;if(!M.b[z]){ok=0;break;}S[s|(1<<k)]=z;}
        if(ok){used|=1<<t;if(go(k+1))return true;used&=~(1<<t);}}
      return false;};
    if(!go(0))return false;}
  return true;}
Mat paving(int n,int r,int tries,int maxh){ // random paving
  Mat M;M.n=n;M.r=r;vector<U> H;for(int t=0;t<tries;t++){int h=r+ri(maxh-r+1);if(h>=n)h=n-1;U x=0;while(__builtin_popcount(x)<h)x|=1u<<ri(n);bool ok=1;for(U y:H)if(__builtin_popcount(x&y)>r-2){ok=0;break;}if(ok)H.push_back(x);}
  M.b.assign(1u<<n,0);for(U x=0;x<(1u<<n);x++)if(__builtin_popcount(x)==r){bool ok=1;for(U y:H)if((x&~y)==0){ok=0;break;}M.b[x]=ok;}M.lst();return M;}
Mat dual(const Mat&M){Mat D;D.n=M.n;D.r=M.n-M.r;D.b.assign(1u<<M.n,0);U f=(1u<<M.n)-1;for(U x:M.L)D.b[f^x]=1;D.lst();return D;}
Mat trunc(const Mat&M){Mat D;D.n=M.n;D.r=M.r-1;D.b.assign(1u<<M.n,0);for(U x:M.L)for(U y=x;y;y&=y-1)D.b[x^(y&-y)]=1;D.lst();return D;}
Mat dsum(const Mat&A,const Mat&B){Mat D;D.n=A.n+B.n;D.r=A.r+B.r;D.b.assign(1u<<D.n,0);for(U x:A.L)for(U y:B.L)D.b[x|(y<<A.n)]=1;D.lst();return D;}
Mat induce(const Mat&N,int n,const vector<U>&adj){ // adj[e]=ports mask; bases: r-sets matchable onto a base of N
  Mat D;D.n=n;D.r=N.r;D.b.assign(1u<<n,0);
  // reach[x]= set of port sets matched by x
  function<void(int,U,U,int)> go; vector<set<U>> dummy;
  unordered_set<ll> seen;
  go=[&](int e,U x,U p,int c){ if(c==N.r){if(N.b[p])D.b[x]=1;return;} if(e==n||n-e<N.r-c)return; ll key=((ll)e<<50)|((ll)x<<25)|p;if(!seen.insert(key).second)return;
    go(e+1,x,p,c);for(U y=adj[e]&~p;y;y&=y-1)go(e+1,x|(1u<<e),p|(y&-y),c+1);};
  go(0,0,0,0);D.lst();return D;}
Mat uniform(int n,int r){Mat M;M.n=n;M.r=r;M.b.assign(1u<<n,0);for(U x=0;x<(1u<<n);x++)M.b[x]=__builtin_popcount(x)==r;M.lst();return M;}
Mat ag(bool del){Mat M;M.n=9;M.r=3;M.b.assign(512,0);for(int a=0;a<9;a++)for(int b=a+1;b<9;b++)for(int c=b+1;c<9;c++)if((a%3+b%3+c%3)%3||(a/3+b/3+c/3)%3)M.b[1<<a|1<<b|1<<c]=1;M.lst();if(!del)return M;Mat D;D.n=8;D.r=3;D.b.assign(256,0);for(U x:M.L)if(x<256)D.b[x]=1;D.lst();return D;}
int NOSBO=0;
Mat core(){ // SBO core, usually nongammoid
  for(;;){int t=ri(8);Mat M; if(t>=6){M=ag(t==7);return M;} if(t<=1)M=paving(6+ri(3),3,60,4);else if(t==2)M=paving(8,4,200,5);else if(t==3)M=paving(7,3,200,3);else if(t==4)M=dual(paving(7,3,100,4));else M=paving(9,3,200,4);
    if(M.L.size()<4)continue; if(NOSBO||sbo(M))return M;}}
Mat gen(int n,int r){
  for(int it=0;;it++){Mat N; int t=ri(5); N=core(); if(t==0){Mat G=uniform(2+ri(2),1);if(N.n+G.n<=12)N=dsum(N,G);} 
    if(ri(4)==0&&N.r>2)N=trunc(N);
    int nn=n; bool du=0; if(N.r!=r){ if(N.r==n-r)du=1; else if(N.r>r){while(N.r>r)N=trunc(N);} else {while(N.r<r&&N.n<14){Mat G=uniform(1+ri(3),1);N=dsum(N,G);} if(N.r!=r)continue;} }
    vector<U> adj(n,0); int dens=ri(4); vector<int> pm(max(N.n,n));iota(pm.begin(),pm.end(),0);shuffle(pm.begin(),pm.end(),rng);
    for(int e=0;e<n;e++){ int p=pm[e]; if(p>=N.n)p=ri(N.n); adj[e]|=1u<<p; if(ri(10)<dens*2)adj[e]|=1u<<ri(N.n); if(ri(10)<dens)adj[e]|=1u<<ri(N.n);}
    Mat D=induce(N,n,adj); if(D.L.size()<3)continue; if(du)D=dual(D); if(D.r!=r)continue; return D;}}
// ---- geometry
struct Geo{int d,N;vector<vector<ll>> A;}; // d x N lattice coords
bool lattice(const vector<vector<ll>>&V,int n,Geo&G){ // V: vectors; hermite reduce generated lattice -> basis; express
  vector<vector<ll>> B; vector<int> piv; // row-echelon basis (rows), pivot columns ascending
  vector<vector<ll>> R=V; int rr=0; int M=R.size();
  for(int c=0;c<n&&rr<M;c++){ for(;;){int best=-1;for(int i=rr;i<M;i++)if(R[i][c]&&(best<0||llabs(R[i][c])<llabs(R[best][c])))best=i; if(best<0)break;swap(R[rr],R[best]);bool more=0;for(int i=rr+1;i<M;i++)if(R[i][c]){ll q=R[i][c]/R[rr][c];for(int k=c;k<n;k++)R[i][k]-=q*R[rr][k];if(R[i][c])more=1;}if(!more){piv.push_back(c);rr++;break;}}}
  G.d=rr;G.N=M;G.A.assign(rr,vector<ll>(M));
  for(int j=0;j<M;j++){vector<ll> v=V[j];for(int i=0;i<rr;i++){int c=piv[i];ll q=v[c]/R[i][c];if(q*R[i][c]!=v[c])return false;for(int k=0;k<n;k++)v[k]-=q*R[i][k];G.A[i][j]=q;}}
  return true;}
struct Tab{int d,N;vector<vector<double>> T;vector<double> x;vector<int> bas;double det;};
bool build(const Geo&G,const vector<int>&bas,Tab&T){ int d=G.d,N=G.N;T.d=d;T.N=N;T.bas=bas;T.T.assign(d,vector<double>(N));for(int i=0;i<d;i++)for(int j=0;j<N;j++)T.T[i][j]=G.A[i][j];T.det=1;
  for(int c=0;c<d;c++){int p=-1;double b=1e-7;for(int i=c;i<d;i++)if(fabs(T.T[i][bas[c]])>b){b=fabs(T.T[i][bas[c]]);p=i;}if(p<0)return 0;swap(T.T[p],T.T[c]);double q=T.T[c][bas[c]];T.det*=fabs(q);for(double&z:T.T[c])z/=q;for(int i=0;i<d;i++)if(i!=c){double f=T.T[i][bas[c]];if(f)for(int j=0;j<N;j++)T.T[i][j]-=f*T.T[c][j];}}
  return 1;}
void pivot(Tab&T,int r,int j){double q=T.T[r][j];T.det*=fabs(q);double*R=T.T[r].data();for(int k=0;k<T.N;k++)R[k]/=q;double xr=T.x[r]/q;for(int i=0;i<T.d;i++)if(i!=r){double f=T.T[i][j];if(fabs(f)>1e-9){double*Q=T.T[i].data();for(int k=0;k<T.N;k++)Q[k]-=f*R[k];T.x[i]-=f*xr;}}T.x[r]=xr;T.bas[r]=j;}
int leave(const Tab&T,int j){int b=-1;double m=1e300;for(int i=0;i<T.d;i++)if(T.T[i][j]>1e-7){double q=T.x[i]/T.T[i][j];if(q<m){m=q;b=i;}}return b;}
vector<int> bigbasis(const Geo&G,double&det){ Tab T;vector<int> o(G.N);for(;;){iota(o.begin(),o.end(),0);shuffle(o.begin(),o.end(),rng);
    vector<vector<double>> E;vector<int> bas; vector<int> pc; for(int j:o){vector<double> v(G.d);for(int i=0;i<G.d;i++)v[i]=G.A[i][j];for(size_t t=0;t<E.size();t++){double f=v[pc[t]];for(int i=0;i<G.d;i++)v[i]-=f*E[t][i];}int p=-1;double b=1e-7;for(int i=0;i<G.d;i++)if(fabs(v[i])>b){b=fabs(v[i]);p=i;}if(p<0)continue;double q=v[p];for(double&z:v)z/=q;E.push_back(v);pc.push_back(p);bas.push_back(j);if((int)bas.size()==G.d)break;}
    if(build(G,bas,T))break;}
  T.x.assign(G.d,1);
  for(int s=0;s<60;s++){vector<pair<int,int>> c;for(int i=0;i<T.d;i++)for(int j=0;j<T.N;j++)if(fabs(T.T[i][j])>1+1e-6)c.push_back({i,j});if(c.empty())break;auto q=c[ri(c.size())];pivot(T,q.first,q.second);}
  Tab Z;build(G,T.bas,Z);det=Z.det;return T.bas;}
// returns steps to unimodular or -1
int walk(const Geo&G,const vector<int>&bas,const vector<double>&x0,int maxs,double&mindet){ Tab T;build(G,bas,T);T.x=x0;mindet=T.det;
  for(int s=0;s<maxs;s++){ if(T.det<1.01){mindet=T.det;return s;} mindet=min(mindet,T.det);
    double bf=1e9;int bj=-1,bi=-1,cnt=0; vector<char> inb(T.N,0);for(int b:T.bas)inb[b]=1; int rj=-1,rc=0,rii=-1;
    for(int j=0;j<T.N;j++)if(!inb[j]){int i=leave(T,j);if(i<0)continue;double f=T.T[i][j];rc++;if(ri(rc)==0){rj=j;rii=i;} if(f<bf-1e-9){bf=f;bj=j;bi=i;cnt=1;}else if(f<bf+1e-9){cnt++;if(ri(cnt)==0){bj=j;bi=i;}}}
    if(rj<0)return -1;
    if(bf<1-1e-6&&ri(10)<8)pivot(T,bi,bj);else if(bf<1+1e-6&&ri(10)<6)pivot(T,bi,bj);else pivot(T,rii,rj);
    if(s%60==59){ // refresh
      vector<double> p(G.d,0);for(int i=0;i<G.d;i++)for(int k=0;k<G.d;k++)p[i]+=G.A[i][T.bas[k]]*T.x[k]; vector<int> b=T.bas; vector<double> x=T.x; Tab Z;build(G,b,Z);Z.x=x;T=Z;}
  } return -1;}

typedef unsigned long long ull;
// enumerate all simplices containing generic x-point; returns #unimodular (stop at cap), total in tot
int fiber(const Geo&G,const vector<int>&bas,const vector<double>&x0,int cap,int stopuni,int&tot,bool&full){
  Tab T;build(G,bas,T);T.x=x0;unordered_set<ull> seen;vector<Tab> st{T};auto key=[](const Tab&t){ull k=0;for(int b:t.bas)k|=1ull<<b;return k;};
  seen.insert(key(T));int uni=0;tot=0;full=true;
  while(!st.empty()){Tab t=st.back();st.pop_back();tot++;if(t.det<1.01)uni++;if(uni>=stopuni){full=false;return uni;}if(tot>=cap){full=false;return uni;}
    ull k=key(t);vector<pair<double,pair<int,int>>> mv;for(int j=0;j<t.N;j++)if(!(k>>j&1)){int i=leave(t,j);if(i<0)continue;ull nk=(k^(1ull<<t.bas[i]))|(1ull<<j);if(seen.count(nk))continue;seen.insert(nk);mv.push_back({-t.T[i][j],{i,j}});}
    sort(mv.begin(),mv.end());for(auto&m:mv){Tab q=t;pivot(q,m.second.first,m.second.second);st.push_back(q);}}
  return uni;}
double LIM=2000;
bool geo(const Mat&A,const Mat&B,vector<U>&C,Geo&G){C.clear();for(U x:A.L)if(B.b[x])C.push_back(x);if(C.size()<9||C.size()>60)return 0;int n=A.n;vector<vector<ll>> V;for(U x:C){vector<ll> z(n);for(int i=0;i<n;i++)z[i]=x>>i&1;V.push_back(z);}return lattice(V,n,G)&&G.d>=7;}
double score(const Geo&G,int samples,int cap,vector<int>&wb,vector<double>&wx,bool&zero){double best=LIM;zero=0;bool any=0;
  for(int t=0;t<samples;t++){double d;auto b=bigbasis(G,d);if(d<1.5)continue;any=1;vector<double> x(G.d);for(double&z:x)z=(t%3?1+0.3*rd():-log(rd()+1e-9)+0.05);
    int tot;bool full;int u0=fiber(G,b,x,cap,1000000,tot,full);if(!full)continue;double u=1000.0*u0/tot;if(u<best){best=u;wb=b;wx=x;if(u==0&&full){zero=1;return 0;}}}
  return !any?1e6:best>=LIM?LIM+G.N:best;}
bool tighten(const Mat&M,Mat&D){ // cap a random set A
  D=M;int n=M.n;U a=0;int s=2+ri(n-2);while(__builtin_popcount(a)<s)a|=1u<<ri(n);int mx=0;for(U x:M.L)mx=max(mx,__builtin_popcount(x&a));if(mx<=1&&ri(2))return 0;for(U x:M.L)if(__builtin_popcount(x&a)==mx)D.b[x]=0;D.lst();return D.L.size()>=9&&D.L.size()<M.L.size()&&axioms(D)&&sbo(D);}
bool relax(const Mat&M,Mat&D){D=M;int n=M.n;for(int t=0;t<50;t++){U x=0;while(__builtin_popcount(x)<M.r)x|=1u<<ri(n);if(!D.b[x]){D.b[x]=1;D.lst();if(axioms(D)&&sbo(D))return 1;D=M;}}return 0;}

// regular-triangulation certificate: unimodular regular triangulation => ICP all degrees (given IDP)
bool inverse(const Geo&G,const vector<int>&S,vector<vector<double>>&R,double&det){int D=G.d,N=G.N;vector<vector<double>> A(D,vector<double>(D+N));
  for(int i=0;i<D;i++){for(int j=0;j<D;j++)A[i][j]=G.A[i][S[j]];for(int j=0;j<N;j++)A[i][D+j]=G.A[i][j];}
  det=1;for(int c=0;c<D;c++){int p=c;for(int i=c+1;i<D;i++)if(fabs(A[i][c])>fabs(A[p][c]))p=i;if(fabs(A[p][c])<1e-9)return false;if(p!=c){swap(A[p],A[c]);det=-det;}double q=A[c][c];det*=q;for(auto&z:A[c])z/=q;for(int i=0;i<D;i++)if(i!=c&&fabs(A[i][c])>1e-12){double f=A[i][c];for(int j=c;j<D+N;j++)A[i][j]-=f*A[c][j];}}
  R.assign(D,vector<double>(N));for(int i=0;i<D;i++)for(int j=0;j<N;j++)R[i][j]=A[i][D+j];return true;}
// returns 1 if unimodular triangulation completed, 0 if nonunimodular met, -1 cap
int tri(const Geo&G,vector<int> S,const vector<double>&h,ll cap,ll&count,double&badet){int D=G.d,N=G.N;unordered_set<ull> seen;vector<vector<int>> st{S};auto key=[](const vector<int>&s){ull k=0;for(int b:s)k|=1ull<<b;return k;};seen.insert(key(S));count=0;
  while(!st.empty()){auto s=st.back();st.pop_back();count++;if(count>cap)return -1;vector<vector<double>> R;double det;if(!inverse(G,s,R,det))return -2;if(fabs(fabs(det)-1)>1e-6){badet=fabs(det);return 0;}
    vector<double> d(N);for(int j=0;j<N;j++){double z=h[j];for(int i=0;i<D;i++)z-=h[s[i]]*R[i][j];d[j]=z;if(z<-1e-7)return -4;}
    for(int i=0;i<D;i++){int bj=-1;double bv=1e300;for(int j=0;j<N;j++)if(R[i][j]<-1e-9){double q=d[j]/(-R[i][j]);if(q<bv){bv=q;bj=j;}}
      if(bj<0)continue;auto t=s;t[i]=bj;ull k=key(t);if(seen.insert(k).second)st.push_back(t);}}
  return 1;}
vector<int> unibasis(const Geo&G){ // random walk to a unimodular basis
  for(int tries=0;tries<200;tries++){double dt;auto b=bigbasis(G,dt);vector<vector<double>> R;double det;
    for(int s=0;s<400;s++){if(!inverse(G,b,R,det))break;if(fabs(fabs(det)-1)<1e-6)return b;vector<pair<int,int>> c;for(int i=0;i<G.d;i++)for(int j=0;j<G.N;j++)if(fabs(R[i][j])>1e-9&&fabs(R[i][j])<1-1e-9)c.push_back({i,j});
      if(c.empty()){for(int i=0;i<G.d;i++)for(int j=0;j<G.N;j++)if(fabs(R[i][j])>1e-9&&find(b.begin(),b.end(),j)==b.end())c.push_back({i,j});}
      auto q=c[ri(c.size())];b[q.first]=q.second;}}
  return {};}

int trifull(const Geo&G,vector<int> S,const vector<double>&h,ll cap,vector<vector<int>>&cells,vector<double>&dets){int D=G.d,N=G.N;unordered_set<ull> seen;vector<vector<int>> st{S};auto key=[](const vector<int>&s){ull k=0;for(int b:s)k|=1ull<<b;return k;};seen.insert(key(S));
  while(!st.empty()){auto s=st.back();st.pop_back();if((ll)cells.size()>cap)return -1;vector<vector<double>> R;double det;if(!inverse(G,s,R,det))return -2;cells.push_back(s);dets.push_back(fabs(det));
    vector<double> d(N);for(int j=0;j<N;j++){double z=h[j];for(int i=0;i<D;i++)z-=h[s[i]]*R[i][j];d[j]=z;if(z<-1e-7)return -4;}
    for(int i=0;i<D;i++){int bj=-1;double bv=1e300;for(int j=0;j<N;j++)if(R[i][j]<-1e-9){double q=d[j]/(-R[i][j]);if(q<bv){bv=q;bj=j;}}
      if(bj<0)continue;auto t=s;t[i]=bj;ull k=key(t);if(seen.insert(k).second)st.push_back(t);}}
  return 1;}
unordered_map<ull,char> memo; ll nodes;
bool covered(const Geo&G,vector<int> B,int depth){ull k=0;for(int b:B)k|=1ull<<b;auto f=memo.find(k);if(f!=memo.end()&&f->second==1)return true;
  vector<vector<double>> R;double det;if(!inverse(G,B,R,det))return false;if(fabs(fabs(det)-1)<1e-6){memo[k]=1;return true;}
  if(depth==0||++nodes>200000)return false; if(f!=memo.end()&&f->second==2)return false; memo[k]=2; // in progress
  int D=G.d;vector<int> ord(G.N);iota(ord.begin(),ord.end(),0);
  // prefer v giving few replacements with small dets
  vector<pair<int,int>> cand;for(int v:ord){if(k>>v&1)continue;int c=0;for(int i=0;i<D;i++)if(R[i][v]>1e-9)c++;cand.push_back({c,v});}sort(cand.begin(),cand.end());
  for(auto&cv:cand){int v=cv.second;bool all=1;for(int i=0;i<D&&all;i++)if(R[i][v]>1e-9){auto B2=B;B2[i]=v;if(!covered(G,B2,depth-1))all=0;}
    if(all){memo[k]=1;return true;}}
  memo.erase(k);return false;}
vector<U> CUR;int NN;int MODE=1;
int certify(const Geo&G,int trials,ll cap,int&used,double&maxbad){maxbad=0;for(int t=0;t<trials;t++){used=t+1;vector<double> h(G.N);vector<double> q(NN*NN);int md=t%4;for(auto&z:q)z=md==0?rd():md==1?2*rd()-1:md==2?(rd()<.5?1:0)+0.01*rd():pow(rd(),3);for(int j=0;j<G.N;j++){double z=0;for(int e=0;e<NN;e++)if(CUR[j]>>e&1)for(int f=e+1;f<NN;f++)if(CUR[j]>>f&1)z+=q[e*NN+f];h[j]=MODE==1?z+1e-7*rd():1+rd()*1000;}
  // start: lowest simplex for heights h: find via unibasis then rely on walk? use LP-free trick: pick basis minimizing; use local descent
  auto S=unibasis(G);if(S.empty())return -3; if(MODE==1){ vector<double> lam(G.d,1.0/G.d); // primal simplex on min h.lambda, A lambda = p
    for(int it=0;it<20000;it++){vector<vector<double>> R;double det;if(!inverse(G,S,R,det))break;int bj=-1,bi=-1;double best=-1e-9;
      for(int j=0;j<G.N;j++){double z=h[j];for(int i=0;i<G.d;i++)z-=h[S[i]]*R[i][j];if(z<best){best=z;bj=j;}}
      if(bj<0)break;double bv=1e300;for(int i=0;i<G.d;i++)if(R[i][bj]>1e-9){double qv=lam[i]/R[i][bj];if(qv<bv){bv=qv;bi=i;}}if(bi<0)break;
      for(int i=0;i<G.d;i++)lam[i]-=bv*R[i][bj];lam[bi]=bv;S[bi]=bj;}
  }ll c;double bd=0;int r=tri(G,S,h,cap,c,bd);if(r==1)return 1;if(r==0)maxbad=max(maxbad,bd);}return 0;}

// parallelepiped points of a cell: returns true if some point is NOT a sum of its degree of vertices (hole => not IDP)
bool cellHole(const Geo&G,const vector<int>&S,const vector<vector<ll>>&V0,const set<vector<ll>>*sums,int maxdeg){int D=G.d;
  vector<vector<double>> R;double det;inverse(G,S,R,det);int q=llround(fabs(det));
  // enumerate group points: generated by fractional parts of B^{-1} e_j over lattice basis vectors e_j: use columns of all vertices: residues B^{-1}v mod 1
  set<vector<int>> grp;grp.insert(vector<int>(D,0));vector<vector<int>> gens;
  for(int j=0;j<G.N;j++){vector<int> g(D);bool nz=0;for(int i=0;i<D;i++){g[i]=((llround(R[i][j]*q))%q+q)%q;if(g[i])nz=1;}if(nz)gens.push_back(g);}
  vector<vector<int>> st{vector<int>(D,0)};while(!st.empty()){auto c=st.back();st.pop_back();for(auto&g:gens){vector<int> n2(D);for(int i=0;i<D;i++)n2[i]=(c[i]+g[i])%q;if(grp.insert(n2).second)st.push_back(n2);}}
  for(auto&c:grp){int sm=0;for(int v:c)sm+=v;if(!sm)continue;if(sm%q)return true; int k=sm/q; if(k>maxdeg)continue;
    // point = sum c_i/q * V0[S_i] in ambient coords
    int n=V0[0].size();vector<ll> p(n,0);for(int i=0;i<D;i++)for(int e=0;e<n;e++)p[e]+=c[i]*V0[S[i]][e];for(auto&z:p){if(z%q)return true;z/=q;}
    if(!sums[k].count(p))return true;}
  return false;}
int main(int c,char**v){ ll seed=atoll(v[1]);double secs=atof(v[2]);int n0=atoi(v[3]),n1=atoi(v[4]);int r0=atoi(v[5]);NOSBO=1;rng.seed(seed);auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
  ll pairs=0,covp=0,holes=0,idpunc=0,nonsbo=0;
  while(el()<secs){int n=n0+ri(n1-n0+1);int r=r0+ri(max(1,n-2*r0+1));if(n-r<r0)continue;Mat A=gen(n,r),B=gen(n,r);if(!axioms(A)||!axioms(B))continue;
    vector<U> C;for(U x:A.L)if(B.b[x])C.push_back(x);if(C.size()<9||C.size()>40)continue;vector<vector<ll>> V;for(U x:C){vector<ll> z(n);for(int i=0;i<n;i++)z[i]=x>>i&1;V.push_back(z);}Geo G;if(!lattice(V,n,G))continue;if(G.d<7)continue;
    pairs++;CUR=C;NN=n;int u;double mb;int res=certify(G,10,400000,u,mb);if(res==1){covp++;continue;}
    vector<double> h(G.N);vector<double> q(n*n);for(auto&z:q)z=rd();for(int j=0;j<G.N;j++){double z=0;for(int e=0;e<n;e++)if(C[j]>>e&1)for(int f=e+1;f<n;f++)if(C[j]>>f&1)z+=q[e*n+f];h[j]=z+1e-7*rd();}
    auto S=unibasis(G);if(S.empty())continue;vector<double> lam(G.d,1.0/G.d);
    for(int it=0;it<20000;it++){vector<vector<double>> R;double det;if(!inverse(G,S,R,det))break;int bj=-1,bi=-1;double best=-1e-9;for(int j=0;j<G.N;j++){double z=h[j];for(int i=0;i<G.d;i++)z-=h[S[i]]*R[i][j];if(z<best){best=z;bj=j;}}if(bj<0)break;double bv=1e300;for(int i=0;i<G.d;i++)if(R[i][bj]>1e-9){double qv=lam[i]/R[i][bj];if(qv<bv){bv=qv;bi=i;}}if(bi<0)break;for(int i=0;i<G.d;i++)lam[i]-=bv*R[i][bj];lam[bi]=bv;S[bi]=bj;}
    vector<vector<int>> cells;vector<double> dets;int rr=trifull(G,S,h,100000,cells,dets);if(rr!=1)continue;
    // sums up to degree D
    int D=G.d;vector<set<vector<ll>>> sums(D+1);sums[0].insert(vector<ll>(n,0));for(int k=1;k<=D;k++)for(auto&p:sums[k-1])for(auto&x:V){auto y=p;for(int e=0;e<n;e++)y[e]+=x[e];sums[k].insert(y);}
    bool hole=0;for(size_t ci=0;ci<cells.size()&&!hole;ci++)if(dets[ci]>1.5&&cellHole(G,cells[ci],V,sums.data(),D))hole=1;
    if(hole){holes++;continue;}
    memo.clear();int unc=0;for(size_t ci=0;ci<cells.size();ci++)if(dets[ci]>1.5){bool okc=false;for(int dep=2;dep<=7&&!okc;dep++){nodes=0;okc=covered(G,cells[ci],dep);}if(!okc)unc++;}
    if(unc==0){covp++;continue;}
    idpunc++;bool sa=sbo(A),sb=sbo(B);if(!sa||!sb)nonsbo++;
    printf("IDP_UNCOVERED n=%d r=%d D=%d N=%zu unc=%d sboA=%d sboB=%d\nC=",n,r,G.d,C.size(),unc,sa,sb);for(U x:C)printf("%u ",x);printf("\nA=");for(U x:A.L)printf("%u ",x);printf("\nB=");for(U x:B.L)printf("%u ",x);puts("");fflush(stdout);}
  printf("done seed %lld pairs %lld covered %lld notIDP %lld IDP-uncovered %lld (nonSBO %lld)\n",seed,pairs,covp,holes,idpunc,nonsbo);}

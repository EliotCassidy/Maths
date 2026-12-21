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
Mat core(){ // SBO core, usually nongammoid
  for(;;){int t=ri(6);Mat M; if(t<=1)M=paving(6+ri(3),3,60,4);else if(t==2)M=paving(8,4,200,5);else if(t==3)M=paving(7,3,200,3);else if(t==4)M=dual(paving(7,3,100,4));else M=paving(9,3,200,4);
    if(M.L.size()<4)continue; if(sbo(M))return M;}}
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
int main(int c,char**v){ ll seed=atoll(v[1]);double secs=atof(v[2]);int n0=atoi(v[3]),n1=atoi(v[4]);int r0=c>5?atoi(v[5]):3;rng.seed(seed);auto t0=chrono::steady_clock::now();
  ll pairs=0,big=0,walks=0;int worst=0;map<int,int> hd;map<int,ll> dims; double maxdet=0;
  while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<secs){
    int n=n0+ri(n1-n0+1);int r=r0+ri(max(1,n/2-r0+1));Mat A=gen(n,r),B; int mode=ri(3);
    if(mode==0&&n==2*r){B=Mat();B.n=n;B.r=r;B.b.assign(1u<<n,0);for(U x=0;x<(1u<<r);x++){U z=0;for(int i=0;i<r;i++)z|=1u<<(2*i+(x>>i&1));B.b[z]=1;}B.lst();}
    else B=gen(n,r);
    vector<U> C;for(U x:A.L)if(B.b[x])C.push_back(x); if(C.size()<9||C.size()>400)continue;
    vector<vector<ll>> V;for(U x:C){vector<ll> z(n);for(int i=0;i<n;i++)z[i]=x>>i&1;V.push_back(z);}
    Geo G;if(!lattice(V,n,G)){puts("lattice?");continue;} if(G.d<7)continue; pairs++;dims[G.d]++;
    double bd=1;vector<int> bb; int tr=6;
    for(int t=0;t<tr;t++){double d;auto b=bigbasis(G,d);maxdet=max(maxdet,d);bd=max(bd,d);if(d<1.5)continue;hd[(int)(d+.5)]++;
      for(int q=0;q<6;q++){vector<double> x(G.d);for(double&z:x)z=(q%2?1+0.2*rd():-log(rd()+1e-9)+0.02);double md;int s=-1;for(int re=0;re<4&&s<0;re++){s=walk(G,b,x,re?4000:400,md);}walks++;
        if(s<0||s>worst){ if(s>worst)worst=s; if(s<0){printf("CAND n=%d r=%d d=%d N=%zu startdet=%.0f mindet=%.2f x=",n,r,G.d,C.size(),d,md);for(double z:x)printf("%.4f ",z);printf("bas=");for(int j:b)printf("%u ",C[j]);printf("\nA=");for(U z:A.L)printf("%u ",z);printf("\nB=");for(U z:B.L)printf("%u ",z);puts("");fflush(stdout);}}}
    }
    if(bd>1.5)big++;
  }
  printf("seed %lld pairs %lld big %lld walks %lld worst %d maxdet %.0f\n",seed,pairs,big,walks,worst,maxdet);for(auto&q:hd)printf("det%d:%d ",q.first,q.second);for(auto&q:dims)printf("dim%d:%lld ",q.first-1,q.second);puts("");}

// Exact test of the Gijswijt-Regts splitting condition on random pairs of SBO matroids.
// For a target w in kP and an element e with 2<=w_e<=k-2, r=w_e, Q_e = r P^{e=1} cap (w-(k-r)P^{e=0}).
// Enumerate all integral points of Q_e and test which are vertices (rank of active constraints, exact mod a prime
// above the Hadamard bound). Usage: ./split LIST1 LIST2 n rank seconds seed kmin kmax
#include <vector>
#include <string>
#include <map>
#include <set>
#include <random>
#include <chrono>
#include <fstream>
#include <functional>
#include <numeric>
#include <algorithm>
#include <cstdio>
#include <cstdlib>
using namespace std; typedef unsigned U; typedef long long ll;
int n,rho; vector<U> T;
struct M{vector<U> B; vector<int> r;};
M mk(vector<U> B){M m;m.B=B;m.r.assign(1<<n,0);for(U x=0;x<(1u<<n);x++){int b=0;for(U y:B)b=max(b,__builtin_popcount(x&y));m.r[x]=b;}return m;}
const ll P=1000000007LL;
int rankmod(vector<vector<ll>> a){int rk=0;int m=a.size();for(int c=0;c<n&&rk<m;c++){int p=-1;for(int i=rk;i<m;i++)if(a[i][c]%P){p=i;break;}if(p<0)continue;swap(a[rk],a[p]);ll inv=1,b=a[rk][c]%P,e=P-2;b=(b+P)%P;while(e){if(e&1)inv=inv*b%P;b=b*b%P;e>>=1;}
  for(int i=0;i<m;i++)if(i!=rk&&a[i][c]%P){ll f=a[i][c]%P*inv%P;for(int j=0;j<n;j++)a[i][j]=((a[i][j]-f*a[rk][j])%P+P)%P;}rk++;}return rk;}
struct Inst{const M*A;const M*B;vector<int> w;int k;};
// minimum of the two rank functions
vector<int> mr;
long cap=200000;
struct Res{long pts=0,verts=0;bool capped=false;};
Res analyse(const Inst&I,int e){
  int r=I.w[e],k=I.k;Res res;vector<int> y(n,0);vector<int> sy(1<<n,0),sw(1<<n,0);
  for(U x=0;x<(1u<<n);x++){int s=0;for(int i=0;i<n;i++)if(x>>i&1)s+=I.w[i];sw[x]=s;}
  // order: e first
  vector<int> ord;ord.push_back(e);for(int i=0;i<n;i++)if(i!=e)ord.push_back(i);
  U full=(1u<<n)-1;
  function<void(int,U)> go=[&](int d,U pre){
    if(res.pts>=cap){res.capped=true;return;}
    if(d==n){ // complete: total
      if(sy[full]!=r*rho)return;res.pts++;
      vector<vector<ll>> rows;rows.push_back(vector<ll>(n,1));{vector<ll> v(n,0);v[e]=1;rows.push_back(v);}
      for(int i=0;i<n;i++)if(y[i]==0||y[i]==I.w[i]){vector<ll> v(n,0);v[i]=1;rows.push_back(v);}
      for(U x=1;x<full;x++){int yu=sy[x],zu=sw[x]-sy[x];if(yu==r*mr[x]||zu==(k-r)*mr[x]){vector<ll> v(n);for(int i=0;i<n;i++)v[i]=x>>i&1;rows.push_back(v);if(rows.size()>400&&rankmod(rows)==n)break;}}
      if(rankmod(rows)==n)res.verts++;return;}
    int i=ord[d];int lo=max(0,I.w[i]-(k-r)),hi=min(r,I.w[i]);if(i==e)lo=hi=r;
    U np=pre|1u<<i;
    for(int v=lo;v<=hi;v++){y[i]=v;bool ok=true;
      // subsets of np containing i
      for(U s=pre;;s=(s-1)&pre){U x=s|1u<<i;sy[x]=sy[s]+v;int yu=sy[x],zu=sw[x]-yu;
        if(yu>r*mr[x]||zu>(k-r)*mr[x]||yu<r*(rho-mr[full^x])||zu<(k-r)*(rho-mr[full^x])){ok=false;}
        if(!ok)break; if(s==0)break;}
      if(ok)go(d+1,np);}
    y[i]=0;};
  go(0,0);return res;}

// instance mode: file with n rank k, w (n numbers), then two lines "count bases..." ; analyse every element with 1<=w_e<=k-1
int main(int c,char**v){ifstream in(v[1]);int k;in>>n>>rho>>k;vector<int> w(n);for(auto&x:w)in>>x;vector<U> b1,b2;int m;in>>m;b1.resize(m);for(auto&x:b1)in>>x;in>>m;b2.resize(m);for(auto&x:b2)in>>x;
  sort(b1.begin(),b1.end());sort(b2.begin(),b2.end());M A=mk(b1),B=mk(b2);mr.assign(1<<n,0);for(U x=0;x<(1u<<n);x++)mr[x]=min(A.r[x],B.r[x]);
  if(c>2)cap=atol(v[2]);Inst I{&A,&B,w,k};
  for(int e=0;e<n;e++){if(w[e]<1||w[e]>k-1)continue;auto t0=chrono::steady_clock::now();Res R=analyse(I,e);printf("element %d w_e=%d: integral points %ld%s, integral vertices %ld (%.1fs)\n",e,w[e],R.pts,R.capped?" (capped)":"",R.verts,chrono::duration<double>(chrono::steady_clock::now()-t0).count());fflush(stdout);}}

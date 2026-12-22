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
int main(int c,char**v){n=atoi(v[3]);rho=atoi(v[4]);double secs=atof(v[5]);mt19937_64 g(atol(v[6]));int kmin=atoi(v[7]),kmax=atoi(v[8]);
  for(U x=0;x<(1u<<n);x++)if(__builtin_popcount(x)==rho)T.push_back(x);
  auto rd=[&](const char*f){vector<vector<U>> L;ifstream in(f);string s;while(in>>s){vector<U> B;for(size_t i=0;i<T.size();i++)if(s[i]=='1')B.push_back(T[i]);L.push_back(B);}return L;};
  auto L1=rd(v[1]),L2=rd(v[2]);fprintf(stderr,"lists %zu %zu\n",L1.size(),L2.size());
  auto relabel=[&](const vector<U>&B){vector<int> p(n);iota(p.begin(),p.end(),0);shuffle(p.begin(),p.end(),g);vector<U> o;for(U b:B){U y=0;for(int i=0;i<n;i++)if(b>>i&1)y|=1u<<p[i];o.push_back(y);}sort(o.begin(),o.end());return o;};
  auto t0=chrono::steady_clock::now();long inst=0,trivial=0,tested=0,allfail=0,somefail=0,elems=0,elemfail=0,capped=0;map<int,long> byk;
  while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<secs){
    M A=mk(relabel(L1[g()%L1.size()])),B=mk(relabel(L2[g()%L2.size()]));vector<U> C;for(U x:A.B)if(binary_search(B.B.begin(),B.B.end(),x))C.push_back(x);
    if(C.size()<3)continue;mr.assign(1<<n,0);for(U x=0;x<(1u<<n);x++)mr[x]=min(A.r[x],B.r[x]);
    for(int rep=0;rep<5;rep++){int k=kmin+g()%(kmax-kmin+1);Inst I{&A,&B,vector<int>(n,0),k};
      // a few distinct bases with random multiplicities, so that the target is spread
      int m=2+g()%min<size_t>(C.size()-1,7);for(int j=0;j<k;j++){U b=C[g()%min<size_t>(C.size(),m*3)];for(int i=0;i<n;i++)if(b>>i&1)I.w[i]++;}
      inst++;bool any=false;int cnt=0,fails=0;
      for(int e=0;e<n;e++){int r=I.w[e];if(r<2||r>k-2)continue;cnt++;}
      if(cnt==0||any_of(I.w.begin(),I.w.end(),[&](int x){return x==1||x==k-1;})){trivial++;continue;}
      tested++;byk[k]++;
      for(int e=0;e<n;e++){int r=I.w[e];if(r<2||r>k-2)continue;Res R=analyse(I,e);elems++;if(R.capped){capped++;continue;}
        if(R.verts==0){elemfail++;fails++;printf("NOVERTEX e=%d pts=%ld k=%d w=",e,R.pts,k);for(int x:I.w)printf("%d ",x);printf("A=");for(U x:A.B)printf("%u ",x);printf("B=");for(U x:B.B)printf("%u ",x);puts("");fflush(stdout);}}
      if(fails)somefail++;if(fails==cnt){allfail++;printf("ALLFAIL\n");fflush(stdout);}}}
  fprintf(stderr,"targets %ld, trivial (some w_e in {1,k-1} or none fractional) %ld, tested %ld, elements tested %ld, elements without integral vertex %ld, targets with such an element %ld, targets where every element fails %ld, capped %ld\n",inst,trivial,tested,elems,elemfail,somefail,allfail,capped);
  for(auto&[k,c]:byk)fprintf(stderr," k=%d:%ld",k,c);fprintf(stderr,"\n");}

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

// Does Q_e have an integral vertex? Early exit at the first one. Returns 1 yes, 0 no, -1 capped.
long cap2=2000000;
int hasvertex(const Inst&I,int e,long&pts){
  int r=I.w[e],k=I.k;int found=0;pts=0;vector<int> y(n,0);vector<int> sy(1<<n,0),sw(1<<n,0);
  for(U x=0;x<(1u<<n);x++){int s=0;for(int i=0;i<n;i++)if(x>>i&1)s+=I.w[i];sw[x]=s;}
  vector<int> ord;ord.push_back(e);vector<int> rest;for(int i=0;i<n;i++)if(i!=e)rest.push_back(i);
  // small ranges first
  sort(rest.begin(),rest.end(),[&](int a,int b){auto rg=[&](int i){return min(r,I.w[i])-max(0,I.w[i]-(k-r));};return rg(a)<rg(b);});
  for(int i:rest)ord.push_back(i);
  U full=(1u<<n)-1;bool capped=false;
  function<void(int,U)> go=[&](int d,U pre){
    if(found||capped)return;if(pts>=cap2){capped=true;return;}
    if(d==n){if(sy[full]!=r*rho)return;pts++;
      vector<vector<ll>> rows;rows.push_back(vector<ll>(n,1));{vector<ll> v(n,0);v[e]=1;rows.push_back(v);}
      for(int i=0;i<n;i++)if(y[i]==0||y[i]==I.w[i]){vector<ll> v(n,0);v[i]=1;rows.push_back(v);}
      for(U x=1;x<full;x++){int yu=sy[x],zu=sw[x]-sy[x];if(yu==r*mr[x]||zu==(k-r)*mr[x]){vector<ll> v(n);for(int i=0;i<n;i++)v[i]=x>>i&1;rows.push_back(v);}}
      if(rankmod(rows)==n)found=1;return;}
    int i=ord[d];int lo=max(0,I.w[i]-(k-r)),hi=min(r,I.w[i]);if(i==e)lo=hi=r;U np=pre|1u<<i;
    for(int v=lo;v<=hi&&!found;v++){y[i]=v;bool ok=true;
      for(U s=pre;;s=(s-1)&pre){U x=s|1u<<i;sy[x]=sy[s]+v;int yu=sy[x],zu=sw[x]-yu;
        if(yu>r*mr[x]||zu>(k-r)*mr[x]||yu<r*(rho-mr[full^x])||zu<(k-r)*(rho-mr[full^x])){ok=false;break;}
        if(s==0)break;}
      if(ok)go(d+1,np);}
    y[i]=0;};
  go(0,0);return found?1:(capped?-1:0);}
// quick sufficient test: r copies of one base containing e, or k-r copies of one base avoiding e
bool quick(const Inst&I,int e,const vector<U>&C){int r=I.w[e],k=I.k;U full=(1u<<n)-1;
  for(U b:C){bool in=b>>e&1;int t=in?r:k-r;vector<int> z(n);bool ok=true;for(int i=0;i<n;i++){z[i]=I.w[i]-t*(int)(b>>i&1);if(z[i]<0)ok=false;}if(!ok)continue;
    int o=k-t;for(U x=1;x<full&&ok;x++){int s=0;for(int i=0;i<n;i++)if(x>>i&1)s+=z[i];if(s>o*mr[x])ok=false;}
    if(ok)return true;}
  return false;}


// climb on targets (multisets of common bases), minimising (#elements with an integral vertex in Q_e, total integral vertices)
// elements with w_e in {1,k-1} count as good; elements with w_e in {0,k} are ignored
long cap3=200000;
pair<int,long> score(const Inst&I,const vector<U>&C){int good=0;long tot=0;
  for(int e=0;e<n;e++){int r=I.w[e];if(r==0||r==I.k)continue;if(r==1||r==I.k-1){good++;tot+=1000;continue;}
    if(quick(I,e,C)){good++;tot+=100;continue;}
    // count vertices (capped) via analyse-like enumeration: reuse hasvertex for yes/no, cheap
    long pts;int h=hasvertex(I,e,pts);if(h!=0){good++;tot+=10;}}
  return {good,tot};}
int main(int c,char**v){n=atoi(v[3]);rho=atoi(v[4]);double secs=atof(v[5]);mt19937_64 g(atol(v[6]));int kmin=atoi(v[7]),kmax=atoi(v[8]);int steps=atoi(v[9]);cap2=cap3;
  for(U x=0;x<(1u<<n);x++)if(__builtin_popcount(x)==rho)T.push_back(x);
  auto rd=[&](const char*f){vector<vector<U>> L;ifstream in(f);string s;while(in>>s){vector<U> B;if(s.size()==T.size()){for(size_t i=0;i<T.size();i++)if(s[i]=='1')B.push_back(T[i]);}L.push_back(B);}return L;};
  auto L1=rd(v[1]),L2=rd(v[2]);bool norel=c>10&&atoi(v[10]);
  auto relabel=[&](const vector<U>&B){if(norel)return B;vector<int> p(n);iota(p.begin(),p.end(),0);shuffle(p.begin(),p.end(),g);vector<U> o;for(U b:B){U y=0;for(int i=0;i<n;i++)if(b>>i&1)y|=1u<<p[i];o.push_back(y);}sort(o.begin(),o.end());return o;};
  auto t0=chrono::steady_clock::now();long pairs=0;map<int,long> hist;int bestgood=99;
  while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<secs){
    M A=mk(relabel(L1[g()%L1.size()])),B=mk(relabel(L2[g()%L2.size()]));vector<U> C;for(U x:A.B)if(binary_search(B.B.begin(),B.B.end(),x))C.push_back(x);
    if(C.size()<5)continue;mr.assign(1<<n,0);for(U x=0;x<(1u<<n);x++)mr[x]=min(A.r[x],B.r[x]);pairs++;
    int k=kmin+g()%(kmax-kmin+1);vector<U> S;for(int j=0;j<k;j++)S.push_back(C[g()%C.size()]);
    auto tw=[&](const vector<U>&S){Inst I{&A,&B,vector<int>(n,0),(int)S.size()};for(U b:S)for(int i=0;i<n;i++)if(b>>i&1)I.w[i]++;return I;};
    Inst I=tw(S);auto cur=score(I,C);
    for(int st=0;st<steps&&cur.first>0;st++){vector<U> S2=S;int mv=g()%10;
      if(mv<8)S2[g()%S2.size()]=C[g()%C.size()];
      else if(mv<9&&(int)S2.size()<kmax)S2.push_back(C[g()%C.size()]);
      else if((int)S2.size()>kmin)S2.erase(S2.begin()+g()%S2.size());
      Inst J=tw(S2);auto nv=score(J,C);
      if(nv<=cur||g()%40==0){S=S2;cur=nv;I=J;}}
    hist[cur.first]++;
    if(cur.first<bestgood||cur.first==0){bestgood=min(bestgood,cur.first);printf("good=%d tot=%ld k=%d w=",cur.first,cur.second,I.k);for(int x:I.w)printf("%d ",x);printf("A=");for(U x:A.B)printf("%u ",x);printf("B=");for(U x:B.B)printf("%u ",x);puts("");fflush(stdout);}}
  fprintf(stderr,"pairs %ld; final number of good elements:",pairs);for(auto&[a,b]:hist)fprintf(stderr," %d:%ld",a,b);fprintf(stderr,"\n");}

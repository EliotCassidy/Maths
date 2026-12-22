// Enumerate loopless rank-r matroids on n elements by single-element extensions. Optional SBO filter.
#include <vector>
#include <set>
#include <map>
#include <unordered_set>
#include <algorithm>
#include <functional>
#include <cstdio>
#include <cstdlib>
#include <string>
#include <array>
#include <numeric>
using namespace std; typedef unsigned U; typedef unsigned long long L; typedef unsigned __int128 M128;
#define pc __builtin_popcount
struct Mat{int n;vector<char> r;};           // rank table
int R=4;
bool sbo(const Mat&M){vector<U> B;for(U x=0;x<(1u<<M.n);x++)if(pc(x)==R&&M.r[x]==R)B.push_back(x);
  for(size_t i=0;i<B.size();i++)for(size_t j=i+1;j<B.size();j++){int a[8],c[8],d=0,q=0;for(int e=0;e<M.n;e++){if((B[i]&~B[j])>>e&1)a[d++]=e;if((B[j]&~B[i])>>e&1)c[q++]=e;}
    if(d<2)continue;vector<U>S(1<<d);S[0]=B[i];int used=0;function<bool(int)> go=[&](int k)->bool{if(k==d)return true;for(int t=0;t<d;t++)if(!(used>>t&1)){U sw=(1u<<a[k])|(1u<<c[t]);bool ok=1;for(int s=0;s<(1<<k)&&ok;s++){U z=S[s]^sw;ok=M.r[z]==R;S[s|(1<<k)]=z;}if(ok){used|=1<<t;if(go(k+1))return true;used&=~(1<<t);}}return false;};
    if(!go(0))return false;}return true;}
vector<U> flats(const Mat&M,int k){vector<U>F;U f=(1u<<M.n)-1;for(U x=0;x<=f;x++)if(M.r[x]==k){bool ok=1;for(int e=0;e<M.n&&ok;e++)if(!(x>>e&1)&&M.r[x|1u<<e]==k)ok=0;if(ok)F.push_back(x);}return F;}
M128 mask(const Mat&M,const vector<U>&T,const vector<int>&p){M128 m=0;for(size_t i=0;i<T.size();i++){U y=0;for(int e=0;e<M.n;e++)if(T[i]>>e&1)y|=1u<<p[e];if(M.r[y]==R)m|=(M128)1<<i;}return m;}
struct Can{M128 m;vector<int> p;};
Can canon(const Mat&M,const vector<U>&T){ // canonical base mask, p[new]=old
  int n=M.n;vector<array<long,3>> inv(n);auto H=flats(M,R-1),Ln=flats(M,2);
  for(int e=0;e<n;e++){long b=0,h=0,l=0;for(U t:T)if(t>>e&1&&M.r[t]==R)b++;for(U x:H)if(x>>e&1){long q=pc(x);h+=q*q*q*q*q;}for(U x:Ln)if(x>>e&1){long q=pc(x);l+=q*q*q*q;}inv[e]={b,h,l};}
  // one refinement round
  vector<array<long,4>> iv(n);for(int e=0;e<n;e++){long s=0;for(int f=0;f<n;f++)if(f!=e){long c=0;for(U t:T)if((t>>e&1)&&(t>>f&1)&&M.r[t]==R)c++;long z=inv[f][0]*1009+inv[f][1]*31+inv[f][2]*7+c*100003;s+=z*z%1000003;}iv[e]={inv[e][0],inv[e][1],inv[e][2],s};}
  vector<int> o(n);iota(o.begin(),o.end(),0);sort(o.begin(),o.end(),[&](int a,int b){return iv[a]<iv[b];});
  vector<pair<int,int>> cl;for(int i=0;i<n;){int j=i;while(j<n&&iv[o[j]]==iv[o[i]])j++;cl.push_back({i,j});sort(o.begin()+i,o.begin()+j);i=j;}
  Can best;best.m=0;bool any=0;function<void(size_t)> rec=[&](size_t c){if(c==cl.size()){M128 m=mask(M,T,o);if(!any||m>best.m){any=1;best.m=m;best.p=o;}return;}
    sort(o.begin()+cl[c].first,o.begin()+cl[c].second);do rec(c+1);while(next_permutation(o.begin()+cl[c].first,o.begin()+cl[c].second));};rec(0);return best;}

// extend: R n filt infile -> all (SBO if filt) single-element extensions of the listed rank-R matroids on n elements, up to isomorphism
int main(int c,char**v){R=atoi(v[1]);int n=atoi(v[2]);bool filt=atoi(v[3]);
  vector<U>T0;for(U x=0;x<(1u<<n);x++)if(pc(x)==R)T0.push_back(x);
  vector<Mat> cur;{FILE*f=fopen(v[4],"r");char buf[4096];while(fscanf(f,"%s",buf)==1){Mat M;M.n=n;M.r.assign(1u<<n,0);vector<U>B;for(size_t i=0;i<T0.size();i++)if(buf[i]=='1')B.push_back(T0[i]);for(U x=0;x<(1u<<n);x++){int m=0;for(U b:B)m=max(m,pc(x&b));M.r[x]=m;}cur.push_back(M);}}
  vector<U>T;for(U x=0;x<(1u<<(n+1));x++)if(pc(x)==R)T.push_back(x);
  vector<Mat> nx;set<pair<L,L>> seen,raw;long tried=0;
  for(auto&M:cur){auto H=flats(M,R-1),G=flats(M,R-2);int h=H.size();if(h>64){fprintf(stderr,"too many hyperplanes\n");return 1;}vector<L> pencil;for(U g:G){L q=0;for(int i=0;i<h;i++)if((g&~H[i])==0)q|=1ull<<i;pencil.push_back(q);}
    auto close=[&](L s){for(;;){L t=s;for(L q:pencil){if(__builtin_popcountll(q&s)>=2)s|=q;}if(s==t)return s;}};
    L full=h==64?~0ull:(1ull<<h)-1;
    function<void(L,L)> rec=[&](L s,L ban){
      if(s!=full){Mat Q;Q.n=n+1;Q.r.resize(1u<<(n+1));for(U x=0;x<(1u<<n);x++){Q.r[x]=M.r[x];bool in=1;for(int i=0;i<h&&in;i++)if((x&~H[i])==0&&!(s>>i&1))in=0;Q.r[x|1u<<n]=M.r[x]+(in?0:1);}
        tried++;vector<int> id(n+1);iota(id.begin(),id.end(),0);M128 rm=mask(Q,T,id);if(raw.insert({(L)(rm>>64),(L)rm}).second&&(!filt||sbo(Q))){Can k=canon(Q,T);if(seen.insert({(L)(k.m>>64),(L)k.m}).second)nx.push_back(Q);}}
      for(int i=0;i<h;i++)if(!((s|ban)>>i&1)){L t=close(s|1ull<<i);if(!(t&ban))rec(t,ban);ban|=1ull<<i;}};
    rec(0,0);}
  fprintf(stderr,"extensions tried %ld, kept %zu\n",tried,nx.size());
  for(auto&M:nx){for(U t:T)putchar(M.r[t]==R?'1':'0');puts("");}}

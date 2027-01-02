// Independent checker for the certificates of allcov.cpp. It shares no code with the prover.
// usage: chk threads cert [f]; with f the face rule is allowed.  Compile with -O3 -std=c++17 -pthread -DD=5 (or 6, 7).
// A simplex is a matrix with D+1 rows (points) and D columns. Symmetries permute and complement columns. The canonical form
// permutes the ROWS and sorts the columns. Determinants are computed modulo 2^31-1 and lifted; they are at most 32 in size for D<=7.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <string>
#include <unordered_map>
#include <map>
#include <set>
#include <algorithm>
#include <thread>
#include <atomic>
#include <mutex>
#include <numeric>
#include <fstream>
#include <sstream>
#include <bitset>
#ifndef D
#define D 7
#endif
typedef unsigned long long ull; typedef long long ll; const int R=D+1, V=1<<D; typedef std::bitset<V> Bits; typedef std::vector<int> VI;
#define MUST(x) do{ if(!(x)){ std::printf("REJECTED line %d: %s\n",__LINE__,#x); std::fflush(stdout); std::_Exit(1);} }while(0)
const ll P=2147483647; static ll pw(ll a,ll e){ll r=1;a%=P;if(a<0)a+=P;while(e){if(e&1)r=r*a%P;a=a*a%P;e>>=1;}return r;}
// rows[0..n-1]: points. Returns key; if aut is given, also the number of cube symmetries that keep the set.
static ull key(const int*pt,int n,ll*aut=nullptr){
  ll inv[8]; for(int i=0;i<n;i++){int c[9]={0};for(int j=0;j<n;j++)c[__builtin_popcount(pt[i]^pt[j])]++;inv[i]=0;for(int d=0;d<=D;d++)inv[i]=inv[i]*9+c[d];}
  for(int rep=0;rep<2;rep++){ll nw[8];for(int i=0;i<n;i++){ull s=0;for(int j=0;j<n;j++){ull x=(ull)inv[j]*1000003ull+__builtin_popcount(pt[i]^pt[j])*7919ull+17;x*=0x2545F4914F6CDD1Dull;x^=x>>31;s+=x*x;}nw[i]=(ll)((s>>8)&0x7fffffffffffull);}for(int i=0;i<n;i++)inv[i]=nw[i];}
  int o[8];std::iota(o,o+n,0);std::sort(o,o+n,[&](int a,int b){return inv[a]<inv[b];}); int blk[9],nb=0;for(int i=0;i<n;i++)if(!i||inv[o[i]]!=inv[o[i-1]])blk[nb++]=i;blk[nb]=n;
  for(int b=0;b<nb;b++)std::sort(o+blk[b],o+blk[b+1]);
  ull best=~0ull;ll cnt=0;int full=(1<<n)-1;
  for(;;){ int col[D];for(int j=0;j<D;j++){int c=0;for(int i=0;i<n;i++)c|=(pt[o[i]]>>j&1)<<i;if(c&1)c^=full;col[j]=c;}std::sort(col,col+D);ull k=0;for(int j=0;j<D;j++)k=k<<8|(unsigned)col[j];if(k<best){best=k;cnt=1;}else if(k==best)cnt++;
    int b=0;while(b<nb&&!std::next_permutation(o+blk[b],o+blk[b+1]))b++;if(b==nb)break;}
  if(aut){ll m=cnt;int run=1;ull k=best;int prev=-1;for(int j=0;j<D;j++){int c=k&255;k>>=8;if(c==prev)m*=++run;else run=1;prev=c;}*aut=m;}return best;}
static void unkey(ull k,int n,int*pt){for(int i=0;i<n;i++)pt[i]=0;for(int j=0;j<D;j++){int c=k&255;k>>=8;for(int i=0;i<n;i++)pt[i]|=(c>>i&1)<<j;}}
struct Inv{int det;int a[R][R];}; // a[i].(1,x) = signed volume with point i replaced by x, times sign of det
static bool inverse(const int*pt,Inv&r){ll m[R][2*R];for(int i=0;i<R;i++){for(int j=0;j<2*R;j++)m[i][j]=0;for(int c=0;c<R;c++)m[i][c]=i?(pt[c]>>(i-1)&1):1;m[i][R+i]=1;}ll det=1;
  for(int c=0;c<R;c++){int p=c;while(p<R&&!m[p][c])p++;if(p==R)return false;if(p!=c){for(int j=0;j<2*R;j++)std::swap(m[p][j],m[c][j]);det=P-det;}det=det*m[c][c]%P;ll q=pw(m[c][c],P-2);for(int j=0;j<2*R;j++)m[c][j]=m[c][j]*q%P;for(int i=0;i<R;i++)if(i!=c&&m[i][c]){ll f=m[i][c];for(int j=0;j<2*R;j++)m[i][j]=(m[i][j]+(P-f)*m[c][j])%P;}}
  ll d=det>P/2?det-P:det;MUST(d>=-64&&d<=64&&d);r.det=(int)llabs(d);for(int i=0;i<R;i++)for(int j=0;j<R;j++){ll x=m[i][R+j]*r.det%P;if(x>P/2)x-=P;MUST(x>=-64&&x<=64);r.a[i][j]=(int)x;}return true;}
static inline int vol(const Inv&v,int i,int x){int s=v.a[i][0];for(int j=0;j<D;j++)if(x>>j&1)s+=v.a[i][j+1];return s;}
// Face rule (uses the theorem in lower dimension): a proper subset T of the points spans the smallest face of the cube that contains it,
// and the other points have determinant 1 or -1 in the coordinates that are constant on T.
static ll dmod(std::vector<std::vector<ll>> m){int n=m.size();ll d=1;for(int c=0;c<n;c++){int p=c;while(p<n&&!m[p][c])p++;if(p==n)return 0;if(p!=c){std::swap(m[p],m[c]);d=P-d;}d=d*m[c][c]%P;ll q=pw(m[c][c],P-2);for(int i=c+1;i<n;i++)if(m[i][c]){ll f=m[i][c]*q%P;for(int j=c;j<n;j++)m[i][j]=(m[i][j]+(P-f)*m[c][j])%P;}}return d;}
static bool byface(const int*p){for(int T=1;T<(1<<R)-1;T++){int a=V-1,o=0,t=0;for(int i=0;i<R;i++)if(T>>i&1){a&=p[i];o|=p[i];t++;}int fixed=(V-1)&~(a^o);if(__builtin_popcount(fixed)!=R-t)continue;std::vector<std::vector<ll>>m;for(int i=0;i<R;i++)if(!(T>>i&1)){std::vector<ll>r;for(int j=0;j<D;j++)if(fixed>>j&1)r.push_back(((p[i]>>j&1)-(a>>j&1)+P)%P);m.push_back(r);}ll d=dmod(m);if(d==1||d==P-1)return true;}return false;}
static std::unordered_map<ull,int> place; // class -> position in the certificate; unimodular classes have position -1
static thread_local std::unordered_map<ull,int> memo;
static int position(const int*s){int t[R];std::copy(s,s+R,t);std::sort(t,t+R);ull h=0;for(int i=0;i<R;i++)h=h<<8|(unsigned)t[i];auto it=memo.find(h);if(it!=memo.end())return it->second;auto q=place.find(key(t,R));MUST(q!=place.end());if(memo.size()>3000000)memo.clear();return memo[h]=q->second;}
struct Leaf{const VI&W;int cur;std::map<VI,int>done,fail; // is the simplex covered inside W, with classes before cur?
  bool cov(const VI&s,int dep){if(position(s.data())<cur)return true;if(!dep)return false;VI k=s;std::sort(k.begin(),k.end());if(done.count(k))return true;auto it=fail.find(k);if(it!=fail.end()&&it->second>=dep)return false;Inv v;MUST(inverse(k.data(),v));
    for(int pass=1;pass<=(dep>1?2:1);pass++)for(int x:W){if(std::binary_search(k.begin(),k.end(),x))continue;bool ok=true;for(int i=0;i<R&&ok;i++)if(vol(v,i,x)>0){VI t=k;t[i]=x;ok=pass==1?position(t.data())<cur:cov(t,dep-1);}if(ok){done[k]=1;return true;}}fail[k]=dep;return false;}};
static bool within(const VI&h,const Inv&v){for(int i=0;i<R;i++){int s=0;for(int j=0;j<R;j++)s+=v.a[i][j]*h[j];if(s<0)return false;}return true;} // h=(g,sum) is in the cone of the simplex
// every way to write (g,h) as a sum of g cube points: choose in each coordinate which of the g points have a one
static void sums(const VI&h,std::set<std::vector<int>>&out){int g=h[0];for(int j=1;j<=D;j++)MUST(h[j]>=0&&h[j]<=g);std::vector<VI>cur={VI(g,0)};for(int j=0;j<D;j++){std::vector<VI>nx;for(auto&c:cur)for(int m=0;m<1<<g;m++)if(__builtin_popcount(m)==h[j+1]){VI q=c;for(int i=0;i<g;i++)if(m>>i&1)q[i]|=1<<j;nx.push_back(q);}cur.swap(nx);}for(auto q:cur){std::sort(q.begin(),q.end());q.erase(std::unique(q.begin(),q.end()),q.end());out.insert(q);}}
struct Nd{int type;VI lab;std::vector<std::pair<VI,int>>ch;}; struct Job{ull k;int pos;std::vector<Nd>t;};
static std::atomic<ll> nleaf,nidp,nhyp;
static void check(const Job&J){int s[R];s[0]=0;{ull k=J.k;for(int i=R-1;i>0;i--){s[i]=k&(V-1);k>>=D;}}Inv I;MUST(inverse(s,I));MUST(I.det>1);int cur=J.pos;
  static thread_local std::map<VI,std::vector<VI>>sc; std::vector<char>seen(J.t.size(),0);
  struct Fr{int id;VI W;};std::vector<Fr>st;st.push_back({(int)J.t.size()-1,VI(s,s+R)});
  while(!st.empty()){Fr f=st.back();st.pop_back();MUST(f.id>=0&&f.id<(int)J.t.size()&&!seen[f.id]);seen[f.id]=1;const Nd&n=J.t[f.id];VI W=f.W;Bits b;for(int x:W){MUST(x>=0&&x<V);b[x]=1;}
    if(n.type==0){nleaf++;Leaf L{W,cur,{},{}};bool ok=false;for(int dep=1;dep<=4&&!ok;dep++)ok=L.cov(VI(s,s+R),dep);MUST(ok);continue;}
    MUST((int)n.lab.size()==R);
    if(n.type==1){nidp++;const VI&h=n.lab;MUST(h[0]>=2);bool in=within(h,I);for(size_t z=R;z<W.size()&&!in;z++)for(int i=0;i<R&&!in;i++){int t[R];std::copy(s,s+R,t);t[i]=W[z];Inv v;if(inverse(t,v))in=within(h,v);}MUST(in);
      auto it=sc.find(h);if(it==sc.end()){if(sc.size()>20000)sc.clear();std::set<VI>o;sums(h,o);it=sc.emplace(h,std::vector<VI>(o.begin(),o.end())).first;}
      std::vector<Bits>cb;for(auto&c:n.ch){Bits q;for(int x:c.first)q[x]=1;cb.push_back(q&~b);}
      for(auto&m:it->second){Bits q=b;for(int x:m)q[x]=1;bool ok=false;for(auto&c:cb)if((c&~q).none()){ok=true;break;}MUST(ok);}}
    else{MUST(n.type==2);nhyp++;int g=0,mx=0;VI supp;for(int j=0;j<D;j++){int a=n.lab[j+1];g=std::gcd(g,std::abs(a));mx=std::max(mx,std::abs(a));if(a)supp.push_back(j);}MUST(g==1&&mx>=2);auto val=[&](int x){int t=n.lab[0];for(int j=0;j<D;j++)if(x>>j&1)t+=n.lab[j+1];return t;};bool pos=false,neg=false;VI on;for(int x:W){int y=val(x);pos|=y>0;neg|=y<0;if(!y)on.push_back(x);}MUST(pos!=neg&&!on.empty());
      std::vector<std::vector<ll>>bs;VI pv;for(size_t i=1;i<on.size();i++){std::vector<ll>r;for(int j:supp)r.push_back(((on[i]>>j&1)-(on[0]>>j&1)+P)%P);for(size_t q=0;q<bs.size();q++){ll z=r[pv[q]];for(size_t j=0;j<r.size();j++)r[j]=(r[j]+(P-z)*bs[q][j])%P;}size_t j=0;while(j<r.size()&&!r[j])j++;if(j==r.size())continue;ll q=pw(r[j],P-2);for(auto&x:r)x=x*q%P;bs.push_back(r);pv.push_back((int)j);}MUST(bs.size()+1==supp.size());
      for(int x=0;x<V;x++){int y=val(x);if(pos?y<0:y>0){bool ok=false;for(auto&c:n.ch)ok|=c.first.size()==1&&c.first[0]==x;MUST(ok);}}}
    for(auto&c:n.ch){MUST(!c.first.empty());VI U=W;for(int x:c.first){MUST(x>=0&&x<V);if(!b[x])U.push_back(x);}st.push_back({c.second,U});}}}
int main(int ac,char**av){int T=atoi(av[1]); // 1. all classes of (D+1)-sets, by adding points; the orbit sizes must add up to all subsets
  std::vector<ull>L;{int z=0;L.push_back(key(&z,1));}for(int n=2;n<=R;n++){std::vector<std::vector<ull>>o(T);std::vector<std::thread>th;std::atomic<size_t>nx(0);for(int t=0;t<T;t++)th.emplace_back([&,t]{for(size_t i;(i=nx++)<L.size();){int p[R];unkey(L[i],n-1,p);for(int x=0;x<V;x++)if(std::find(p,p+n-1,x)==p+n-1){p[n-1]=x;o[t].push_back(key(p,n));}if(o[t].size()>(1u<<23)){std::sort(o[t].begin(),o[t].end());o[t].erase(std::unique(o[t].begin(),o[t].end()),o[t].end());}}});for(auto&t:th)t.join();std::vector<ull>N;for(auto&v:o)N.insert(N.end(),v.begin(),v.end());std::sort(N.begin(),N.end());N.erase(std::unique(N.begin(),N.end()),N.end());L.swap(N);}
  ll grp=V;for(int i=2;i<=D;i++)grp*=i;unsigned __int128 sum=0,all=1;for(int i=0;i<R;i++)all=all*(V-i)/(i+1);ll uni=0,deg=0,oth=0,fac=0;bool FR=ac>3;place.reserve(L.size());std::map<int,ll>dets;
  for(ull k:L){int p[R];unkey(k,R,p);ll a;MUST(key(p,R,&a)==k);MUST(grp%a==0);sum+=grp/a;Inv v;if(!inverse(p,v)){deg++;place[k]=2147483647;}else if(v.det==1){uni++;place[k]=-1;}else if(FR&&byface(p)){fac++;place[k]=-1;}else{oth++;place[k]=2147483646;}}
  MUST(sum==all);std::printf("classes %zu: degenerate %lld, unimodular %lld, by the face rule %lld, other %lld; orbit sizes add up to C(%d,%d)=%llu\n",L.size(),deg,uni,fac,oth,V,R,(ull)all);std::fflush(stdout);
  // 2. first pass: the order of the classes
  ll np=0;{std::ifstream f(av[2]);std::string l;while(std::getline(f,l))if(l[0]=='C'){ull k=strtoull(l.c_str()+1,nullptr,10);int s[R];s[0]=0;for(int i=R-1;i>0;i--){s[i]=k&(V-1);k>>=D;}auto it=place.find(key(s,R));MUST(it!=place.end()&&it->second==2147483646);it->second=(int)np++;}}
  std::printf("proved classes in the file %lld, without proof %lld\n",np,oth-np);std::fflush(stdout);
  // 3. second pass: every tree
  std::ifstream f(av[2]);std::mutex mu;int pos=0;auto rd=[&](Job&J){std::lock_guard<std::mutex>g(mu);std::string l;if(!std::getline(f,l))return false;char c;size_t n;std::istringstream h(l);h>>c>>J.k>>n;MUST(h&&c=='C');J.pos=pos++;J.t.assign(n,Nd());std::vector<std::string>ls(n);for(auto&x:ls)MUST((bool)std::getline(f,x));for(size_t i=0;i<n;i++){const char*q=ls[i].c_str();char*e;auto in=[&]{ll x=strtoll(q,&e,10);MUST(e!=q);q=e;return(int)x;};Nd&d=J.t[i];d.type=in();if(d.type){for(int j=0;j<R;j++)d.lab.push_back(in());int k=in();d.ch.resize(k);for(auto&c2:d.ch){int m=in();for(int j=0;j<m;j++)c2.first.push_back(in());c2.second=in();}}}return true;};
  std::vector<std::thread>th;for(int t=0;t<T;t++)th.emplace_back([&]{Job J;while(rd(J))check(J);});for(auto&t:th)t.join();MUST(pos==np);
  std::printf("trees %lld, leaves %lld, IDP nodes %lld, hyperplane nodes %lld\n%s\n",np,(ll)nleaf,(ll)nidp,(ll)nhyp,np==oth?"ACCEPTED":"INCOMPLETE");}

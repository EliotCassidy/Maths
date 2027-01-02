// Independent checker for the certificates of slabcov.cpp. It shares no code with the prover.
// usage: chkslab threads cert.  Compile with -O3 -std=c++17 -pthread -DD=5 (or 6, 7).
// Slab (m,b,h): all points have between b and b+h ones in the first m coordinates; g = number of those ones - b.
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
static int Sm,Sb,Sh; static inline int ones(int x){return __builtin_popcount(x&((1<<Sm)-1))-Sb;} static inline bool legal(int x){int y=ones(x);return y>=0&&y<=Sh;}
// columns in the slab form keep their values (marked by a ninth bit), the others may be complemented
static ull key(const int*pt,int n,ll*aut=nullptr){
  ll inv[8]; for(int i=0;i<n;i++){int c[9]={0};for(int j=0;j<n;j++)c[__builtin_popcount(pt[i]^pt[j])]++;inv[i]=0;for(int d=0;d<=D;d++)inv[i]=inv[i]*9+c[d];inv[i]=inv[i]*16+ones(pt[i])+8;}
  for(int rep=0;rep<2;rep++){ll nw[8];for(int i=0;i<n;i++){ull s=0;for(int j=0;j<n;j++){ull x=(ull)inv[j]*1000003ull+__builtin_popcount(pt[i]^pt[j])*7919ull+17;x*=0x2545F4914F6CDD1Dull;x^=x>>31;s+=x*x;}nw[i]=(ll)((s>>8)&0x7fffffffffffull);}for(int i=0;i<n;i++)inv[i]=nw[i];}
  int o[8];std::iota(o,o+n,0);std::sort(o,o+n,[&](int a,int b){return inv[a]<inv[b];}); int blk[9],nb=0;for(int i=0;i<n;i++)if(!i||inv[o[i]]!=inv[o[i-1]])blk[nb++]=i;blk[nb]=n;
  for(int b=0;b<nb;b++)std::sort(o+blk[b],o+blk[b+1]);
  ull best=~0ull;ll cnt=0;int full=(1<<n)-1;
  for(;;){ int col[D];for(int j=0;j<D;j++){int c=0;for(int i=0;i<n;i++)c|=(pt[o[i]]>>j&1)<<i;if(j<Sm)c|=256;else if(c&1)c^=full;col[j]=c;}std::sort(col,col+D);ull k=0;for(int j=0;j<D;j++)k=k<<9|(unsigned)col[j];if(k<best){best=k;cnt=1;}else if(k==best)cnt++;
    int b=0;while(b<nb&&!std::next_permutation(o+blk[b],o+blk[b+1]))b++;if(b==nb)break;}
  if(aut){ll m=cnt;int run=1;ull k=best;int prev=-1;for(int j=0;j<D;j++){int c=k&511;k>>=9;if(c==prev)m*=++run;else run=1;prev=c;}*aut=m;}return best;}
static void unkey(ull k,int n,int*pt){for(int i=0;i<n;i++)pt[i]=0;int a=0,b=Sm;for(int j=0;j<D;j++){int c=k&511;k>>=9;int t=c>>8?a++:b++;for(int i=0;i<n;i++)pt[i]|=(c>>i&1)<<t;}}
struct Inv{int det;int a[R][R];}; // a[i].(1,x) = signed volume with point i replaced by x, times sign of det
static bool inverse(const int*pt,Inv&r){ll m[R][2*R];for(int i=0;i<R;i++){for(int j=0;j<2*R;j++)m[i][j]=0;for(int c=0;c<R;c++)m[i][c]=i?(pt[c]>>(i-1)&1):1;m[i][R+i]=1;}ll det=1;
  for(int c=0;c<R;c++){int p=c;while(p<R&&!m[p][c])p++;if(p==R)return false;if(p!=c){for(int j=0;j<2*R;j++)std::swap(m[p][j],m[c][j]);det=P-det;}det=det*m[c][c]%P;ll q=pw(m[c][c],P-2);for(int j=0;j<2*R;j++)m[c][j]=m[c][j]*q%P;for(int i=0;i<R;i++)if(i!=c&&m[i][c]){ll f=m[i][c];for(int j=0;j<2*R;j++)m[i][j]=(m[i][j]+(P-f)*m[c][j])%P;}}
  ll d=det>P/2?det-P:det;MUST(d>=-64&&d<=64&&d);r.det=(int)llabs(d);for(int i=0;i<R;i++)for(int j=0;j<R;j++){ll x=m[i][R+j]*r.det%P;if(x>P/2)x-=P;MUST(x>=-64&&x<=64);r.a[i][j]=(int)x;}return true;}
static inline int vol(const Inv&v,int i,int x){int s=v.a[i][0];for(int j=0;j<D;j++)if(x>>j&1)s+=v.a[i][j+1];return s;}
// Face rule (uses the theorem in lower dimension): a proper subset T of the points spans the smallest face of the cube that contains it,
// and the other points have determinant 1 or -1 in the coordinates that are constant on T.
static ll dmod(std::vector<std::vector<ll>> m){int n=m.size();ll d=1;for(int c=0;c<n;c++){int p=c;while(p<n&&!m[p][c])p++;if(p==n)return 0;if(p!=c){std::swap(m[p],m[c]);d=P-d;}d=d*m[c][c]%P;ll q=pw(m[c][c],P-2);for(int i=c+1;i<n;i++)if(m[i][c]){ll f=m[i][c]*q%P;for(int j=c;j<n;j++)m[i][j]=(m[i][j]+(P-f)*m[c][j])%P;}}return d;}
static bool byface(const int*p){for(int T=1;T<(1<<R)-1;T++){int a=V-1,o=0,t=0;for(int i=0;i<R;i++)if(T>>i&1){a&=p[i];o|=p[i];t++;}int fixed=(V-1)&~(a^o);if(__builtin_popcount(fixed)!=R-t)continue;std::vector<std::vector<ll>>m;for(int i=0;i<R;i++)if(!(T>>i&1)){std::vector<ll>r;for(int j=0;j<D;j++)if(fixed>>j&1)r.push_back(((p[i]>>j&1)-(a>>j&1)+P)%P);m.push_back(r);}ll d=dmod(m);if(d==1||d==P-1)return true;}return false;}
// The same rule inside the facet g=0 of the polytope: T lies on g=0, spans the part of it where the coordinates constant on T are fixed, and the other
// points have determinant 1 or -1 in the coordinates (g, those constant on T).
static bool byfacet(const int*p){int Z=0;for(int i=0;i<R;i++)if(!ones(p[i]))Z|=1<<i;for(int T=Z;T;T=(T-1)&Z){int a=V-1,o=0,t=0;for(int i=0;i<R;i++)if(T>>i&1){a&=p[i];o|=p[i];t++;}int fixed=(V-1)&~(a^o);if(__builtin_popcount(fixed)!=D-t||!(((1<<Sm)-1)&~fixed))continue;std::vector<std::vector<ll>>m;for(int i=0;i<R;i++)if(!(T>>i&1)){std::vector<ll>r={ones(p[i])};for(int j=0;j<D;j++)if(fixed>>j&1)r.push_back(((p[i]>>j&1)-(a>>j&1)+P)%P);m.push_back(r);}ll d=dmod(m);if(d==1||d==P-1)return true;}return false;}
static std::unordered_map<ull,int> place; // class -> position in the certificate; unimodular classes have position -1
static thread_local std::unordered_map<ull,int> memo;
static int position(const int*s){int t[R];std::copy(s,s+R,t);std::sort(t,t+R);ull h=0;for(int i=0;i<R;i++)h=h<<8|(unsigned)t[i];auto it=memo.find(h);if(it!=memo.end())return it->second;auto q=place.find(key(t,R));int z=2147483647;if(q!=place.end())z=q->second;else{for(int i=0;i<R;i++)MUST(legal(t[i]));Inv v;MUST(inverse(t,v));if(v.det==1||byface(t)||byfacet(t))z=-1;}if(memo.size()>3000000)memo.clear();return memo[h]=z;}
struct Leaf{const VI&W;int cur;std::map<VI,int>done,fail; // is the simplex covered inside W, with classes before cur?
  bool cov(const VI&s,int dep){if(position(s.data())<cur)return true;if(!dep)return false;VI k=s;std::sort(k.begin(),k.end());if(done.count(k))return true;auto it=fail.find(k);if(it!=fail.end()&&it->second>=dep)return false;Inv v;MUST(inverse(k.data(),v));
    for(int pass=1;pass<=(dep>1?2:1);pass++)for(int x:W){if(std::binary_search(k.begin(),k.end(),x))continue;bool ok=true;for(int i=0;i<R&&ok;i++)if(vol(v,i,x)>0){VI t=k;t[i]=x;ok=pass==1?position(t.data())<cur:cov(t,dep-1);}if(ok){done[k]=1;return true;}}fail[k]=dep;return false;}};
static bool within(const VI&h,const Inv&v){for(int i=0;i<R;i++){int s=0;for(int j=0;j<R;j++)s+=v.a[i][j]*h[j];if(s<0)return false;}return true;} // h=(g,sum) is in the cone of the simplex
// every way to write (g,h) as a sum of g cube points: choose in each coordinate which of the g points have a one
static void sums(const VI&h,std::set<std::vector<int>>&out){int g=h[0];for(int j=1;j<=D;j++)MUST(h[j]>=0&&h[j]<=g);std::vector<VI>cur={VI(g,0)};for(int j=0;j<D;j++){std::vector<VI>nx;for(auto&c:cur)for(int m=0;m<1<<g;m++)if(__builtin_popcount(m)==h[j+1]){VI q=c;for(int i=0;i<g;i++)if(m>>i&1)q[i]|=1<<j;nx.push_back(q);}cur.swap(nx);}for(auto q:cur){std::sort(q.begin(),q.end());q.erase(std::unique(q.begin(),q.end()),q.end());out.insert(q);}}
struct Nd{int type;VI lab;std::vector<std::pair<VI,int>>ch;}; struct Job{int s[R];int pos;std::vector<Nd>t;};
static std::atomic<ll> nleaf,nidp,nhyp,none;
static void check(const Job&J){int s[R];std::copy(J.s,J.s+R,s);Inv I;MUST(inverse(s,I));MUST(I.det>1);int cur=J.pos;
  static thread_local std::map<VI,std::vector<VI>>sc; std::vector<char>seen(J.t.size(),0);
  struct Fr{int id;VI W;};std::vector<Fr>st;st.push_back({(int)J.t.size()-1,VI(s,s+R)});
  while(!st.empty()){Fr f=st.back();st.pop_back();MUST(f.id>=0&&f.id<(int)J.t.size()&&!seen[f.id]);seen[f.id]=1;const Nd&n=J.t[f.id];VI W=f.W;Bits b;for(int x:W){MUST(x>=0&&x<V&&legal(x));b[x]=1;}
    if(n.type==0){nleaf++;Leaf L{W,cur,{},{}};bool ok=false;for(int dep=1;dep<=4&&!ok;dep++)ok=L.cov(VI(s,s+R),dep);MUST(ok);continue;}
    MUST((int)n.lab.size()==R);
    if(n.type==1){nidp++;const VI&h=n.lab;MUST(h[0]>=2);bool in=within(h,I);for(size_t z=R;z<W.size()&&!in;z++)for(int i=0;i<R&&!in;i++){int t[R];std::copy(s,s+R,t);t[i]=W[z];Inv v;if(inverse(t,v))in=within(h,v);}MUST(in);
      auto it=sc.find(h);if(it==sc.end()){if(sc.size()>20000)sc.clear();std::set<VI>o;sums(h,o);it=sc.emplace(h,std::vector<VI>(o.begin(),o.end())).first;}
      std::vector<Bits>cb;for(auto&c:n.ch){Bits q;for(int x:c.first)q[x]=1;cb.push_back(q&~b);}
      for(auto&m:it->second){Bits q=b;bool can=true;for(int x:m){q[x]=1;can&=legal(x);}if(!can)continue;bool ok=false;for(auto&c:cb)if((c&~q).none()){ok=true;break;}MUST(ok);}}
    else if(n.type==5){none++;for(int x=0;x<V;x++)if(ones(x)==1){bool ok=b[x];for(auto&c:n.ch)ok|=c.first.size()==1&&c.first[0]==x;MUST(ok);}}
    else{MUST(n.type==2);nhyp++;int g=0,mx=0;VI supp;for(int j=0;j<D;j++){int a=n.lab[j+1];g=std::gcd(g,std::abs(a));mx=std::max(mx,std::abs(a));if(a)supp.push_back(j);}MUST(g==1&&mx>=2);auto val=[&](int x){int t=n.lab[0];for(int j=0;j<D;j++)if(x>>j&1)t+=n.lab[j+1];return t;};bool pos=false,neg=false;VI on;for(int x:W){int y=val(x);pos|=y>0;neg|=y<0;if(!y)on.push_back(x);}MUST(pos!=neg&&!on.empty());
      std::vector<std::vector<ll>>bs;VI pv;for(size_t i=1;i<on.size();i++){std::vector<ll>r;for(int j:supp)r.push_back(((on[i]>>j&1)-(on[0]>>j&1)+P)%P);for(size_t q=0;q<bs.size();q++){ll z=r[pv[q]];for(size_t j=0;j<r.size();j++)r[j]=(r[j]+(P-z)*bs[q][j])%P;}size_t j=0;while(j<r.size()&&!r[j])j++;if(j==r.size())continue;ll q=pw(r[j],P-2);for(auto&x:r)x=x*q%P;bs.push_back(r);pv.push_back((int)j);}MUST(bs.size()+1==supp.size());
      for(int x=0;x<V;x++)if(legal(x)){int y=val(x);if(pos?y<0:y>0){bool ok=false;for(auto&c:n.ch)ok|=c.first.size()==1&&c.first[0]==x;MUST(ok);}}}
    for(auto&c:n.ch){MUST(!c.first.empty());VI U=W;for(int x:c.first){MUST(x>=0&&x<V);if(!b[x])U.push_back(x);}st.push_back({c.second,U});}}}
static std::vector<ull> targets(int T){ // all pairs: top point v with h, and D points with g=0 that are unimodular in g=0
  int v=(1<<(Sb+Sh))-1;std::vector<int>F;for(int x=0;x<V;x++)if(!ones(x))F.push_back(x);std::vector<ull>L={key(&v,1)};
  for(int n=2;n<=R;n++){std::vector<std::vector<ull>>o(T);std::vector<std::thread>th;std::atomic<size_t>nx(0);for(int t=0;t<T;t++)th.emplace_back([&,t]{for(size_t i;(i=nx++)<L.size();){int p[R];unkey(L[i],n-1,p);for(int x:F)if(std::find(p,p+n-1,x)==p+n-1){p[n-1]=x;o[t].push_back(key(p,n));}if(o[t].size()>(1u<<22)){std::sort(o[t].begin(),o[t].end());o[t].erase(std::unique(o[t].begin(),o[t].end()),o[t].end());}}});for(auto&t:th)t.join();std::vector<ull>N;for(auto&x:o)N.insert(N.end(),x.begin(),x.end());std::sort(N.begin(),N.end());N.erase(std::unique(N.begin(),N.end()),N.end());L.swap(N);}
  ll grp=1;for(int i=2;i<=Sm;i++)grp*=i;for(int i=2;i<=D-Sm;i++)grp*=i;grp<<=D-Sm;ll tops=0;for(int x=0;x<V;x++)tops+=ones(x)==Sh;unsigned __int128 all=tops,sum=0;for(int i=0;i<D;i++)all=all*(F.size()-i)/(i+1);
  std::vector<ull>out;for(ull k:L){int p[R];unkey(k,R,p);ll a;MUST(key(p,R,&a)==k);MUST(grp%a==0);sum+=grp/a;Inv v;if(inverse(p,v)&&v.det==Sh)out.push_back(k);}MUST(sum==all);return out;}
int main(int ac,char**av){int T=atoi(av[1]);std::ifstream f(av[2]);std::string l;bool more=(bool)std::getline(f,l);ll A=0,O=0;int closed=0,slabs=0;
  while(more){{char c;std::istringstream h(l);h>>c>>Sm>>Sb>>Sh;MUST(h&&c=='S');MUST(Sm>=3&&Sm<=D&&Sb>=1&&Sh>=2&&Sb+Sh<=Sm);}place.clear();nleaf=nidp=nhyp=none=0;
    std::vector<ull>goal=targets(T);std::atomic<ll>fac(0);std::vector<ull>need;for(ull k:goal){int p[R];unkey(k,R,p);if(byface(p)||byfacet(p))fac++;else need.push_back(k);}
    std::vector<Job>js;ll lemmas=0;more=false;while(std::getline(f,l)){if(l[0]=='S'){more=true;break;}std::istringstream h(l);char c;h>>c;MUST(c=='C');js.emplace_back();Job&J=js.back();for(int i=0;i<R;i++)h>>J.s[i];size_t n;h>>n;MUST((bool)h);J.pos=js.size()-1;J.t.assign(n,Nd());
      for(auto&d:J.t){MUST((bool)std::getline(f,l));const char*q=l.c_str();char*e;auto in=[&]{ll x=strtoll(q,&e,10);MUST(e!=q);q=e;return(int)x;};d.type=in();if(d.type){for(int j=0;j<R;j++)d.lab.push_back(in());int k=in();d.ch.resize(k);for(auto&c2:d.ch){int m=in();for(int j=0;j<m;j++)c2.first.push_back(in());c2.second=in();}}}
      for(int i=0;i<R;i++)MUST(legal(J.s[i]));ull k=key(J.s,R);MUST(!place.count(k));place[k]=J.pos;}
    std::atomic<size_t>nx(0);std::vector<std::thread>th;for(int t=0;t<T;t++)th.emplace_back([&]{memo.clear();for(size_t i;(i=nx++)<js.size();)check(js[i]);});for(auto&t:th)t.join();
    ll open=0;for(ull k:need)open+=!place.count(k);lemmas=js.size()-(need.size()-open);A+=goal.size();O+=open;slabs++;closed+=!open;
    std::printf("slab m %d b %d h %d: cases %zu, by faces %lld, trees %zu (lemmas %lld), leaves %lld, IDP %lld, hyperplane %lld, height one %lld, without proof %lld%s\n",Sm,Sb,Sh,goal.size(),(ll)fac,js.size(),lemmas,(ll)nleaf,(ll)nidp,(ll)nhyp,(ll)none,open,open?"":" CLOSED");std::fflush(stdout);}
  std::printf("slabs %d, closed %d, cases %lld, without proof %lld\n",slabs,closed,A,O);}

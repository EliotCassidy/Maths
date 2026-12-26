// My own checker for the certificates behind Theorem D6 (code/alln/cert). No code shared with covt.cpp / chk.cpp.
// Simplex = bit mask of D+1 cube points. By x->x^v a simplex is moved to one containing 0; table T: (mask containing 0) -> class.
// Completeness: number of table entries must equal my own count of simplices containing 0 with |det|>=2.
// usage: d6c cert threads [mutate seed]   mutate: 0 none, 1 drop one child, 2 delete one class, 3 change a normal/target entry, 4 turn an inner node into a leaf
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <unordered_map>
#include <unordered_set>
#include <algorithm>
#include <numeric>
#include <thread>
#include <atomic>
#include <mutex>
#include <random>
using namespace std; typedef uint64_t U; typedef long long ll;
#ifndef D
#define D 6
#endif
const int V=1<<D; const U ALL=(D==6)?~0ull:((1ull<<V)-1);
static inline int bit(int x,int j){return x>>j&1;}
// fraction-free Gauss-Jordan on n x m integer matrix; returns det of the left n x n block, afterwards left block = det*I
template<int M> static ll ffgj(ll a[D][M],int n,int m){ ll prev=1; int sg=1; for(int k=0;k<n;k++){ int p=k; while(p<n&&!a[p][k]) p++; if(p==n) return 0; if(p!=k){for(int j=0;j<m;j++) swap(a[p][j],a[k][j]); sg=-sg;} ll pk=a[k][k]; for(int i=0;i<n;i++) if(i!=k){ ll f=a[i][k]; for(int j=0;j<m;j++) a[i][j]=(pk*a[i][j]-f*a[k][j])/prev; } prev=pk; } if(sg<0){ for(int i=0;i<n;i++) for(int j=0;j<m;j++) a[i][j]=-a[i][j]; return -prev; } return prev; }
struct Sx{ int v[D+1]; ll det; ll adj[D][D]; }; // lambda_{i+1} = sum_j (x-v0)_j adj[j][i] / det
static Sx mk(U m){ Sx s; int n=0; for(U t=m;t;t&=t-1) s.v[n++]=__builtin_ctzll(t); ll a[D][2*D]; // rows j: coordinates, columns i: edge vectors ; solve A lam = y
  for(int j=0;j<D;j++) for(int i=0;i<D;i++){ a[j][i]=bit(s.v[i+1],j)-bit(s.v[0],j); a[j][D+i]=i==j; } s.det=ffgj<2*D>(a,D,2*D); if(s.det) for(int i=0;i<D;i++) for(int j=0;j<D;j++) s.adj[j][i]=a[i][D+j]; return s; }
// barycentric coordinates times |det| of the point y/g (scaled by g)
static void bar(const Sx&s,const int*y,int g,ll*b){ ll t=0; for(int i=0;i<D;i++){ ll z=0; for(int j=0;j<D;j++) z+=(y[j]-g*bit(s.v[0],j))*s.adj[j][i]; if(s.det<0) z=-z; b[i+1]=z; t+=z; } b[0]=g*llabs(s.det)-t; }
// ---- class table
struct Tab{ vector<U> k; vector<uint16_t> c; U mask; size_t n=0; void init(int lg){k.assign(1ull<<lg,0); c.assign(1ull<<lg,0); mask=(1ull<<lg)-1;} static U h(U x){x^=x>>31; x*=0x9E3779B97F4A7C15ull; x^=x>>29; x*=0xBF58476D1CE4E5B9ull; return x^(x>>32);} uint16_t*at(U x,bool ins){U i=h(x)&mask; while(k[i]&&k[i]!=x) i=(i+1)&mask; if(!k[i]){if(!ins) return nullptr; k[i]=x; c[i]=0; n++;} return &c[i];} } T;
static U shift(U m,int v){ U r=0; for(U t=m;t;t&=t-1) r|=1ull<<(__builtin_ctzll(t)^v); return r; }
static int cls(U m){ auto p=T.at(shift(m,__builtin_ctzll(m)),false); return p?*p:0; } // 0: not in the table
struct Node{ int t; U W; int h[D+1]; vector<pair<U,int>> ch; }; struct Cert{ int d; U m; vector<Node> t; };
static atomic<long> nl,ni,nh; static atomic<int> bad;
// covered[mask] by least fixpoint with bounded depth
struct Cov{ U W; int cur; unordered_map<U,int> no; unordered_set<U> yes; 
  bool ok(U s,const Sx&S){ if(llabs(S.det)==1) return true; int c=cls(s); if(!c) return false; return c<cur; }
  bool go(U s,int dep){ if(yes.count(s)) return true; Sx S=mk(s); if(!S.det) abort(); if(ok(s,S)) return true; if(!dep) return false; auto it=no.find(s); if(it!=no.end()&&it->second>=dep) return false;
    for(U t=W&~s;t;t&=t-1){ int x=__builtin_ctzll(t),y[D]; for(int j=0;j<D;j++) y[j]=bit(x,j); ll b[D+1]; bar(S,y,1,b); bool g=true; for(int i=0;i<=D&&g;i++) if(b[i]>0) g=go((s&~(1ull<<S.v[i]))|1ull<<x,dep-1); if(g){yes.insert(s); return true;} } no[s]=dep; return false; } };
static bool inconv(U W,const int*h,int g){ vector<int> w; for(U t=W;t;t&=t-1) w.push_back(__builtin_ctzll(t)); int n=w.size(); vector<int> ix(D+1); iota(ix.begin(),ix.end(),0); for(;;){ U s=0; for(int i:ix) s|=1ull<<w[i]; Sx S=mk(s); if(S.det){ ll b[D+1]; bar(S,h,g,b); bool k=true; for(int i=0;i<=D;i++) if(b[i]<0) k=false; if(k) return true; } int i=D; while(i>=0&&ix[i]==n-(D+1)+i) i--; if(i<0) return false; ix[i]++; for(int j=i+1;j<=D;j++) ix[j]=ix[j-1]+1; } }
static mutex mu; static unordered_map<U,vector<U>> splits;
static const vector<U>& allsplits(const int*h,int g){ U key=g; for(int j=0;j<D;j++) key=key*16+h[j]; lock_guard<mutex> l(mu); auto it=splits.find(key); if(it!=splits.end()) return it->second; // column by column: which of the g summands has a one in coordinate j
  vector<vector<int>> cur={vector<int>(g,0)}; for(int j=0;j<D;j++){ vector<vector<int>> nx; if(h[j]<0||h[j]>g) {cur.clear();break;} for(auto&r:cur) for(int s=0;s<(1<<g);s++) if(__builtin_popcount(s)==h[j]){ auto q=r; for(int i=0;i<g;i++) if(s>>i&1) q[i]|=1<<j; sort(q.begin(),q.end()); nx.push_back(q);} sort(nx.begin(),nx.end()); nx.erase(unique(nx.begin(),nx.end()),nx.end()); cur.swap(nx);} vector<U> o; for(auto&r:cur){U m=0; for(int x:r) m|=1ull<<x; o.push_back(m);} return splits[key]=o; }
static int rankz(vector<vector<ll>> a){ int r=0; if(a.empty()) return 0; int m=a[0].size(); for(int c=0;c<m;c++){ size_t p=r; while(p<a.size()&&!a[p][c]) p++; if(p==a.size()) continue; swap(a[p],a[r]); for(size_t i=r+1;i<a.size();i++) if(a[i][c]){ ll f=a[i][c],q=a[r][c],g=0; for(int j=0;j<m;j++){a[i][j]=a[i][j]*q-a[r][j]*f; g=std::gcd(g,llabs(a[i][j]));} if(g>1) for(auto&x:a[i]) x/=g; } r++; } return r; }
#define NEED(x) do{ if(!(x)){ if(why) *why=#x; return false; } }while(0)
static bool check(const Cert&C,int id,const char**why){ NEED(__builtin_popcountll(C.m)==D+1); { Sx S=mk(C.m); NEED(llabs(S.det)==C.d&&C.d>1);} int n=C.t.size(); NEED(n>0&&C.t[n-1].W==C.m);
  for(int i=0;i<n;i++){ const Node&N=C.t[i]; NEED((N.W&C.m)==C.m); 
    if(N.t==0){ nl++; Cov c; c.W=N.W; c.cur=id; bool g=false; for(int dep=1;dep<=4&&!g;dep++) g=c.go(C.m,dep); NEED(g); continue; }
    for(auto&q:N.ch) NEED(q.second>=0&&q.second<i&&C.t[q.second].W==(N.W|q.first));
    // a possible set e of further vertices is handled if some child assumes no more than W|e
    auto handled=[&](U e){ for(auto&q:N.ch) if(!(C.t[q.second].W&~(N.W|e))) return true; return false; };
    if(N.t==1){ ni++; int g=N.h[0]; NEED(g>=2&&g<=8); NEED(inconv(N.W,N.h+1,g)); for(U e:allsplits(N.h+1,g)) NEED(handled(e)); }
    else { NEED(N.t==2); nh++; int g=0,mx=0; vector<int> I; for(int j=0;j<D;j++){int a=abs(N.h[j+1]); g=std::gcd(g,a); mx=max(mx,a); if(a) I.push_back(j);} NEED(g==1); NEED(mx>=2); int lo=0,hi=0; vector<vector<ll>> on; for(int x=0;x<V;x++) if(N.W>>x&1){ int s=N.h[0]; for(int j=0;j<D;j++) s+=bit(x,j)*N.h[j+1]; lo=min(lo,s); hi=max(hi,s); if(!s){ vector<ll> r={1}; for(int j:I) r.push_back(bit(x,j)); on.push_back(r);} } NEED((lo<0)!=(hi>0)); NEED(rankz(on)==(int)I.size()); // homogeneous rank |I| = affine codimension 1
      for(int x=0;x<V;x++){ int s=N.h[0]; for(int j=0;j<D;j++) s+=bit(x,j)*N.h[j+1]; if(lo<0?s>0:s<0) NEED(handled(1ull<<x)); } } }
  return true; }
int main(int argc,char**av){ int nt=atoi(av[2]),mut=argc>3?atoi(av[3]):0; mt19937 rng(argc>4?atoi(av[4]):1); vector<Cert> C; FILE*f=fopen(av[1],"r"); char c; int d,k; unsigned long long m,w;
  while(fscanf(f," %c %d %llu %d",&c,&d,&m,&k)==4){ if(c!='C') return puts("bad file"),1; Cert X; X.d=d; X.m=m; X.t.resize(k); for(auto&n:X.t){ if(fscanf(f,"%d %llu",&n.t,&w)!=2) return 1; n.W=w; if(n.t) for(int j=0;j<=D;j++) if(fscanf(f,"%d",&n.h[j])!=1) return 1; int q; if(fscanf(f,"%d",&q)!=1) return 1; for(int i=0;i<q;i++){int z; if(fscanf(f,"%llu %d",&w,&z)!=2) return 1; n.ch.push_back({(U)w,z});} } C.push_back(X); }
  if(mut==2) C.erase(C.begin()+rng()%C.size()); else if(mut){ for(;;){ auto&X=C[rng()%C.size()]; auto&n=X.t[rng()%X.t.size()]; if(!n.t) continue; if(mut==1) n.ch.erase(n.ch.begin()+rng()%n.ch.size()); else if(mut==3) n.h[rng()%(D+1)]+=rng()%2?1:-1; else {n.t=0; n.ch.clear();} break; } }
  // table
  vector<array<int,D>> P; { array<int,D> p; iota(p.begin(),p.end(),0); do P.push_back(p); while(next_permutation(p.begin(),p.end())); } vector<vector<uint8_t>> mp(P.size(),vector<uint8_t>(V)); for(size_t a=0;a<P.size();a++) for(int x=0;x<V;x++){int y=0; for(int j=0;j<D;j++) y|=bit(x,j)<<P[a][j]; mp[a][x]=y;}
  T.init(D==6?25:18); for(size_t i=0;i<C.size();i++) for(U t=C[i].m;t;t&=t-1){ U s=shift(C[i].m,__builtin_ctzll(t)); for(auto&q:mp){ U r=0; for(U u=s;u;u&=u-1) r|=1ull<<q[__builtin_ctzll(u)]; auto e=T.at(r,true); if(*e&&*e!=i+1) return puts("two classes are equivalent"),1; *e=i+1; } }
  // own count of simplices containing 0 with |det|>=2; each must be in the table
  atomic<U> big{0},uni{0},deg{0},miss{0}; { atomic<int> nx{1}; vector<thread> th; for(int a=0;a<nt;a++) th.emplace_back([&]{ for(;;){ int lo=nx++; if(lo>V-D) break; U b=0,u=0,z=0,ms=0; vector<int> s(D); // elimination kept incrementally: recursion over increasing points
        struct R{ ll r[D][D]; int pv[D]; }; auto rec=[&](auto&self,int dep,int from,R&R0,ll,U mask)->void{ if(dep==D){ ll a[D][D]; int i=0; for(U t=mask&~1ull;t;t&=t-1,i++) for(int j=0;j<D;j++) a[i][j]=bit(__builtin_ctzll(t),j); ll e=llabs(ffgj<D>(a,D,D)); if(e==0) z++; else if(e==1) u++; else { b++; auto p=T.at(mask,false); if(!p) ms++; else if(C[*p-1].d!=e) ms++; } return; } for(int x=from;x<V;x++) self(self,dep+1,x+1,R0,0,mask|1ull<<x); }; R r0; rec(rec,1,lo+1,r0,0,1ull|1ull<<lo); big+=b; uni+=u; deg+=z; miss+=ms; } }); for(auto&t:th) t.join(); }
  printf("D=%d classes %zu; simplices through 0: degenerate %llu unimodular %llu index>=2 %llu; table entries %zu; missing %llu\n",D,C.size(),(unsigned long long)deg,(unsigned long long)uni,(unsigned long long)big,T.n,(unsigned long long)miss); bool full=miss==0&&T.n==big; fflush(stdout);
  atomic<size_t> nx{0}; vector<thread> th; mutex pm; for(int a=0;a<nt;a++) th.emplace_back([&]{ for(;;){ size_t i=nx++; if(i>=C.size()) break; const char*why=""; if(!check(C[i],i+1,&why)){ if(bad++<3){ lock_guard<mutex> l(pm); printf("class %zu fails: %s\n",i+1,why);} } } }); for(auto&t:th) t.join();
  printf("leaves %ld, splits %ld, hyperplanes %ld, failing classes %d -> %s\n",(long)nl,(long)ni,(long)nh,(int)bad,full&&!bad?"ACCEPTED":"REJECTED"); }

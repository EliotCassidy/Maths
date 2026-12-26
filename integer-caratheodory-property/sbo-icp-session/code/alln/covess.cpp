// WUC prover for D-dimensional members of the class C (0/1 polytopes with IDP; common-base facet restriction), all degrees at once.
// c++ -O3 -march=native -std=c++17 -DD=6 cov.cpp -o cov6
#include <algorithm>
#include <atomic>
#include <thread>
#include <mutex>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <map>
#include <set>
#include <unordered_map>
#include <vector>
#include <numeric>
using namespace std; typedef uint64_t M; typedef long long ll;
#ifndef D
#define D 5
#endif
const int K=D+1,NV=1<<D; static ll binom[NV+1][K+2];
static inline M bit(int i){return M(1)<<i;}
static inline int pop(M w){return __builtin_popcountll(w);}
struct Bas{ int c[K]; };
static atomic<uint64_t>*good; // bit per K-subset: every member of C containing this simplex covers it
static ll idx(const int*c){ll a=0; for(int i=0;i<K;i++) a+=binom[c[i]][i+1]; return a;}
static inline bool isgood(ll i){return good[i>>6].load(memory_order_relaxed)>>(i&63)&1;}
static inline void setgood(ll i){good[i>>6].fetch_or(1ull<<(i&63),memory_order_relaxed);}
static int det(const int*c){ // homogenized columns, Bareiss
  int a[K][K]; for(int i=0;i<K;i++){a[0][i]=1; for(int j=0;j<D;j++) a[j+1][i]=c[i]>>j&1;}
  int p=1,s=1; for(int i=0;i<K-1;i++){int q=i; while(q<K&&!a[q][i]) q++; if(q==K) return 0; if(q!=i){for(int j=0;j<K;j++) swap(a[q][j],a[i][j]); s=-s;}
    for(int j=i+1;j<K;j++) for(int k=i+1;k<K;k++) a[j][k]=(a[i][i]*a[j][k]-a[j][i]*a[i][k])/p; p=a[i][i];} return s*a[K-1][K-1];}
// adj: d*B^{-1} (d=|det|>0) ; returns d
static int adj(const int*c,int A[K][K]){ // Gauss-Jordan fraction free on [B|I]
  ll a[K][2*K]; memset(a,0,sizeof a); for(int i=0;i<K;i++){a[0][i]=1; for(int j=0;j<D;j++) a[j+1][i]=c[i]>>j&1; a[i][K+i]=1;}
  ll p=1; for(int i=0;i<K;i++){int q=i; while(q<K&&!a[q][i]) q++; if(q==K) return 0; if(q!=i) for(int j=0;j<2*K;j++) swap(a[q][j],a[i][j]);
    for(int j=0;j<K;j++) if(j!=i){ll f=a[j][i]; for(int k=0;k<2*K;k++) a[j][k]=(a[i][i]*a[j][k]-f*a[i][k])/p;} p=a[i][i];}
  int s=p<0?-1:1; for(int i=0;i<K;i++) for(int j=0;j<K;j++) A[i][j]=(int)a[i][K+j]*s; return abs((int)p);}
static inline void coords(int A[K][K],int v,int*u){for(int i=0;i<K;i++){int s=A[i][0]; for(int j=0;j<D;j++) if(v>>j&1) s+=A[i][j+1]; u[i]=s;}}
static M maskof(const int*c){M m=0; for(int i=0;i<K;i++) m|=bit(c[i]); return m;}
static void cols(M m,int*c){int k=0; for(;m;m&=m-1) c[k++]=__builtin_ctzll(m);}
struct H{ M m; bool operator==(const H&o)const{return m==o.m;} };
struct Cov{ M W; unordered_map<M,int> yes,no; long work=0,cap=1L<<60;
  bool cov(M B,int dep){ int c[K]; cols(B,c); if(isgood(idx(c))) return true; if(dep==0) return false;
    auto y=yes.find(B); if(y!=yes.end()&&y->second<=dep) return true; auto n=no.find(B); if(n!=no.end()&&n->second>=dep) return false;
    if(++work>cap) return false;
    int A[K][K]; adj(c,A); int u[K]; vector<pair<int,int>> ord; 
    for(M r=W&~B;r;r&=r-1){int v=__builtin_ctzll(r); coords(A,v,u); int bad=0; for(int i=0;i<K;i++) if(u[i]>0){int e[K]; cols((B^bit(c[i]))|bit(v),e); bad+=!isgood(idx(e));} if(!bad){yes[B]=dep; return true;} ord.push_back({bad,v});}
    if(dep>1){ sort(ord.begin(),ord.end()); for(auto&o:ord){int v=o.second; coords(A,v,u); bool ok=true; for(int i=0;i<K&&ok;i++) if(u[i]>0) ok=cov((B^bit(c[i]))|bit(v),dep-1); if(ok){yes[B]=dep; return true;}}}
    no[B]=dep; return false;} };
static int CD=3; static long WCAP=200000;
static bool covered(M W,M S){Cov C; C.W=W; C.cap=WCAP; for(int d=1;d<=CD;d++) if(C.cov(S,d)) return true; return false;}
typedef array<int,K> Vec;
static void splitrec(const Vec&h,int g,int last,Vec r,M cur,vector<M>&out,M W,M forb){ // g vertices left, indices >= last
  if(g==0){for(int j=0;j<K;j++) if(r[j]) return; out.push_back(cur); return;}
  int must=0,can=0; for(int j=0;j<D;j++){if(r[j+1]<0||r[j+1]>g) return; if(r[j+1]==g) must|=1<<j; if(r[j+1]>0) can|=1<<j;}
  for(int v=can;;v=(v-1)&can){ if((v&must)==must&&v>=last&&!(forb&bit(v))){Vec q=r; q[0]--; for(int j=0;j<D;j++) q[j+1]-=v>>j&1; splitrec(h,g-1,v,q,cur|bit(v),out,W,forb);} if(!v) break;}
}
static vector<M> minimal(vector<M> L){ sort(L.begin(),L.end(),[](M a,M b){int x=pop(a),y=pop(b); return x!=y?x<y:a<b;}); L.erase(unique(L.begin(),L.end()),L.end()); vector<M> o; for(M a:L){bool d=false; for(M b:o) if((b&~a)==0){d=true;break;} if(!d) o.push_back(a);} return o;}
struct Opt{ int type; Vec h; vector<M> br; vector<int> nrm; };
static int MAXG=3;
static void blocks(M W,M B,set<Vec>&hs){ int c[K]; cols(B,c); int A[K][K]; int d=adj(c,A); if(d<2) return; set<Vec> R; R.insert(Vec{}); // residues
  for(int j=0;j<K;j++){ vector<Vec> cur(R.begin(),R.end()); for(auto&z:cur) for(int t=1;t<d;t++){Vec q; for(int i=0;i<K;i++) q[i]=((z[i]+t*A[i][j])%d+d)%d; R.insert(q);} }
  for(auto&z:R){ int s=0; for(int x:z) s+=x; if(!s) continue; s/=d; if(s>MAXG) continue; Vec h{}; for(int i=0;i<K;i++){h[0]+=z[i]; for(int j=0;j<D;j++) if(c[i]>>j&1) h[j+1]+=z[i];} for(int&x:h){assert(x%d==0); x/=d;} hs.insert(h);} }
static thread_local map<Vec,vector<M>> spc;
static const vector<M>& splits(const Vec&h){auto it=spc.find(h); if(it!=spc.end()) return it->second; vector<M> o; splitrec(h,h[0],0,h,0,o,0,0); return spc[h]=o;}
// hyperplanes: exponents. All primitive normals with entries |a|<=D-1.. restricted list built from simplices facets of W: enumerate D-subsets of W for full facets; plus projected ones from a global list.
struct Hyp{ array<signed char,K> a; M on,pos,neg; }; static vector<Hyp> hyps; // a0 + a.x ; non-network primitive normals, whose zero set in the cube spans codim 1 (in the support coordinates)
static int rankOn(M on,int supp){ // affine rank (homogenized) of points restricted to supp coordinates
  int n=0; double x; (void)x; ll a[K][K]; int r=0; vector<array<ll,K>> bs; vector<int> pv; for(;on;on&=on-1){int v=__builtin_ctzll(on); array<ll,K> q; q[0]=1; for(int j=0;j<D;j++) q[j+1]=(supp>>j&1)?(v>>j&1):0;
    for(size_t i=0;i<bs.size();i++) if(q[pv[i]]){ll f=q[pv[i]],g=bs[i][pv[i]]; for(int j=0;j<K;j++) q[j]=q[j]*g-f*bs[i][j]; ll gg=0; for(ll y:q) gg=std::gcd(gg,llabs(y)); if(gg) for(ll&y:q) y/=gg;}
    int p=0; while(p<K&&!q[p]) p++; if(p<K){bs.push_back(q); pv.push_back(p); r++;}} (void)a;(void)n; return r;}
static void buildhyps(int B){ // all primitive a with |a_j|<=B, max>=2
  vector<int> a(D,-B); while(true){ int g=0,mx=0,supp=0; for(int j=0;j<D;j++){g=std::gcd(g,abs(a[j])); mx=max(mx,abs(a[j])); if(a[j]) supp|=1<<j;} int f=0; while(f<D&&!a[f]) f++;
    if(g==1&&mx>=2&&a[f]>0){ int val[NV],lo=0,hi=0; for(int v=0;v<NV;v++){int s=0; for(int j=0;j<D;j++) if(v>>j&1) s+=a[j]; val[v]=s; lo=min(lo,s); hi=max(hi,s);} int ns=__builtin_popcount(supp);
      for(int b=lo+1;b<hi;b++){Hyp h; h.on=h.pos=h.neg=0; h.a[0]=-b; for(int j=0;j<D;j++) h.a[j+1]=a[j]; for(int v=0;v<NV;v++){if(val[v]==b) h.on|=bit(v); else if(val[v]>b) h.pos|=bit(v); else h.neg|=bit(v);} if(pop(h.on)>=ns&&rankOn(h.on,supp)==ns) hyps.push_back(h);} }
    int j=0; while(j<D&&a[j]==B) a[j++]=-B; if(j==D) break; a[j]++; } }
static void facetopts(M W,vector<Opt>&o,size_t maxbr){ for(auto&h:hyps){ bool p=W&h.pos,n=W&h.neg; if(p&&n) continue; M out= p?h.neg:h.pos; if(!p&&!n) continue; if((size_t)pop(out)>maxbr) continue; int supp=0; for(int j=0;j<D;j++) if(h.a[j+1]) supp|=1<<j; if(rankOn(W&h.on,supp)!=__builtin_popcount(supp)) continue;
    Opt q; q.type=1; for(int j=0;j<K;j++) q.nrm.push_back(h.a[j]); for(M r=out;r;r&=r-1) q.br.push_back(r&-r); o.push_back(q);} }
static thread_local long nodes=0; static long nodecap=2000; static int USEF=1;
struct Node{ M W; int type; Vec h; vector<int> nrm; vector<pair<M,int>> ch; }; static thread_local vector<Node> tree;
static int HB=1;
static bool prove(M W,M S,int dep,int&id){ // S target
  nodes++; if(covered(W,S)){id=tree.size(); tree.push_back({W,0,{},{},{}}); return true;} if(dep==0||nodes>nodecap) return false;
  vector<Opt> os; set<Vec> hs; blocks(W,S,hs);
  if(HB){ int c[K]; cols(S,c); int A[K][K]; adj(c,A); int u[K]; for(M r=W&~S;r;r&=r-1){int v=__builtin_ctzll(r); coords(A,v,u); for(int i=0;i<K;i++) if(u[i]>0){M B=(S^bit(c[i]))|bit(v); int e[K]; cols(B,e); if(!isgood(idx(e))) blocks(W,B,hs);}} }
  if(HB>1&&pop(W)<=K+4){ for(M s=W;s;s=(s-1)&W) if(pop(s)==K){int e[K]; cols(s,e); if(abs(det(e))>1) blocks(W,s,hs);} }
  for(auto&h:hs){ const vector<M>&sp=splits(h); vector<M> n; bool triv=false; for(M e:sp){ if(!(e&~W)){triv=true;break;} n.push_back(e&~W);} if(triv) continue; Opt q; q.type=0; q.h=h; q.br=minimal(n); os.push_back(q);} 
  if(USEF) facetopts(W,os,24);
  sort(os.begin(),os.end(),[](const Opt&a,const Opt&b){return a.br.size()<b.br.size();});
  struct Sc{int fail; int tot; int i; vector<M> bad;}; vector<Sc> sc; 
  for(size_t i=0;i<os.size();i++){ Sc s; s.i=i; s.fail=0; s.tot=os[i].br.size(); for(M e:os[i].br) if(!covered(W|e,S)){s.fail++; s.bad.push_back(e); if(dep==1) break;} sc.push_back(s); if(!s.fail) break; }
  sort(sc.begin(),sc.end(),[](const Sc&a,const Sc&b){return a.fail!=b.fail?a.fail<b.fail:a.tot<b.tot;});
  int tried=0; for(auto&s:sc){ if(s.fail&&dep==1) break; if(++tried>3) break; size_t mark=tree.size(); bool ok=true; vector<pair<M,int>> ch; 
    for(M e:s.bad){int k; if(!prove(W|e,S,dep-1,k)){ok=false;break;} ch.push_back({e,k});}
    if(ok){ for(M e:os[s.i].br) if(find(s.bad.begin(),s.bad.end(),e)==s.bad.end()){ch.push_back({e,(int)tree.size()}); tree.push_back({W|e,0,{},{},{}});} id=tree.size(); tree.push_back({W,os[s.i].type?2:1,os[s.i].h,os[s.i].nrm,ch}); return true;}
    tree.resize(mark); if(nodes>nodecap) break; }
  return false; }
static vector<array<int,NV>> sym; 
static M image(M w,int s,int o){M r=0; for(;w;w&=w-1) r|=bit(sym[s][__builtin_ctzll(w)^o]); return r;}
static M canon(M w){M b=~M(0); for(M r=w;r;r&=r-1){int o=__builtin_ctzll(r); for(size_t s=0;s<sym.size();s++){M a=image(w,s,o); if(a<b) b=a;}} return b;}
static void markorbit(M w){int c[K]; for(int o=0;o<NV;o++) for(size_t s=0;s<sym.size();s++){cols(image(w,s,o),c); setgood(idx(c));}}
int main(int ac,char**av){ for(int i=0;i<=NV;i++) for(int j=0;j<=K+1;j++) binom[i][j]=j?(i?binom[i-1][j-1]+binom[i-1][j]:0):1;
  double tl=ac>1?atof(av[1]):60; const char*of=ac>2?av[2]:"cert.txt"; USEF=ac>3?atoi(av[3]):1; int USE0=USEF;
  vector<int> p(D); iota(p.begin(),p.end(),0); do{array<int,NV> q; for(int i=0;i<NV;i++){q[i]=0; for(int j=0;j<D;j++) q[i]|=(i>>j&1)<<p[j];} sym.push_back(q);}while(next_permutation(p.begin(),p.end()));
  ll tot=binom[NV][K]; good=new atomic<uint64_t>[tot/64+1](); int NT=ac>4?atoi(av[4]):1;
  // classes of K-subsets by orderly extension
  set<M> L={1}; for(int k=2;k<=K;k++){set<M> N; for(M w:L) for(int v=0;v<NV;v++) if(!(w>>v&1)) N.insert(canon(w|bit(v))); L.swap(N); fprintf(stderr,"%d-sets: %zu classes\n",k,L.size());}
  map<int,vector<M>> cl; for(M w:L){int c[K]; cols(w,c); int d=abs(det(c)); if(d) cl[d].push_back(w);} 
  for(auto&q:cl) printf("index %d: %zu classes\n",q.first,q.second.size()); 
  for(M w:cl[1]) markorbit(w); if(USE0) buildhyps(D==5?3:4); printf("non-network hyperplanes %zu\n",hyps.size()); fflush(stdout);
  vector<pair<int,M>> todo; for(auto&q:cl) if(q.first>1) for(M w:q.second) todo.push_back({q.first,w});
  FILE*f=fopen(of,"w"); auto t0=chrono::steady_clock::now(); auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();}; int done=0; struct Lv{int cd; long wc,nc; int dep;}; vector<Lv> lv={{1,1000,1,1},{2,3000,1,1},{3,20000,1,1},{3,20000,30,2},{3,200000,300,3},{4,1000000,3000,5},{4,3000000,30000,8}}; mutex mu;
  int ESS=USEF==2; if(ESS) USEF=0; int essn=0;
  auto sweep=[&](int maxl){ for(int lev=0;lev<maxl&&!todo.empty();){ CD=lv[lev].cd; WCAP=lv[lev].wc; nodecap=lv[lev].nc; int dp=lv[lev].dep; vector<char> ok(todo.size(),0); atomic<size_t> nx(0); atomic<int> got(0);
    auto job=[&]{ for(size_t i;(i=nx++)<todo.size();){ auto&q=todo[i]; nodes=0; tree.clear(); int id; if(!prove(q.second,q.second,dp,id)) continue; got++; ok[i]=1; markorbit(q.second);} };
    vector<thread> th; for(int i=0;i<NT;i++) th.emplace_back(job); for(auto&t:th) t.join(); vector<pair<int,M>> rest; for(size_t i=0;i<todo.size();i++) if(!ok[i]) rest.push_back(todo[i]); todo.swap(rest); if(!got) lev++; else lev=0; } };
  if(ESS){ sweep(5); printf("IDP only: left %zu time %.1f\n",todo.size(),el()); fflush(stdout); while(!todo.empty()&&el()<tl){ USEF=1; bool any=false; for(int lev=0;lev<5&&!any;lev++){ CD=lv[lev].cd; WCAP=lv[lev].wc; nodecap=lv[lev].nc; for(size_t i=0;i<todo.size();i++){ nodes=0; tree.clear(); int id; auto q=todo[i]; if(!prove(q.second,q.second,lv[lev].dep,id)) continue; any=true; essn++; markorbit(q.second); todo.erase(todo.begin()+i); printf("essential %d: index %d pts",essn,q.first); for(M r=q.second;r;r&=r-1){printf(" "); int v=__builtin_ctzll(r); for(int j=0;j<D;j++) printf("%d",v>>j&1);} auto&n=tree.back(); printf(" type %d :",n.type); for(int x:n.nrm) printf(" %d",x); printf(" branches %zu nodes %zu",n.ch.size(),tree.size()); break; } }
      if(!any) break; USEF=0; sweep(5); printf(" -> left %zu time %.1f\n",todo.size(),el()); fflush(stdout);} }
  else for(size_t lev=0;lev<lv.size()&&!todo.empty();){ CD=lv[lev].cd; WCAP=lv[lev].wc; nodecap=lv[lev].nc; int dp=lv[lev].dep; vector<char> ok(todo.size(),0); atomic<size_t> nx(0); atomic<int> got(0);
    auto job=[&]{ for(size_t i;(i=nx++)<todo.size();){ if(el()>tl) return; auto&q=todo[i]; nodes=0; tree.clear(); int id; if(!prove(q.second,q.second,dp,id)) continue; got++; ok[i]=1; {lock_guard<mutex> g(mu); fprintf(f,"C %d %llu %zu\n",q.first,(unsigned long long)q.second,tree.size());
          for(auto&n:tree){fprintf(f,"%d %llu",n.type,(unsigned long long)n.W); if(n.type==1) for(int x:n.h) fprintf(f," %d",x); if(n.type==2) for(int x:n.nrm) fprintf(f," %d",x); fprintf(f," %zu",n.ch.size()); for(auto&c:n.ch) fprintf(f," %llu %d",(unsigned long long)c.first,c.second); fprintf(f,"\n");} fflush(f);} markorbit(q.second);} };
    vector<thread> th; for(int i=0;i<NT;i++) th.emplace_back(job); for(auto&t:th) t.join(); vector<pair<int,M>> rest; for(size_t i=0;i<todo.size();i++) if(!ok[i]) rest.push_back(todo[i]); todo.swap(rest); done+=got;
    printf("level %zu proved %d (total %d) left %zu time %.1f\n",lev,(int)got,done,todo.size(),el()); fflush(stdout); if(el()>tl) break; if((size_t)got*20<=todo.size()) lev++; else if(lev>0&&got*4>(int)todo.size()) lev--; }
  for(auto&q:todo) printf("OPEN index %d mask %llu\n",q.first,(unsigned long long)q.second);
}

// WUC prover, dimension D<=7, classes in a hash table keyed by a canonical form. c++ -O3 -march=native -std=c++17 -DD=7 covh.cpp -o covh7
// usage: covh tl cert mode threads    mode: 1 IDP+hyperplanes, 0 IDP only.  Classes with a coordinate row of weight 1 or D are "good" by the theorem in dimension D-1 (faces x_j=0/1).
#include <algorithm>
#include <array>
#include <atomic>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <map>
#include <mutex>
#include <numeric>
#include <set>
#include <thread>
#include <unordered_map>
#include <vector>
#include <string>
using namespace std; typedef uint64_t M; typedef long long ll; typedef unsigned __int128 W128;
#ifndef D
#define D 7
#endif
const int K=D+1,NV=1<<D; typedef vector<uint8_t> Set; // sorted list of cube points
static inline uint64_t mix(uint64_t x){x^=x>>31; x*=0x7fb5d329728ea185ull; x^=x>>27; x*=0x81dadef4bc2dd44dull; x^=x>>33; return x;}
// canonical key of a k-set of cube points under translations and coordinate permutations
static uint64_t canonkey(const uint8_t*p,int k){
  uint64_t bestsig=~0ull; int os[K+1],no=0; uint64_t cc[K+1][K+1]; 
  for(int o=0;o<k;o++){ int q[K+1],n=0; for(int i=0;i<k;i++) if(i!=o) q[n++]=p[i]^p[o]; uint64_t c[K+1],r[D]; for(int i=0;i<n;i++) c[i]=__builtin_popcount(q[i])+1;
    for(int t=0;t<3;t++){ for(int j=0;j<D;j++){uint64_t s=0; for(int i=0;i<n;i++) if(q[i]>>j&1) s+=mix(c[i]); r[j]=mix(s+17);} for(int i=0;i<n;i++){uint64_t s=0; for(int j=0;j<D;j++) if(q[i]>>j&1) s+=mix(r[j]^0x55); c[i]=mix(s+3*c[i]);} }
    uint64_t sig=0; for(int i=0;i<n;i++) sig+=mix(c[i]^0x1234567); if(sig<bestsig){bestsig=sig;no=0;} if(sig==bestsig){memcpy(cc[no],c,sizeof(uint64_t)*n); os[no++]=o;} }
  uint64_t best=~0ull; int n=k-1;
  for(int z=0;z<no;z++){ int o=os[z],q[K+1],m=0; for(int i=0;i<k;i++) if(i!=o) q[m++]=p[i]^p[o]; int ix[K+1]; for(int i=0;i<n;i++) ix[i]=i; uint64_t*c=cc[z]; sort(ix,ix+n,[&](int a,int b){return c[a]<c[b];});
    // permutations inside equal colours
    int st[K+2],nc=0; for(int i=0;i<n;i++) if(i==0||c[ix[i]]!=c[ix[i-1]]) st[nc++]=i; st[nc]=n; for(int g=0;g<nc;g++) sort(ix+st[g],ix+st[g+1]);
    while(true){ uint8_t r[D]; for(int j=0;j<D;j++){int s=0; for(int i=0;i<n;i++) s=s<<1|(q[ix[i]]>>j&1); r[j]=s;} for(int a=1;a<D;a++){uint8_t x=r[a]; int b=a-1; while(b>=0&&r[b]>x){r[b+1]=r[b];b--;} r[b+1]=x;} uint64_t key=0; for(int j=0;j<D;j++) key=key<<n|r[j]; if(key<best) best=key;
      int g=nc-1; while(g>=0&&!next_permutation(ix+st[g],ix+st[g+1])) g--; if(g<0) break; } }
  return best;}
static Set unkey(uint64_t key,int k){ int n=k-1; vector<int> q(n,0); for(int j=D-1;j>=0;j--){int r=key&((1ull<<n)-1); key>>=n; for(int i=0;i<n;i++) if(r>>(n-1-i)&1) q[i]|=1<<j;} Set s; s.push_back(0); for(int x:q) s.push_back(x); sort(s.begin(),s.end()); return s;}
// hash table
static const int HS=1<<24; static uint64_t*hk; static atomic<uint8_t>*hv; // value: 0 unknown nonunimodular, 1 good
static ll hfind(uint64_t key){ uint64_t h=mix(key)&(HS-1); while(hk[h]!=key){ if(hk[h]==~0ull) return -1; h=(h+1)&(HS-1);} return h;}
static void hput(uint64_t key,int v){ uint64_t h=mix(key)&(HS-1); while(hk[h]!=~0ull) h=(h+1)&(HS-1); hk[h]=key; hv[h]=v;}
static int det(const uint8_t*c){int a[K][K]; for(int i=0;i<K;i++){a[0][i]=1; for(int j=0;j<D;j++) a[j+1][i]=c[i]>>j&1;}
  int p=1,s=1; for(int i=0;i<K-1;i++){int q=i; while(q<K&&!a[q][i]) q++; if(q==K) return 0; if(q!=i){for(int j=0;j<K;j++) swap(a[q][j],a[i][j]); s=-s;} for(int j=i+1;j<K;j++) for(int k=i+1;k<K;k++) a[j][k]=(a[i][i]*a[j][k]-a[j][i]*a[i][k])/p; p=a[i][i];} return s*a[K-1][K-1];}
static int adj(const uint8_t*c,int A[K][K]){ int a[K][2*K]; memset(a,0,sizeof a); for(int i=0;i<K;i++){a[0][i]=1; for(int j=0;j<D;j++) a[j+1][i]=c[i]>>j&1; a[i][K+i]=1;}
  int p=1; for(int i=0;i<K;i++){int q=i; while(q<K&&!a[q][i]) q++; if(q==K) return 0; if(q!=i) for(int j=0;j<2*K;j++) swap(a[q][j],a[i][j]); for(int j=0;j<K;j++) if(j!=i){int f=a[j][i],g=a[i][i]; for(int k=0;k<2*K;k++) a[j][k]=(g*a[j][k]-f*a[i][k])/p;} p=a[i][i];}
  int s=p<0?-1:1; for(int i=0;i<K;i++) for(int j=0;j<K;j++) A[i][j]=a[i][K+j]*s; return abs(p);}
static inline void coords(int A[K][K],int v,int*u){for(int i=0;i<K;i++){int s=A[i][0]; for(int j=0;j<D;j++) if(v>>j&1) s+=A[i][j+1]; u[i]=s;}}
struct Bs{uint8_t c[K];}; static inline uint64_t code(const Bs&b){uint64_t x=0; memcpy(&x,b.c,K); return x;}
static inline Bs swp(const Bs&b,int i,int v){Bs r; int n=0; bool put=false; for(int j=0;j<K;j++) if(j!=i){ if(!put&&v<b.c[j]){r.c[n++]=v;put=true;} r.c[n++]=b.c[j];} if(!put) r.c[n++]=v; return r;}
static thread_local unordered_map<uint64_t,int8_t> gcache; static thread_local long gq=0; static atomic<int> epoch(0); static thread_local int myep=0;
static int rowred=1;
static bool isgoodraw(const Bs&b,int idx){ if(idx==1) return true; if(rowred){ for(int j=0;j<D;j++){int s=0; for(int i=0;i<K;i++) s+=b.c[i]>>j&1; if(s==1||s==D) return true;} } gq++; ll h=hfind(canonkey(b.c,K)); assert(h>=0); return hv[h].load(memory_order_acquire)==1;}
struct Cov{ const Set&W; unordered_map<uint64_t,int8_t> yes,no; long work=0,cap; Cov(const Set&w,long c):W(w),cap(c){}
  bool good(const Bs&b,int idx){ return isgoodraw(b,idx);} 
  bool cov(const Bs&B,int dep){ uint64_t cB=code(B); auto y=yes.find(cB); if(y!=yes.end()&&y->second<=dep) return true; auto n=no.find(cB); if(n!=no.end()&&n->second>=dep) return false; if(++work>cap) return false;
    int A[K][K]; int d=adj(B.c,A); int u[K]; vector<pair<int,int>> ord; for(int v:W){ bool in=false; for(int i=0;i<K;i++) in|=B.c[i]==v; if(in) continue; coords(A,v,u); int bad=0; int mx=0; for(int i=0;i<K;i++) mx=max(mx,u[i]); (void)d;
      for(int i=0;i<K&&!(dep==1&&bad);i++) if(u[i]>0) bad+=!good(swp(B,i,v),u[i]); if(!bad){yes[cB]=dep; return true;} ord.push_back({bad,v});}
    if(dep>1){ sort(ord.begin(),ord.end()); for(auto&o:ord){int v=o.second; coords(A,v,u); bool ok=true; for(int i=0;i<K&&ok;i++) if(u[i]>0){Bs t=swp(B,i,v); ok=good(t,u[i])||cov(t,dep-1);} if(ok){yes[cB]=dep; return true;}}}
    no[cB]=dep; return false;} };
struct Lv{int cd; long wc,nc; int dep; int hyp;}; static Lv P;
static bool covered(const Set&W,const Bs&S){Cov C(W,P.wc); for(int d=1;d<=P.cd;d++) if(C.cov(S,d)) return true; return false;}
typedef array<int,K> Vec;
static void splitrec(int g,int last,Vec r,Set cur,vector<Set>&out){ if(g==0){for(int j=1;j<K;j++) if(r[j]) return; sort(cur.begin(),cur.end()); cur.erase(unique(cur.begin(),cur.end()),cur.end()); out.push_back(cur); return;}
  int must=0,can=0; for(int j=0;j<D;j++){if(r[j+1]<0||r[j+1]>g) return; if(r[j+1]==g) must|=1<<j; if(r[j+1]>0) can|=1<<j;} int fr=can&~must; for(int s=fr;;s=(s-1)&fr){ int v=s|must; if(v>=last){Vec q=r; for(int j=0;j<D;j++) q[j+1]-=v>>j&1; Set c=cur; c.push_back(v); splitrec(g-1,v,q,c,out);} if(!s) break;} }
static thread_local map<Vec,vector<Set>> spc; static const vector<Set>& splits(const Vec&h){auto it=spc.find(h); if(it!=spc.end()) return it->second; if(spc.size()>20000) spc.clear(); vector<Set> o; splitrec(h[0],0,h,Set(),o); sort(o.begin(),o.end()); o.erase(unique(o.begin(),o.end()),o.end()); return spc[h]=o;}
static Set sminus(const Set&a,const Set&b){Set r; set_difference(a.begin(),a.end(),b.begin(),b.end(),back_inserter(r)); return r;}
static Set uni(const Set&a,const Set&b){Set r; set_union(a.begin(),a.end(),b.begin(),b.end(),back_inserter(r)); return r;}
static vector<Set> minimal(vector<Set> L){ sort(L.begin(),L.end(),[](const Set&a,const Set&b){return a.size()!=b.size()?a.size()<b.size():a<b;}); L.erase(unique(L.begin(),L.end()),L.end()); vector<Set> o; for(auto&a:L){bool d=false; for(auto&b:o) if(b.size()<a.size()&&includes(a.begin(),a.end(),b.begin(),b.end())){d=true;break;} if(!d) o.push_back(a);} return o;}
struct Opt{ int type; Vec v; vector<Set> br; };
static void blocks(const Bs&B,set<Vec>&hs,int maxg){ int A[K][K]; int d=adj(B.c,A); if(d<2) return; set<Vec> R; R.insert(Vec{}); for(int j=0;j<K;j++){ vector<Vec> cur(R.begin(),R.end()); for(auto&z:cur) for(int t=1;t<d;t++){Vec q; for(int i=0;i<K;i++) q[i]=((z[i]+t*A[i][j])%d+d)%d; R.insert(q);} }
  assert((int)R.size()==d); for(auto&z:R){ int s=0; for(int x:z) s+=x; if(!s) continue; s/=d; if(s>maxg) continue; Vec h{}; for(int i=0;i<K;i++){h[0]+=z[i]; for(int j=0;j<D;j++) if(B.c[i]>>j&1) h[j+1]+=z[i];} for(int&x:h){assert(x%d==0); x/=d;} hs.insert(h);} }
// non-network supporting hyperplanes of conv(pi_I W) spanned by points of W
static void normalOf(const int pts[][D],int n,ll*nr){ // n points in Z^n, affine hyperplane a0+a.x=0 through them: cofactors of (1,x)
  ll m[D+1][D+1]; int cols=n+1; for(int i=0;i<n;i++){m[i][0]=1; for(int j=0;j<n;j++) m[i][j+1]=pts[i][j];}
  // fraction-free elimination to find 1-dim kernel
  int r=0,pv[D+1]; for(int c=0;c<cols&&r<n;c++){int q=r; while(q<n&&!m[q][c]) q++; if(q==n) continue; if(q!=r) for(int j=0;j<cols;j++) swap(m[q][j],m[r][j]); for(int i=0;i<n;i++) if(i!=r&&m[i][c]){ll f=m[i][c],g=m[r][c]; ll gg=0; for(int j=0;j<cols;j++){m[i][j]=m[i][j]*g-m[r][j]*f; gg=std::gcd(gg,m[i][j]);} if(gg>1) for(int j=0;j<cols;j++) m[i][j]/=gg;} pv[r++]=c;}
  for(int j=0;j<cols;j++) nr[j]=0; if(r<n) return; int fr=0; {bool used[D+2]={0}; for(int i=0;i<n;i++) used[pv[i]]=true; while(used[fr]) fr++;} ll L=1; for(int i=0;i<n;i++) if(m[i][fr]) {ll a=llabs(m[i][pv[i]]); L=L/std::gcd(L,a)*a;} nr[fr]=L; for(int i=0;i<n;i++) nr[pv[i]]=-m[i][fr]*L/m[i][pv[i]]; ll g=0; for(int j=0;j<cols;j++) g=std::gcd(g,nr[j]); if(g) for(int j=0;j<cols;j++) nr[j]/=g; }
static void hypopts(const Set&W,vector<Opt>&o,size_t maxbr){ set<Vec> seen; int w=W.size(); for(int I=0;I<NV;I++){int n=__builtin_popcount(I); if(n<4) continue; int J[D],t=0; for(int j=0;j<D;j++) if(I>>j&1) J[t++]=j; vector<int> pr; for(int x:W) pr.push_back(x&I); sort(pr.begin(),pr.end()); pr.erase(unique(pr.begin(),pr.end()),pr.end()); int m=pr.size(); if(m<n+1) continue; (void)w;
    vector<int> s(n); iota(s.begin(),s.end(),0); while(true){ int pts[D][D]; for(int a=0;a<n;a++) for(int b=0;b<n;b++) pts[a][b]=pr[s[a]]>>J[b]&1; ll nr[D+1]; normalOf(pts,n,nr); ll g=0,mx=0; bool full=true; for(int j=1;j<=n;j++){g=std::gcd(g,nr[j]); mx=max(mx,llabs(nr[j])); if(!nr[j]) full=false;}
      if(full&&g==1&&mx>=2){ Vec v{}; v[0]=nr[0]; for(int b=0;b<n;b++) v[J[b]+1]=nr[b+1]; if(v[J[0]+1]<0) for(int&x:v) x=-x; bool p=false,q=false; for(int x:W){int y=v[0]; for(int j=0;j<D;j++) if(x>>j&1) y+=v[j+1]; if(y>0)p=true; if(y<0)q=true;} if(p!=q&&seen.insert(v).second){ Opt op; op.type=2; op.v=v; for(int x=0;x<NV;x++){int y=v[0]; for(int j=0;j<D;j++) if(x>>j&1) y+=v[j+1]; if(p?y<0:y>0) op.br.push_back(Set{(uint8_t)x});} if(op.br.size()<=maxbr) o.push_back(op);} }
      int i=n-1; while(i>=0&&s[i]==m-n+i) i--; if(i<0) break; s[i]++; for(int k=i+1;k<n;k++) s[k]=s[k-1]+1; } } }
struct Node{ Set W; int type; Vec v; vector<pair<Set,int>> ch; }; static thread_local vector<Node> tree; static thread_local long nodes=0;
static bool prove(const Set&W,const Bs&S,int dep,int&id,bool known_unc){ nodes++; if(!known_unc&&covered(W,S)){id=tree.size(); tree.push_back({W,0,{},{}}); return true;} if(dep==0||nodes>P.nc) return false;
  vector<Opt> os; set<Vec> hs; blocks(S,hs,3); if(W.size()>K){ int A[K][K]; adj(S.c,A); int u[K]; for(int v:W){ bool in=false; for(int i=0;i<K;i++) in|=S.c[i]==v; if(in) continue; coords(A,v,u); for(int i=0;i<K;i++) if(u[i]>1) blocks(swp(S,i,v),hs,3);} }
  for(auto&h:hs){ const vector<Set>&sp=splits(h); vector<Set> n; bool triv=false; for(auto&e:sp){Set x=sminus(e,W); if(x.empty()){triv=true;break;} n.push_back(x);} if(triv) continue; Opt q; q.type=1; q.v=h; q.br=minimal(n); os.push_back(q);} 
  if(P.hyp) hypopts(W,os,P.hyp); sort(os.begin(),os.end(),[](const Opt&a,const Opt&b){return a.br.size()<b.br.size();});
  struct Sc{int fail,tot,i; vector<Set> bad;}; vector<Sc> sc; for(size_t i=0;i<os.size();i++){ Sc s; s.i=i; s.fail=0; s.tot=os[i].br.size(); for(auto&e:os[i].br) if(!covered(uni(W,e),S)){s.fail++; s.bad.push_back(e); if(dep==1) break;} bool z=!s.fail; sc.push_back(s); if(z) break; }
  sort(sc.begin(),sc.end(),[](const Sc&a,const Sc&b){return a.fail!=b.fail?a.fail<b.fail:a.tot<b.tot;});
  int tried=0; for(auto&s:sc){ if(s.fail&&dep==1) break; if(++tried>3) break; size_t mark=tree.size(); bool ok=true; vector<pair<Set,int>> ch; for(auto&e:s.bad){int k; if(!prove(uni(W,e),S,dep-1,k,true)){ok=false;break;} ch.push_back({e,k});}
    if(ok){ for(auto&e:os[s.i].br) if(find(s.bad.begin(),s.bad.end(),e)==s.bad.end()){ch.push_back({e,(int)tree.size()}); tree.push_back({uni(W,e),0,{},{}});} id=tree.size(); tree.push_back({W,os[s.i].type,os[s.i].v,ch}); return true;} tree.resize(mark); if(nodes>P.nc) break; }
  return false; }
int main(int ac,char**av){ double tl=ac>1?atof(av[1]):60; const char*of=ac>2?av[2]:"/dev/null"; int mode=ac>3?atoi(av[3]):1,NT=ac>4?atoi(av[4]):1; if(ac>5) rowred=atoi(av[5]);
  auto t0=chrono::steady_clock::now(); auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
  hk=new uint64_t[HS]; fill(hk,hk+HS,~0ull); hv=new atomic<uint8_t>[HS]();
  vector<uint64_t> L; { uint8_t p[2]; set<uint64_t> s; for(int v=1;v<NV;v++){p[0]=0;p[1]=v; s.insert(canonkey(p,2));} L.assign(s.begin(),s.end()); }
  for(int k=3;k<=K;k++){ vector<vector<uint64_t>> out(NT); atomic<size_t> nx(0); auto job=[&](int t){auto&o=out[t]; for(size_t i;(i=nx++)<L.size();){Set s=unkey(L[i],k-1); uint8_t p[K+1]; copy(s.begin(),s.end(),p); for(int v=0;v<NV;v++){ if(binary_search(s.begin(),s.end(),(uint8_t)v)) continue; p[k-1]=v; o.push_back(canonkey(p,k));} if(o.size()>4000000){sort(o.begin(),o.end()); o.erase(unique(o.begin(),o.end()),o.end());}} sort(o.begin(),o.end()); o.erase(unique(o.begin(),o.end()),o.end());}; vector<thread> th; for(int t=0;t<NT;t++) th.emplace_back(job,t); for(auto&t:th) t.join(); vector<uint64_t> N; for(auto&o:out) N.insert(N.end(),o.begin(),o.end()); sort(N.begin(),N.end()); N.erase(unique(N.begin(),N.end()),N.end()); L.swap(N); printf("%d-sets: %zu classes %.1f s\n",k,L.size(),el()); fflush(stdout);}
  map<int,int> cnt,cn2; vector<pair<int,uint64_t>> todo; for(uint64_t key:L){Set s=unkey(key,K); int d=abs(det(s.data())); if(!d) continue; cnt[d]++; bool g=d==1; if(!g&&rowred){ for(int j=0;j<D;j++){int w=0; for(int x:s) w+=x>>j&1; if(w==1||w==D) g=true;} } if(!g){cn2[d]++; todo.push_back({d,key});} hput(key,g);} 
  for(auto&q:cnt) printf("index %d: %d classes, %d left after the face reduction\n",q.first,q.second,cn2[q.first]); fflush(stdout); sort(todo.begin(),todo.end());
  FILE*f=fopen(of,"w"); mutex mu; vector<Lv> lv={{1,1000,1,1,0},{2,3000,1,1,0},{2,3000,1,1,16},{3,20000,1,1,0},{3,20000,1,1,40},{3,20000,40,2,24},{3,200000,300,3,40},{4,1000000,3000,5,64},{4,3000000,30000,8,64}}; int done=0; size_t tot0=todo.size();
  for(size_t lev=0;lev<lv.size()&&!todo.empty();){ P=lv[lev]; if(!mode){ if(P.hyp&&P.dep==1){lev++;continue;} P.hyp=0;} double ts=el(); vector<char> ok(todo.size(),0); atomic<size_t> nx(0); atomic<int> got(0); atomic<ll> Q(0);
    auto job=[&]{ gq=0; for(size_t i;(i=nx++)<todo.size();){ if(el()>tl) break; auto&q=todo[i]; nodes=0; tree.clear(); int id; Set s=unkey(q.second,K); Bs S; copy(s.begin(),s.end(),S.c); if(!prove(s,S,P.dep,id,true)) continue; got++; ok[i]=1; {string o; char b[64]; sprintf(b,"C %d %llu %zu\n",q.first,(unsigned long long)q.second,tree.size()); o+=b; auto ps=[&](const Set&x){sprintf(b," %zu",x.size()); o+=b; for(int y:x){sprintf(b," %d",y); o+=b;}}; for(auto&n:tree){sprintf(b,"%d",n.type); o+=b; ps(n.W); if(n.type) for(int x:n.v){sprintf(b," %d",x); o+=b;} sprintf(b," %zu",n.ch.size()); o+=b; for(auto&c:n.ch){ps(c.first); sprintf(b," %d",c.second); o+=b;} o+="\n";} lock_guard<mutex> g(mu); fputs(o.c_str(),f);} hv[hfind(q.second)].store(1,memory_order_release);} Q+=gq; };
    vector<thread> th; for(int i=0;i<NT;i++) th.emplace_back(job); for(auto&t:th) t.join(); vector<pair<int,uint64_t>> rest; for(size_t i=0;i<todo.size();i++) if(!ok[i]) rest.push_back(todo[i]); todo.swap(rest); done+=got; fflush(f);
    printf("level %zu proved %d (total %d of %zu) left %zu time %.1f queries %lld\n",lev,(int)got,done,tot0,todo.size(),el(),(ll)Q); fflush(stdout); if(el()>tl) break; double dt=el()-ts; (void)dt; if((size_t)got*25<=todo.size()) lev++; else if(lev>0&&got*4>(int)todo.size()) lev--; }
  for(size_t i=0;i<todo.size()&&i<50;i++) printf("OPEN index %d key %llu\n",todo[i].first,(unsigned long long)todo[i].second); puts(todo.empty()?"ALL PROVED":"NOT FINISHED"); }

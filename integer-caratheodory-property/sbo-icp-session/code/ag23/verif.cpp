// Independent verifier (no z3, no code shared with peel.py/cubes3.py).  Exact integer arithmetic only.
// Input (stdin): n ; c  c class masks of M1 ; l  l masks of the rank-2 flats of M1 with >=3 elements that are not a single class
//   (M1 loopless of rank 3).  argv: part parts [verbose]
// Enumerates EVERY loopless rank-3 matroid N on {0..n-1} (set partition into classes x linear space on the classes), keeps one per
// orbit of Aut(M1), and proves for every real p in B(M1) cap B(N) with full support and all p_x<1 that rule 1 or rule 2 applies:
//   m = min{p_x, 1-p(K): K class of M1 or N, p(K)<1}, f a coordinate or class attaining it, eligible = common base with f(v)=1 that
//   meets every class with p(K)=1.  Rule 1: one eligible v with m h_L(v) >= d_L := p(L)-2+2m for all lines L of M1, N.
//   Rule 2: eligible u,v and a line G with h_G(u)=h_G(v)+1, amounts lam, m-lam that meet G with equality and all other demands.
// Work in the cone (w,k), 3k=w(E).  w_x=m+u_x, u>=0.  Strict inequality a.w>0 is a.w>=1 by scaling.
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <algorithm>
#include <map>
#include <set>
#include <string>
#include <functional>
using namespace std; typedef long long ll; typedef __int128 LL; typedef unsigned __int128 U;
static int n; static void die(const char*s){ printf("ABORT %s\n",s); exit(1);}
static ll chk(LL x){ if(x>(LL)4e18||x<-(LL)4e18) die("overflow"); return (ll)x; }
// dictionary: x_B = (row const + sum row[j] x_N[j]) / D
struct Dic{ int nc; vector<vector<ll>> R; ll D; vector<int> B,N; int nx; };   // columns 0..nc-1 nonbasic, nc = const
// variables 0..n = u_0..u_{n-1}, m ; slack ids beyond
static vector<ll> expr(const Dic&d,int v){ vector<ll> r(d.nc+1,0); for(int j=0;j<d.nc;j++) if(d.N[j]==v){ r[j]=d.D; return r;} for(size_t i=0;i<d.B.size();i++) if(d.B[i]==v) return d.R[i]; die("var"); return r; }
static void addrow(Dic&d,const vector<ll>&c,ll beta){ // sum c_v x_v >= beta
  vector<ll> r(d.nc+1,0); for(int v=0;v<=n;v++) if(c[v]){ auto e=expr(d,v); for(int j=0;j<=d.nc;j++) r[j]=chk((LL)r[j]+(LL)c[v]*e[j]); } r[d.nc]=chk((LL)r[d.nc]-(LL)beta*d.D); d.R.push_back(r); d.B.push_back(d.nx++); }
static bool feas(Dic&d){ // zero-cost dual simplex, smallest-index rule
  for(;;){ int r=-1; for(size_t i=0;i<d.B.size();i++) if(d.R[i][d.nc]<0&&(r<0||d.B[i]<d.B[r])) r=i; if(r<0) return true;
    int s=-1; for(int j=0;j<d.nc;j++) if(d.R[r][j]>0&&(s<0||d.N[j]<d.N[s])) s=j; if(s<0) return false;
    ll P=d.R[r][s],D=d.D; auto rr=d.R[r];   // x_s = (D x_r - const - sum_{j!=s} rr[j] x_j)/P
    for(size_t i=0;i<d.B.size();i++) if((int)i!=r){ ll a=d.R[i][s]; for(int j=0;j<=d.nc;j++) if(j!=s){ LL t=(LL)d.R[i][j]*P-(LL)a*rr[j]; if(t%D) die("div"); d.R[i][j]=chk(t/D);} /* new den = P */ d.R[i][s]=a; }
    for(int j=0;j<=d.nc;j++) d.R[r][j]= j==s? D : -rr[j]; swap(d.B[r],d.N[s]); d.D=P; } }
struct Mat{ vector<int> cls,lin; };
static Mat M1; static int FULL; static ll nodes=0,nmix=0,nsingle=0;
static int pc(int x){return __builtin_popcount(x);}
static bool isb(const Mat&M,int v){ for(int c:M.cls) if(pc(c&v)>1) return false; for(int l:M.lin) if((v&~l)==0) return false; return true; }
struct Ctx{ vector<int> E,L; vector<vector<ll>> dem; };  // eligible bases, all lines; dem[L] = 3*d_L as a linear form in (u,m)
static vector<ll> form(int S,ll a,ll kk,ll mm){ // 3*(a*w(S)+kk*k+mm*m) in variables (u,m)
  vector<ll> c(n+1,0); ll tot=0; for(int x=0;x<n;x++){ c[x]=3*a*(S>>x&1)+kk; tot+=c[x]; } c[n]=tot+3*mm; return c; }
static vector<ll> lc(ll a,const vector<ll>&x,ll b,const vector<ll>&y){ vector<ll> r(n+1); for(int i=0;i<=n;i++) r[i]=a*x[i]+b*y[i]; return r; }
static vector<ll> pt; static ll exvec[12];
static LL ev(const vector<ll>&c){ LL s=0; for(int i=0;i<=n;i++) s+=(LL)c[i]*pt[i]; return s; }
static bool dfs(Dic d,const Ctx&C,int depth){
  nodes++; if(!feas(d)) return true; if(depth>200) die("depth");
  pt.assign(n+1,0); for(size_t i=0;i<d.B.size();i++) if(d.B[i]<=n) pt[d.B[i]]=d.R[i][n==d.nc-1? d.nc:d.nc];
  vector<ll> P=pt; int nl=C.L.size(); vector<LL> D(nl); LL m3=(LL)3*pt[n]; for(int i=0;i<nl;i++) D[i]=ev(C.dem[i]);
  vector<ll> mv(n+1,0); mv[n]=3; vector<vector<ll>> cons; int best=-1,bs=-1;
  for(int v:C.E){ bool ok=true; int s=0; for(int i=0;i<nl&&ok;i++){ int h=pc(v&C.L[i]); if(D[i]>h*m3) ok=false; if(D[i]>0) s+=100*h; else s+=h; } if(ok&&s>bs){bs=s;best=v;} }
  if(best>=0){ nsingle++; for(int i=0;i<nl;i++){ int h=pc(best&C.L[i]); if(h<2) cons.push_back(lc(h,mv,-1,C.dem[i])); } }
  else { vector<int> ac; for(int i=0;i<nl;i++) if(D[i]>0) ac.push_back(i); int bu=-1,bv=-1,bg=-1;
    for(int u:C.E){ for(int v:C.E){ for(int g:ac) if(pc(u&C.L[g])==pc(v&C.L[g])+1){ LL lam=D[g]-pc(v&C.L[g])*m3; if(lam<0||lam>m3) continue; bool ok=true; int s=0; for(int i:ac){ int a=pc(u&C.L[i]),b=pc(v&C.L[i]); if(lam*a+(m3-lam)*b<D[i]) {ok=false;break;} } if(!ok) continue; for(int i=0;i<nl;i++) s+=pc(u&C.L[i])+pc(v&C.L[i]); if(s>bs){bs=s;bu=u;bv=v;bg=g;} } } }
    if(bu<0){ for(int i=0;i<=n;i++) exvec[i]=pt[i]; return false; }
    nmix++; vector<ll> lam=lc(1,C.dem[bg],-pc(bv&C.L[bg]),mv), rest=lc(1,mv,-1,lam); cons.push_back(lam); cons.push_back(rest);
    for(int i=0;i<nl;i++) if(i!=bg){ int a=pc(bu&C.L[i]),b=pc(bv&C.L[i]); if(a==2&&b==2) continue; vector<ll> c=lc(a,lam,b,rest); cons.push_back(lc(1,c,-1,C.dem[i])); } }
  Dic cur=d; for(auto&c:cons){ Dic e=cur; vector<ll> neg(n+1); for(int i=0;i<=n;i++) neg[i]=-c[i]; addrow(e,neg,1); if(!dfs(e,C,depth+1)) return false; addrow(cur,c,0); if(!feas(cur)) return true; }
  return true; }
static bool checkN(const Mat&N){
  Mat A[2]={M1,N}; vector<int> cl; for(auto&M:A) for(int c:M.cls) if(find(cl.begin(),cl.end(),c)==cl.end()) cl.push_back(c);
  vector<int> cb; for(int v=0;v<1<<n;v++) if(pc(v)==3&&isb(M1,v)&&isb(N,v)) cb.push_back(v);
  vector<int> big; for(int c:cl) if(pc(c)>1) big.push_back(c);
  Ctx C; for(auto&M:A) for(int l:M.lin) if(find(C.L.begin(),C.L.end(),l)==C.L.end()) C.L.push_back(l);
  // rank-2 flats that consist of exactly two classes are needed too when a class is tight: add all of them
  for(auto&M:A) for(size_t i=0;i<M.cls.size();i++) for(size_t j=0;j<i;j++){ int l=M.cls[i]|M.cls[j]; bool in=false; for(int q:M.lin) if((l&~q)==0) in=true; if(!in&&pc(l)>2&&find(C.L.begin(),C.L.end(),l)==C.L.end()) C.L.push_back(l); }
  for(int l:C.L) C.dem.push_back(form(l,1,-2,2));
  for(int T=0;T<1<<big.size();T++){ if(pc(T)>5) continue;
    Dic d0; d0.nc=n+1; d0.D=1; d0.nx=n+1; for(int i=0;i<=n;i++) d0.N.push_back(i);
    vector<ll> mv(n+1,0); mv[n]=1; addrow(d0,mv,1); for(int x=0;x<n;x++) addrow(d0,form(1<<x,-1,1,0),1);
    vector<int> tight; for(int c:cl){ int t=0; for(size_t i=0;i<big.size();i++) if(big[i]==c&&(T>>i&1)) t=1; if(t){ tight.push_back(c); addrow(d0,form(c,1,-1,0),0); addrow(d0,form(c,-1,1,0),0);} else addrow(d0,form(c,-1,1,-1),0); }
    for(int l:C.L) addrow(d0,form(l,-1,2,0),0);
    if(!feas(d0)) continue;
    vector<int> cbt; for(int v:cb){ bool ok=true; for(int c:tight) if(!(c&v)) ok=false; if(ok) cbt.push_back(v); }
    for(int e=0;e<n;e++){ Dic d=d0; vector<ll> z(n+1,0); z[e]=-1; addrow(d,z,0); C.E.clear(); for(int v:cbt) if(v>>e&1) C.E.push_back(v); if(!dfs(d,C,0)) return false; }
    for(int c:cl){ if(find(tight.begin(),tight.end(),c)!=tight.end()) continue; Dic d=d0; addrow(d,form(c,1,-1,1),0); for(int x=0;x<n;x++){ vector<ll> z(n+1,0); z[x]=1; addrow(d,z,1);} C.E.clear(); for(int v:cbt) if(!(v&c)) C.E.push_back(v); if(!dfs(d,C,0)) return false; } }
  return true; }
static vector<vector<int>> AUT; static vector<int> tr; static int tid[512];
static vector<vector<int>> TP; // triple permutation
static int main2(int part,int parts,bool verb,int kmin,int kmax){
  ll total=0,canon=0,done=0,exc=0,orbsum=0; vector<int> col; vector<int> cid(n);
  auto handle=[&](const vector<int>&cls,const vector<int>&lines){ // lines: masks over classes with >=3 classes
    total++; static unsigned char dep[84]; int nt=tr.size(); vector<int> el; for(int l:lines){ int s=0; for(size_t i=0;i<cls.size();i++) if(l>>i&1) s|=cls[i]; el.push_back(s); }
    for(int t=0;t<nt;t++){ int v=tr[t]; dep[t]=0; for(int c:cls) if(pc(c&v)>1) dep[t]=1; for(int s:el) if((v&~s)==0) dep[t]=1; }
    // N is kept iff its nonbasis vector is lexicographically maximal in its Aut(M1)-orbit; orbsum = sum of orbit sizes must equal total
    ll stab=0; for(auto&g:TP){ int c=0; for(int t=0;t<nt&&!c;t++) c=(int)dep[g[t]]-(int)dep[t]; if(c>0) return; if(!c) stab++; } orbsum+=TP.size()/stab;
    canon++; if(part<0||canon%parts!=part) return; done++;
    Mat N; N.cls=cls; N.lin=el; if(!checkN(N)){ exc++; printf("EXC cls"); for(int c:cls) printf(" %d",c); printf(" lin"); for(int s:el) printf(" %d",s); printf(" w"); for(int i=0;i<n;i++) printf(" %lld",exvec[i]+exvec[n]); printf(" m %lld\n",exvec[n]); fflush(stdout);} 
    if(verb&&done%200==0){ printf("... total %lld canon %lld done %lld exc %lld nodes %lld\n",total,canon,done,exc,nodes); fflush(stdout);} };
  function<void(int,vector<int>&)> part_rec=[&](int x,vector<int>&cls){ if(x==n){ int k=cls.size(); if(k<3||k<kmin||k>kmax) return; vector<int> lines; vector<vector<char>> cov(k,vector<char>(k,0));
        function<void(int,int)> sp=[&](int i,int j){ while(i<k&&(j>=k||cov[i][j])){ if(j>=k){i++;j=i+1;} else j++; } if(i>=k-0||j>=k){ if(lines.size()==1&&pc(lines[0])==k) return; handle(cls,lines); return; }
          vector<int> cand; for(int t=j+1;t<k;t++) if(!cov[i][t]&&!cov[j][t]) cand.push_back(t);
          // extend {i,j} by any T in cand with all pairs uncovered
          function<void(size_t,vector<int>&)> ext=[&](size_t q,vector<int>&L){ if(q==cand.size()){ int mk=0; for(int a:L) mk|=1<<a; for(int a:L) for(int b:L) if(a!=b) cov[a][b]=1; if(L.size()>2) lines.push_back(mk); sp(i,j+1); if(L.size()>2) lines.pop_back(); for(int a:L) for(int b:L) if(a!=b) cov[a][b]=0; return; }
            ext(q+1,L); bool ok=true; for(int a:L) if(cov[min(a,cand[q])][max(a,cand[q])]) ok=false; if(ok){ L.push_back(cand[q]); ext(q+1,L); L.pop_back(); } };
          vector<int> L={i,j}; ext(0,L); };
        sp(0,1); return; }
      for(size_t i=0;i<cls.size();i++){ cls[i]|=1<<x; part_rec(x+1,cls); cls[i]^=1<<x; } cls.push_back(1<<x); part_rec(x+1,cls); cls.pop_back(); };
  vector<int> c0; part_rec(0,c0);
  printf("DONE n=%d part %d/%d classes %d..%d: labelled N %lld, orbits %lld (sum of orbit sizes %lld), checked %lld, exceptions %lld, nodes %lld (single %lld, mix %lld), |Aut|=%zu\n",n,part,parts,kmin,kmax,total,canon,orbsum,done,exc,nodes,nsingle,nmix,AUT.size()); return 0; }
int main(int c,char**v){ int k; if(scanf("%d %d",&n,&k)!=2) return 1; FULL=(1<<n)-1; for(int i=0,x;i<k;i++){ if(scanf("%d",&x)!=1) return 1; M1.cls.push_back(x);} if(scanf("%d",&k)!=1) return 1; for(int i=0,x;i<k;i++){ if(scanf("%d",&x)!=1) return 1; M1.lin.push_back(x);} 
  for(int s=0;s<1<<n;s++) if(pc(s)==3){ tid[s]=tr.size(); tr.push_back(s);} vector<int> p(n); for(int i=0;i<n;i++) p[i]=i; set<int> SL(M1.lin.begin(),M1.lin.end()),SC(M1.cls.begin(),M1.cls.end());
  auto im=[&](int s){int r=0; for(int i=0;i<n;i++) if(s>>i&1) r|=1<<p[i]; return r;};
  do{ bool ok=true; for(int l:M1.lin) if(!SL.count(im(l))){ok=false;break;} if(ok) for(int l:M1.cls) if(!SC.count(im(l))){ok=false;break;} if(ok){ AUT.push_back(p); vector<int> g; for(int t:tr) g.push_back(tid[im(t)]); TP.push_back(g);} }while(next_permutation(p.begin(),p.end()));
  int part=atoi(v[1]),parts=atoi(v[2]); int kmin=c>3?atoi(v[3]):3,kmax=c>4?atoi(v[4]):n; return main2(part,parts,c>5,kmin,kmax); }

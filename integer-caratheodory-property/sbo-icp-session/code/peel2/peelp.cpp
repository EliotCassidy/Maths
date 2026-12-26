// peel.cpp : exact prover of WUC for ONE pair of matroids of any rank r, by rules 1, 2, 1' and 3 (see ag23_REPORT). Exact integers only.
// stdin: lines "n k1 B1.. k2 B2.." (bases as bit masks).  For every support S and every vertex-free stratum it shows that every real
// point p of B(M1) cap B(M2) with support S and all p_x<1 admits rule 1, 2 or 1', or lies in an explicit saturated simplex of common bases (rule 3); points with p_x=1 are passed to the pair (M1/x,M2/x).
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

static int pc(int x){return __builtin_popcount(x);}
static int PART=0,PARTS=1; static ll SCAP=1LL<<60,snode=0,done_=0; static ll nodes=0,nmix=0,nsingle=0; static int R; static ll nodecap=1LL<<60;
static vector<ll> form(int S,ll a,ll kk,ll mm){ vector<ll> c(n+1,0); ll tot=0; for(int x=0;x<n;x++){ c[x]=R*a*(S>>x&1)+kk; tot+=c[x]; } c[n]=tot+R*mm; return c; } // R*(a w(S)+kk k+mm m), R k = w(E)
static vector<ll> lc(ll a,const vector<ll>&x,ll b,const vector<ll>&y){ vector<ll> r(n+1); for(int i=0;i<=n;i++) r[i]=a*x[i]+b*y[i]; return r; }
struct Ctx{ vector<int> E,L,rho; vector<vector<ll>> dem; vector<int> face; int S; mutable bool ch=false; mutable int d; mutable vector<vector<ll>> Y; mutable vector<vector<ll>> hf; vector<vector<ll>> sl; vector<vector<int>> sv; };  // sl: R*slack forms of all inequalities; sv[i][b]: slack at face[b]
static vector<ll> pt,expt;
static LL ev(const vector<ll>&c){ LL s=0; for(int i=0;i<=n;i++) s+=(LL)c[i]*pt[i]; return s; }

static ll nsimp=0; static unsigned long long rs=88172645463325252ULL; static unsigned rnd(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs>>11; }
// chart of the affine lattice Z^E cap aff(face): unimodular column operations on the difference matrix
static void chart(const Ctx&C){ C.ch=true; int N=C.face.size(); vector<vector<ll>> A(N,vector<ll>(n)),U(n,vector<ll>(n,0)); for(int i=0;i<n;i++) U[i][i]=1; for(int i=0;i<N;i++) for(int x=0;x<n;x++) A[i][x]=(C.face[i]>>x&1)-(C.face[0]>>x&1);
  int c=0; for(int r=0;r<N&&c<n;r++){ for(;;){ int j0=-1,cnt=0; for(int j=c;j<n;j++) if(A[r][j]){cnt++; if(j0<0||llabs(A[r][j])<llabs(A[r][j0])) j0=j;} if(!cnt) goto nx; if(cnt==1){ for(auto&x:A) swap(x[c],x[j0]); for(auto&x:U) swap(x[c],x[j0]); c++; break; } for(int j=c;j<n;j++) if(j!=j0&&A[r][j]){ ll q=A[r][j]/A[r][j0]; for(auto&x:A) x[j]-=q*x[j0]; for(auto&x:U) x[j]-=q*x[j0]; } } nx:; }
  C.d=c; C.Y.assign(N,vector<ll>(c+1)); for(int i=0;i<N;i++){ C.Y[i][0]=1; for(int j=0;j<c;j++) C.Y[i][j+1]=A[i][j]; }
  // homogeneous coordinates of a point w (times R) as linear forms in (u,m): h_0 = R k = w(E), h_{j+1} = R*(w U_j) - w(E)*(v0 U_j)
  C.hf.assign(c+1,vector<ll>(n+1,0)); for(int x=0;x<n;x++) if(C.S>>x&1){ C.hf[0][x]=1; } for(int j=0;j<c;j++){ ll o=0; for(int x=0;x<n;x++) if(C.face[0]>>x&1) o+=U[x][j]; for(int x=0;x<n;x++) if(C.S>>x&1) C.hf[j+1][x]=R*U[x][j]-o; }
  for(auto&f:C.hf){ ll t=0; for(int x=0;x<n;x++) t+=f[x]; f[n]=t; } }
static bool simplex(const Ctx&C,vector<vector<ll>>&cons){ if(!C.ch) chart(C); int N=C.face.size(),M=C.d+1; vector<vector<LL>> T(M,vector<LL>(N+M+1,0)); LL D=1; vector<int> B(M);
  for(int i=0;i<M;i++){ LL b=ev(C.hf[i]); int sg=b<0?-1:1; for(int j=0;j<N;j++) T[i][j]=sg*C.Y[j][i]; T[i][N+i]=sg; T[i][N+M]=sg*b; B[i]=N+i; }
  auto piv=[&](int r,int c){ LL P=T[r][c]; if(P<0){ for(auto&x:T[r]) x=-x; P=-P; } for(int i=0;i<M;i++) if(i!=r){ LL a=T[i][c]; for(int j=0;j<=N+M;j++){ LL t=T[i][j]*P-a*T[r][j]; T[i][j]=t/D; } } D=P; B[r]=c; };
  auto ratio=[&](int c){ int r=-1,cnt=0; for(int i=0;i<M;i++) if(T[i][c]>0){ if(r<0){r=i;cnt=1;continue;} LL q=T[i][N+M]*T[r][c]-T[r][N+M]*T[i][c]; if(q<0){r=i;cnt=1;} else if(q==0&&rnd()%++cnt==0) r=i; } return r; };
  for(int it=0;;it++){ if(it>5000) die("phase1"); int ar=-1; LL sum=0; for(int i=0;i<M;i++) if(B[i]>=N){ sum+=T[i][N+M]; ar=i; } if(ar<0) break;
    if(sum==0){ int c=-1; for(int j=0;j<N;j++) if(T[ar][j]!=0){ c=j; if(rnd()%3==0) break; } if(c<0) die("rank"); piv(ar,c); continue; }
    vector<int> cd; for(int j=0;j<N;j++){ LL q=0; for(int i=0;i<M;i++) if(B[i]>=N) q+=T[i][j]; if(q>0) cd.push_back(j); } if(cd.empty()) die("point outside face"); int c=cd[rnd()%cd.size()]; piv(ratio(c),c); }
  for(int it=0;D!=1;it++){ if(it>200000) return false; int c=rnd()%N; bool in=false; for(int b:B) if(b==c) in=true; if(in) continue; int r=ratio(c); if(r<0) continue; piv(r,c); }
  for(int i=0;i<M;i++){ if(T[i][N+M]<0) die("neg"); vector<ll> f(n+1,0); for(int j=0;j<M;j++) for(int x=0;x<=n;x++) f[x]=chk((LL)f[x]+T[i][N+j]*C.hf[j][x]); if(ev(f)!=T[i][N+M]) die("form"); cons.push_back(f); }
  // exact re-check: integral inverse, i.e. simplex saturated
  for(int i=0;i<M;i++) for(int l=0;l<M;l++){ LL q=0; for(int j=0;j<M;j++) q+=T[i][N+j]*C.Y[B[l]][j]; if(q!=(i==l)) die("inverse"); } nsimp++; return true; }
static ll ngen=0;
// rule 1': any v in the face and any inequality g with slack 1 at v such that s_F >= slack_F(v) s_g for all F, s_g > 0
static bool general(const Ctx&C,vector<vector<ll>>&cons,vector<ll>&pos){ int m=C.sl.size(),bb=-1,bg=-1; long best=-1; vector<LL> s(m); for(int i=0;i<m;i++) s[i]=ev(C.sl[i]);
  for(size_t b=0;b<C.face.size();b++){ int g=-1; for(int i=0;i<m;i++) if(C.sv[i][b]==1&&(g<0||s[i]<s[g])) g=i; if(g<0||s[g]<=0) continue; bool ok=true; long sc=0; for(int i=0;i<m&&ok;i++){ if(s[i]<C.sv[i][b]*s[g]) ok=false; if(C.sv[i][b]<=0) sc++; } if(ok&&sc>best){best=sc;bb=b;bg=g;} }
  if(bb<0) return false; ngen++; pos=C.sl[bg]; for(int i=0;i<m;i++) if(i!=bg&&C.sv[i][bb]>0) cons.push_back(lc(1,C.sl[i],-C.sv[i][bb],C.sl[bg])); return true; }
static int dfs(Dic d,const Ctx&C,int depth){ // 1 proved, 0 exception, -1 node cap
  if(++nodes>nodecap||++snode>SCAP) return -1; if(!feas(d)) return 1; if(depth>400) die("depth");
  pt.assign(n+1,0); for(size_t i=0;i<d.B.size();i++) if(d.B[i]<=n) pt[d.B[i]]=d.R[i][d.nc];
  int nl=C.L.size(); vector<LL> D(nl); LL m3=(LL)R*pt[n]; for(int i=0;i<nl;i++) D[i]=ev(C.dem[i]);
  vector<ll> mv(n+1,0); mv[n]=R; vector<vector<ll>> cons; int best=-1,bs=-1; vector<int> ac; for(int i=0;i<nl;i++) if(D[i]>0) ac.push_back(i);
  for(int v:C.E){ bool ok=true; int s=0; for(int i:ac){ int h=pc(v&C.L[i]); if(D[i]>h*m3){ok=false;break;} s+=100*h; } if(!ok) continue; for(int i=0;i<nl;i++) s+=pc(v&C.L[i]); if(s>bs){bs=s;best=v;} }
  if(best>=0){ nsingle++; for(int i=0;i<nl;i++){ int h=pc(best&C.L[i]); if(h<C.rho[i]) cons.push_back(lc(h,mv,-1,C.dem[i])); } }
  else { int bu=-1,bv=-1,bg=-1;
    for(int u:C.E) for(int v:C.E) for(int g:ac) if(pc(u&C.L[g])==pc(v&C.L[g])+1){ LL lam=D[g]-pc(v&C.L[g])*m3; if(lam<0||lam>m3) continue; bool ok=true; int s=0; for(int i:ac){ int a=pc(u&C.L[i]),b=pc(v&C.L[i]); if(lam*a+(m3-lam)*b<D[i]) {ok=false;break;} } if(!ok) continue; for(int i=0;i<nl;i++) s+=pc(u&C.L[i])+pc(v&C.L[i]); if(s>bs){bs=s;bu=u;bv=v;bg=g;} }
    if(bu<0){ expt=pt; vector<ll> pos; if(general(C,cons,pos)){ Dic e=d; vector<ll> neg(n+1); for(int i=0;i<=n;i++) neg[i]=-pos[i]; addrow(e,neg,0); int r=dfs(e,C,depth+1); if(r!=1) return r; addrow(d,pos,1); } else if(!simplex(C,cons)) return 0; }
    else { nmix++; vector<ll> lam=lc(1,C.dem[bg],-pc(bv&C.L[bg]),mv), rest=lc(1,mv,-1,lam); cons.push_back(lam); cons.push_back(rest);
    for(int i=0;i<nl;i++) if(i!=bg){ int a=pc(bu&C.L[i]),b=pc(bv&C.L[i]); if(a>=C.rho[i]&&b>=C.rho[i]) continue; vector<ll> c=lc(a,lam,b,rest); cons.push_back(lc(1,c,-1,C.dem[i])); } } }
  Dic cur=d; for(auto&c:cons){ Dic e=cur; vector<ll> neg(n+1); for(int i=0;i<=n;i++) neg[i]=-c[i]; addrow(e,neg,1); int r=dfs(e,C,depth+1); if(r!=1) return r; addrow(cur,c,0); if(!feas(cur)) return 1; }
  return 1; }
typedef vector<int> Bs;
static vector<int> rankf(const Bs&B){ vector<int> r(1<<n,0); for(int S=0;S<1<<n;S++) for(int b:B) r[S]=max(r[S],pc(S&b)); return r; }
static set<pair<Bs,Bs>> memo; static string excs; static int nstr=0;
static int check(Bs B1,Bs B2,int r,bool verb){ // returns 1 / 0 / -1
  sort(B1.begin(),B1.end()); sort(B2.begin(),B2.end()); if(!memo.insert({B1,B2}).second) return 1; if(r<=1) return 1;
  int save=R; int res=1; vector<int> r1=rankf(B1),r2=rankf(B2); vector<int> cb; for(int b:B1) if(binary_search(B2.begin(),B2.end(),b)) cb.push_back(b); if(cb.size()<2) return 1;
  int U1=0,U2=0; for(int b:cb) U1|=b; 
  for(int x=0;x<n;x++) if(U1>>x&1){ Bs a,c; for(int b:B1) if(b>>x&1) a.push_back(b^(1<<x)); for(int b:B2) if(b>>x&1) c.push_back(b^(1<<x)); int t=check(a,c,r-1,verb); if(t<res) res=t; }
  R=r;
  for(int S=0;S<1<<n;S++){ if((S&~U1)||r1[S]<r||r2[S]<r) continue; { int u=0; for(int b:cb) if((b&~S)==0) u|=b; if(u!=S) continue; }
    // closed subsets of S on both sides
    map<int,int> fl; vector<int> cl; for(int side=0;side<2;side++){ auto&q=side?r2:r1; for(int F=S;F;F=(F-1)&S){ if(q[F]>=r) continue; bool c=true; for(int x=0;x<n&&c;x++) if((S&~F)>>x&1&&q[F|1<<x]==q[F]) c=false; if(!c) continue; if(q[F]==1){ if(find(cl.begin(),cl.end(),F)==cl.end()) cl.push_back(F);} else if(pc(F)>q[F]){ auto it=fl.find(F); if(it==fl.end()) fl[F]=q[F]; else it->second=min(it->second,q[F]); } } }
    // S itself is handled by the total; drop flats implied by nothing (keep all)
    Ctx C; for(auto&f:fl){ C.L.push_back(f.first); C.rho.push_back(f.second); C.dem.push_back(form(f.first,1,-f.second,f.second)); }
    vector<int> big; for(int c:cl) if(pc(c)>1) big.push_back(c); if(big.size()>16) die("big");
    vector<int> cbs; for(int b:cb) if((b&~S)==0) cbs.push_back(b);
    for(int T=0;T<1<<big.size();T++){ if(pc(T)>2*r) continue; Dic d0; d0.nc=n+1; d0.D=1; d0.nx=n+1; for(int i=0;i<=n;i++) d0.N.push_back(i);
      // outside S: w_x=0. w_x = m+u_x is used for x in S only: encode by dropping x outside S from every form
      auto fS=[&](vector<ll> c,ll mm){ return c; };
      vector<ll> mv(n+1,0); mv[n]=1; addrow(d0,mv,1);
      auto F=[&](int X,ll a,ll kk,ll mm){ vector<ll> c(n+1,0); ll tot=0; for(int x=0;x<n;x++) if(S>>x&1){ c[x]=R*a*(X>>x&1)+kk; tot+=c[x]; } c[n]=tot+R*mm; return c; };
      for(size_t i=0;i<C.L.size();i++) C.dem[i]=F(C.L[i],1,-C.rho[i],C.rho[i]);
      for(int x=0;x<n;x++) if(!(S>>x&1)){ vector<ll> z(n+1,0); z[x]=-1; addrow(d0,z,0); }
      for(int x=0;x<n;x++) if(S>>x&1) addrow(d0,F(1<<x,-1,1,0),1);
      vector<int> tight; for(int c:cl){ int t=0; for(size_t i=0;i<big.size();i++) if(big[i]==c&&(T>>i&1)) t=1; if(t){ tight.push_back(c); addrow(d0,F(c,1,-1,0),0); addrow(d0,F(c,-1,1,0),0);} else addrow(d0,F(c,-1,1,-1),0); }
      for(size_t i=0;i<C.L.size();i++) addrow(d0,F(C.L[i],-1,C.rho[i],0),0);
      if(!feas(d0)) continue;
      vector<int> cbt; for(int v:cbs){ bool ok=true; for(int c:tight) if(!(c&v)) ok=false; if(ok) cbt.push_back(v); }
      C.face=cbt; C.S=S; C.ch=false; C.sl.clear(); C.sv.clear();
      auto ad=[&](const vector<ll>&f,function<int(int)> h){ C.sl.push_back(f); vector<int> q; for(int b:cbt) q.push_back(h(b)); C.sv.push_back(q); };
      for(int x=0;x<n;x++) if(S>>x&1) ad(F(1<<x,1,0,0),[x](int b){return b>>x&1;});
      for(int c:cl) ad(F(c,-1,1,0),[c](int b){return 1-pc(b&c);});
      for(size_t i=0;i<C.L.size();i++){ int l=C.L[i],q=C.rho[i]; ad(F(l,-1,q,0),[l,q](int b){return q-pc(b&l);}); }
      auto go=[&](Dic&d,const char*nm,int e){ nstr++; if(nstr%PARTS!=PART) return; snode=0; done_++; int t=dfs(d,C,0); if(snode>50000){ fprintf(stderr,"big %d r=%d S=%d T=%d %s=%d nodes %lld -> %d\n",nstr,r,S,T,nm,e,snode,t); } if(t<1){ if(t<res) res=t; char buf[600]; int l=sprintf(buf,"  %s id=%d r=%d S=%d T=%d %s=%d w",t? "CAP":"EXC",nstr,r,S,T,nm,e); if(t==0){ for(int i=0;i<n;i++) l+=sprintf(buf+l," %lld",S>>i&1? expt[i]+expt[n]:0LL); l+=sprintf(buf+l," m %lld",expt[n]); } excs+=buf; excs+="\n"; } };
      for(int e=0;e<n;e++) if(S>>e&1){ Dic d=d0; vector<ll> z(n+1,0); z[e]=-1; addrow(d,z,0); C.E.clear(); for(int v:cbt) if(v>>e&1) C.E.push_back(v); go(d,"inc",e); }
      for(int c:cl){ if(find(tight.begin(),tight.end(),c)!=tight.end()) continue; Dic d=d0; addrow(d,F(c,1,-1,1),0); for(int x=0;x<n;x++) if(S>>x&1){ vector<ll> z(n+1,0); z[x]=1; addrow(d,z,1);} C.E.clear(); for(int v:cbt) if(!(v&c)) C.E.push_back(v); go(d,"om",c); } } }
  R=save; return res; }
int main(int c,char**v){ int k,id=0; if(c>1) SCAP=atoll(v[1]); if(c>3){PART=atoi(v[2]);PARTS=atoi(v[3]);} while(scanf("%d",&n)==1){ Bs A,B; if(scanf("%d",&k)!=1) return 1; for(int i=0,x;i<k;i++){ if(scanf("%d",&x)!=1) return 1; A.push_back(x);} if(scanf("%d",&k)!=1) return 1; for(int i=0,x;i<k;i++){ if(scanf("%d",&x)!=1) return 1; B.push_back(x);}
    memo.clear(); excs=""; nodes=nmix=nsingle=nsimp=ngen=0; nstr=0; int t=check(A,B,pc(A[0]),true); printf("%d %s done %lld strata %d nodes %lld single %lld mix %lld general %lld simplex %lld\n%s",id++,t==1?"WUC-PROVED":t==0?"EXCEPTION":"NODECAP",done_,nstr,nodes,nsingle,nmix,ngen,nsimp,excs.c_str()); fflush(stdout); } }

// Joint annealing of (M1,M2,p) against the peeling rules (floating point search; hits are re-verified exactly elsewhere).
// usage: ann seed seconds fixM2(0/1) mode < one line "n k1 B1.. k2 B2.."   mode 1: only Rule 1' margin; 2: Rule 1' and Rule 2
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <random>
#include <algorithm>
#include <chrono>
#include <set>
#include <string>
using namespace std; typedef vector<double> vd; mt19937_64 rng; static int pc(unsigned x){return __builtin_popcount(x);} static double U(){return (rng()>>11)*0x1p-53;}
int n,r; 
struct Mat{ vector<char> b; vector<int> L; vector<signed char> rk; vector<pair<int,int>> F; };
void fin(Mat&M){ int N=1<<n; M.rk.assign(N,0); vector<char> ind(N,0); for(int S:M.L) ind[S]=1; for(int S=N-1;S>=0;S--) if(ind[S]) for(int x=0;x<n;x++) if(S>>x&1) ind[S^(1<<x)]=1; for(int S=1;S<N;S++){ if(ind[S]) M.rk[S]=pc(S); else { int m=0; for(int x=0;x<n;x++) if(S>>x&1) m=max(m,(int)M.rk[S^(1<<x)]); M.rk[S]=m; } }
  M.F.clear(); for(int S=1;S<N;S++){ int q=M.rk[S]; if(q>=r||q<1) continue; bool ok=true; for(int x=0;x<n&&ok;x++){ if(S>>x&1){ if(q>1&&M.rk[S^(1<<x)]<q) ok=false; } else if(M.rk[S|1<<x]==q) ok=false; } if(ok&&q>1){ int lo=S&-S; for(int X=(S-1)&S;X&&ok;X=(X-1)&S) if(X&lo&&M.rk[X]+M.rk[S^X]==q) ok=false; } if(ok) M.F.push_back({S,q}); } }
bool setb(Mat&M,const vector<int>&L){ M.L=L; sort(M.L.begin(),M.L.end()); M.b.assign(1<<n,0); for(int x:M.L) M.b[x]=1; fin(M); return true; }
bool ismat(const Mat&M){ for(int A:M.L) for(int B:M.L){ int D=A&~B,E=B&~A; for(int x=0;x<n;x++) if(D>>x&1){ bool ok=false; for(int y=0;y<n&&!ok;y++) if(E>>y&1) ok=M.b[(A^(1<<x))|1<<y]; if(!ok) return false; } } return true; }
static bool sgam(const Mat&M,int rr){ int N=1<<n; vector<int> fl; for(int S=0;S<N;S++){ bool c=true; for(int x=0;x<n&&c;x++) if(!(S>>x&1)&&M.rk[S|1<<x]==M.rk[S]) c=false; if(c) fl.push_back(S);} vector<int> ord(N); for(int i=0;i<N;i++) ord[i]=i; stable_sort(ord.begin(),ord.end(),[](int a,int b){return pc(a)<pc(b);}); vector<int> al(N,0); for(int S:ord){ int v=pc(S)-M.rk[S]; for(int F:fl) if(F!=S&&!(F&~S)) v-=al[F]; al[S]=v; if(v<0) return false; } return true; }
struct Sb{ const Mat*M; int A,B; int d[16],c[16],k; int X[4096],Y[4096]; bool rec(int i,int used,int cnt){ if(i==k) return true; for(int j=0;j<k;j++) if(!(used>>j&1)){ bool ok=true; for(int s=0;s<cnt&&ok;s++){ int x=X[s]|1<<d[i],y=Y[s]|1<<c[j]; if(!M->b[(A&~x)|y]||!M->b[(B&~y)|x]) ok=false; else { X[cnt+s]=x; Y[cnt+s]=y; } } if(ok&&rec(i+1,used|1<<j,2*cnt)) return true; } return false; } };
bool sbo(const Mat&M){ static Sb S; S.M=&M; for(size_t i=0;i<M.L.size();i++) for(size_t j=0;j<i;j++){ S.A=M.L[i];S.B=M.L[j]; int D=S.A&~S.B,E=S.B&~S.A; if(pc(D)<3) continue; S.k=0; for(int x=0;x<n;x++) if(D>>x&1) S.d[S.k++]=x; int q=0; for(int x=0;x<n;x++) if(E>>x&1) S.c[q++]=x; S.X[0]=S.Y[0]=0; if(!S.rec(0,0,1)) return false; } return true; }
static bool gamm(const Mat&M){ if(sgam(M,r)) return true; Mat D; vector<int> L; for(int S:M.L) L.push_back(((1<<n)-1)^S); int R0=r; r=n-r; setb(D,L); bool g=sgam(D,r); r=R0; return g; }
bool move(const Mat&M,Mat&W,string&nm){ double u=U(); int full=(1<<n)-1; vector<int> L; if(u<.35){ int a=rng()%n,b=rng()%n; if(a==b) return false; for(int S:M.L){ int x=S>>a&1,y=S>>b&1; if(x!=y) S^=(1<<a)|(1<<b); L.push_back(S);} if([&]{auto z=L;sort(z.begin(),z.end());return z==M.L;}()) return false; setb(W,L); nm="tr"; return true; }
  bool du=rng()&1; Mat D; if(du){ for(int S:M.L) L.push_back(full^S); r=n-r; setb(D,L); } else D=M; L.clear(); bool ok=false;
  if(u<.6){ // replace e by a principal extension
    int e=rng()%n; vector<int> K; for(int S:D.L) if(!(S>>e&1)) K.push_back(S); if(K.size()){ // flats of D\e
      vector<int> fl; for(int S=1;S<=full;S++) if(!(S>>e&1)&&D.rk[S]>0){ bool c=true; for(int x=0;x<n&&c;x++) if(x!=e&&!(S>>x&1)&&D.rk[S|1<<x]==D.rk[S]) c=false; if(c) fl.push_back(S);} int F=fl[rng()%fl.size()]; if(U()<.5){ for(int t=0;t<6;t++){ int G=fl[rng()%fl.size()]; if(pc(G)>D.rk[G]){F=G;break;} } } set<int> A(K.begin(),K.end()); for(int S:K) for(int x=0;x<n;x++) if(S>>x&1&&F>>x&1) A.insert((S^(1<<x))|1<<e); L.assign(A.begin(),A.end()); ok=L!=D.L; nm="ext"; } }
  else if(u<.75){ vector<int> ch; for(auto&f:D.F) if(f.second==r-1&&pc(f.first)==r){ bool c=true; for(int x=0;x<n&&c;x++) if(f.first>>x&1&&D.rk[f.first^(1<<x)]!=r-1) c=false; if(c) ch.push_back(f.first);} if(ch.size()){ L=D.L; L.push_back(ch[rng()%ch.size()]); ok=true; nm="rlx"; } }
  else { vector<int> c; for(int S:D.L){ bool g=true; for(int x=0;x<n&&g;x++) if(S>>x&1) for(int y=0;y<n&&g;y++) if(!(S>>y&1)&&!D.b[(S^(1<<x))|1<<y]) g=false; if(g) c.push_back(S);} if(c.size()){ int S=c[rng()%c.size()]; for(int T:D.L) if(T!=S) L.push_back(T); ok=true; nm="tgt"; } }
  if(du){ r=n-r; for(int&S:L) S=full^S; nm+="*"; } if(!ok) return false; setb(W,L); return true; }

extern "C" { void seed(long x){rng.seed(x);} 
int mv(int n_,int r_,int k,const int*in,int*out){ n=n_;r=r_; Mat M,W; setb(M,vector<int>(in,in+k)); string nm; for(int t=0;t<200;t++) if(move(M,W,nm)&&W.L.size()>1&&ismat(W)){ copy(W.L.begin(),W.L.end(),out); return W.L.size(); } return 0; }
int defect(int n_,int r_,int k,const int*in){ n=n_;r=r_; Mat M; setb(M,vector<int>(in,in+k)); static Sb S; S.M=&M; int bad=0; for(size_t i=0;i<M.L.size();i++) for(size_t j=0;j<i;j++){ S.A=M.L[i];S.B=M.L[j]; int D=S.A&~S.B,E=S.B&~S.A; if(pc(D)<3) continue; S.k=0; for(int x=0;x<n;x++) if(D>>x&1) S.d[S.k++]=x; int q=0; for(int x=0;x<n;x++) if(E>>x&1) S.c[q++]=x; S.X[0]=S.Y[0]=0; if(!S.rec(0,0,1)) bad++; } return bad; } }

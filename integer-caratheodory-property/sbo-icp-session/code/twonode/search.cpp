// search N0 R0 FILE0 N1 R1 FILE1 LIMIT PRINT : the finite question for two SBO nodes, report section 1. The first line of each file is used.
// SPLIT "h0 h1" (critical facets, -1 for none), PATTERN (signs of the events + - ?), SRANGE "a b c d" (a/b <= s < c/d) choose the case.
// PRINT 1 writes the proof tree. The last line is PROVED or DONE, OPEN (a system that satisfies all rules), or STOP (limit).
// Settings that change the search only: PROBE, PP, PM, CANDW, SCORE, DL (largest product of sets for D), CL, CK, CM (cuts), CSP and GRP
// (branch on a small occurring set first), SEED. NOEXCHANGE switches Lemma 27 off (control).
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <sstream>
#include <string>
#include <tuple>
#include <vector>
using namespace std;
#define PC __builtin_popcount
typedef __int128 Z;typedef vector<int> Row;
struct Fail{int k;string s;};
int W,E,n0,NC;long leaves=0,maxNodes,hard=0,clashes=0,kills=0;bool PR,OFF;
struct Cert{vector<pair<int,Z>> y;};
bool verify(const vector<Row>&A,const vector<char>&st,int m,const Cert&c){Z t=0;for(auto&q:c.y){if(q.second<0)return false;if(st[q.first])t+=q.second;}if(t<=0)return false;
  for(int i=0;i<m;i++){Z s=0;for(auto&q:c.y)s+=q.second*A[q.first][i];if(s>0)return false;}return true;}
// solve the square system exactly by fraction-free elimination
bool exact(const vector<Row>&A,const vector<char>&st,const vector<int>&var,const vector<int>&eq,int M,Cert&c,int ray=-1){int k=var.size();if((int)eq.size()!=k)return false;vector<vector<Z>> T(k,vector<Z>(k+1));
  for(int i=0;i<k;i++){for(int j=0;j<k;j++)T[i][j]=A[var[j]][eq[i]]+(st[var[j]]?M:0);T[i][k]=ray<0?1:ray>=(int)A.size()?(eq[i]==ray-(int)A.size()?-1:0):-(A[ray][eq[i]]+(st[ray]?M:0));}Z den=1;
  for(int j=0;j<k;j++){int p=j;while(p<k&&T[p][j]==0)p++;if(p==k)return false;swap(T[p],T[j]);Z q=T[j][j];for(int i=0;i<k;i++)if(i!=j){Z z=T[i][j];for(int h=0;h<=k;h++){Z a,b;if(__builtin_mul_overflow(T[i][h],q,&a)||__builtin_mul_overflow(z,T[j][h],&b))return false;Z d=a-b;if(d%den!=0)return false;T[i][h]=d/den;}}den=q;}
  c.y.clear();for(int i=0;i<k;i++){Z v=den<0?-T[i][k]:T[i][k];if(v)c.y.push_back({var[i],v});}if(ray>=0&&ray<(int)A.size())c.y.push_back({ray,den<0?-den:den});return true;}
// 1: w has positive margin on the strict rows. 0: certificate.
int point(const vector<Row>&A,const vector<char>&st,int m,vector<double>&w,Cert&cert){int n=A.size();const int M=8;vector<double> T(m*n),r(m),O(n);for(int i=0;i<m;i++){for(int j=0;j<n;j++)T[i*n+j]=A[j][i]+(st[j]?M:0);r[i]=1+1e-7*(1+(i*7919%1009)/1009.);}
  for(int j=0;j<n;j++)O[j]=st[j]?-1:0;vector<int> bs(m),nb(n);for(int i=0;i<m;i++)bs[i]=n+i;for(int j=0;j<n;j++)nb[j]=j;double val=0;
  auto rounded=[&](const vector<double>&y){cert.y.clear();for(int j=0;j<n;j++){long long z=llround(y[j]*1e8);if(z>0)cert.y.push_back({j,z});}return verify(A,st,m,cert);};
  auto current=[&](){vector<double> y(n,0);for(int i=0;i<m;i++)if(bs[i]<n)y[bs[i]]=max(0.,r[i]);return y;};
  for(int it=0;it<20000;it++){if(val>1./M+1e-4&&rounded(current()))return 0;
    int q=-1;double b=-1e-9;for(int j=0;j<n;j++)if(O[j]<b)b=O[j],q=j;
    if(q<0){double lam=1/val-M;if(lam<1e-7){vector<int> var,eq;for(int i=0;i<m;i++)if(bs[i]<n)var.push_back(bs[i]);for(int j=0;j<n;j++)if(nb[j]>=n)eq.push_back(nb[j]-n);hard++;if(exact(A,st,var,eq,M,cert)&&verify(A,st,m,cert))return 0;throw Fail{3,"NOCERT"};}
      w.assign(m,0);double t=0;for(int j=0;j<n;j++)if(nb[j]>=n)w[nb[j]-n]=max(0.,O[j]),t+=max(0.,O[j]);for(double&x:w)x=x/t<1e-9?0:x/t;return 1;}
    int p=-1;double rr=1e18;for(int i=0;i<m;i++)if(T[i*n+q]>1e-9){double z=r[i]/T[i*n+q];if(z<rr)rr=z,p=i;}
    if(p<0){auto y=current();double step=1/-O[q];if(nb[q]<n)y[nb[q]]+=step;for(int i=0;i<m;i++)if(bs[i]<n)y[bs[i]]=max(0.,y[bs[i]]-step*T[i*n+q]);if(rounded(y))return 0;{vector<int> var,eq;for(int i=0;i<m;i++)if(bs[i]<n)var.push_back(bs[i]);for(int j=0;j<n;j++)if(nb[j]>=n)eq.push_back(nb[j]-n);hard++;if(exact(A,st,var,eq,M,cert,nb[q])&&verify(A,st,m,cert))return 0;}throw Fail{3,"NORAY"};}
    double*P=&T[p*n];double z=P[q];for(int j=0;j<n;j++)P[j]/=z;r[p]/=z;P[q]=1/z;for(int i=0;i<m;i++)if(i!=p&&T[i*n+q]!=0){double*I=&T[i*n];double a=I[q];I[q]=0;for(int j=0;j<n;j++)I[j]-=a*P[j];r[i]-=a*r[p];}double a=O[q];O[q]=0;for(int j=0;j<n;j++)O[j]-=a*P[j];val-=a*r[p];swap(bs[p],nb[q]);}
  throw Fail{3,"CYCLE"};}


struct Facet{int m,b,node;};vector<Facet> FA;                // global masks
vector<int> B[2];vector<int> TR;vector<char> GG;vector<vector<signed char>> HT; // trace, g, heights
struct State{vector<char> on;vector<uint32_t> why;vector<vector<int>> occ;vector<Row> R;vector<char> st;vector<int> ws;int cut=0;};
int NP;                                                        // psi: 0 g, 1+e x_e, 1+E+e 1-x_e, 1+2E+k slack k
Row form(int p){Row z(W,0);if(p==0)z[E]=1;else if(p<=E)z[p-1]=1;else if(p<=2*E)z[p-1-E]=-1,z[E+1]=1;else{auto&f=FA[p-1-2*E];for(int e=0;e<E;e++)z[e]=-(f.m>>e&1);z[E+1]=f.b;}return z;}
bool one(int c,int p){return p==0?GG[c]:p<=E?TR[c]>>(p-1)&1:p<=2*E?!(TR[c]>>(p-1-E)&1):HT[p-1-2*E][c]==1;}
// Exchange seen from node t. The other node is exchanged along a strong ordering of its own: its two traces stay bases and keep
// the sum of their incidence vectors. Types are numbered (1-g)*nA*nB+a*nB+b.
int nt[2],nb[2],shf[2];static uint64_t M[2][2][2][64];       // M[view][t][g][trace]: possible partners on the other node
struct Cand{vector<pair<signed char,signed char>> m;uint64_t mu=0,mw=0;};
vector<Cand> CD[2][2][64][64];static uint64_t ZM[2][64][64];static signed char WM[2][64][64][64];
int typ(int g,int a,int b){return (1-g)*nb[0]*nb[1]+a*nb[1]+b;}
void view(const vector<char>&on,int v){memset(M[v],0,sizeof M[v]);int c=0;for(int g=1;g>=0;g--)for(int a=0;a<nb[0];a++)for(int b=0;b<nb[1];b++,c++)if(on[c])M[v][0][g][a]|=1ull<<b,M[v][1][g][b]|=1ull<<a;}
void setup(){for(int t=0;t<2;t++){int n=nt[t],N=nb[t];vector<int> ix(1<<n,-1);for(int i=0;i<N;i++)ix[B[t][i]]=i;
  for(int x=0;x<N;x++)for(int y=0;y<N;y++){int a=B[t][x],b=B[t][y];ZM[t][x][y]=0;for(int z=0;z<N;z++){int e=B[t][z];if((e&(a&b))!=(a&b)||(e&~(a|b)))continue;int w=ix[(a&b)|((a|b)&~e)];if(w>=0)ZM[t][x][y]|=1ull<<z,WM[t][x][y][z]=w;}
    vector<int> p,q;for(int e=0;e<n;e++){if((a&~b)>>e&1)p.push_back(1<<e);if((b&~a)>>e&1)q.push_back(1<<e);}int k=p.size();
    for(int gd=0;gd<2;gd++){set<set<pair<int,int>>> all;vector<int> pi(k);for(int i=0;i<k;i++)pi[i]=i;
      do for(int out=gd?0:-1;out<(gd?max(k,1):0);out++){set<pair<int,int>> m;for(int s=0;s<1<<k;s++){if(out>=0&&k&&s>>out&1)continue;int d=0;for(int i=0;i<k;i++)if(s>>i&1)d|=p[i]|q[pi[i]];int u=ix[a^d],v=ix[b^d];if((u<0&&v<0)||(u==x&&v==y))continue;if(!gd&&u==y&&v==x)continue;if(!gd&&u<v)swap(u,v);m.insert({u,v});}all.insert(m);}while(next_permutation(pi.begin(),pi.end()));
      for(auto&m:all){bool dom=false;for(auto&o:all)if(o.size()<m.size()&&includes(m.begin(),m.end(),o.begin(),o.end()))dom=true;if(!dom){Cand c;for(auto&z:m){c.m.push_back({(signed char)z.first,(signed char)z.second});if(z.first>=0)c.mu|=1ull<<z.first;if(z.second>=0)c.mw|=1ull<<z.second;}CD[t][gd][x][y].push_back(c);}}}}}}
static uint64_t lastU,lastW;
bool part(int v,int t,int gc,int gd,int x,int y,int a,int b){ // a type (x,a,gc) and a type (y,b,gd), gc>=gd
  uint64_t zm=ZM[1-t][a][b];auto&R=M[v][t];const signed char*wm=WM[1-t][a][b];
  for(auto&c:CD[t][gc!=gd][x][y]){bool ok=true;for(auto&z:c.m){int u=z.first,w=z.second;
      if(w<0){if(!(R[gc][u]&zm)&&!(gc==gd&&(R[gd][u]&zm))){ok=false;break;}}
      else if(u<0){if(!(R[gd][w]&zm)){ok=false;break;}}
      else{uint64_t h=R[gc][u]&zm;bool f=false;while(h){int i=__builtin_ctzll(h);h&=h-1;if(R[gd][w]>>wm[i]&1){f=true;break;}}if(!f){ok=false;break;}}}
    if(ok){lastU=c.mu;lastW=c.mw;return true;}}
  return false;}
struct Hint{uint64_t m[2][2];uint32_t ser=0;short h=-1;uint16_t l=0;};static Hint fill_;
vector<uint64_t> known;vector<uint64_t> trailK;
bool clash(int v,int c,int d){if(OFF||c==d)return false;if(c>d)swap(c,d);uint64_t kb=(uint64_t)c*NC+d;if(known[kb>>6]>>(kb&63)&1)return true;clashes++;int N=nb[0]*nb[1],gc=c<N,gd=d<N,a=c%N/nb[1],b=c%nb[1],a2=d%N/nb[1],b2=d%nb[1];
  memset(fill_.m,0,sizeof fill_.m);bool ok=true;if(a!=a2){ok=part(v,0,gc,gd,a,a2,b,b2);if(ok)fill_.m[0][gc]|=lastU,fill_.m[0][gd]|=lastW;}if(ok&&b!=b2){ok=part(v,1,gc,gd,b,b2,a,a2);if(ok)fill_.m[1][gc]|=lastU,fill_.m[1][gd]|=lastW;}if(ok)return false;
  if(v==0){known[kb>>6]|=1ull<<(kb&63);trailK.push_back(kb);}return true;}
// a class X occurs: some type of X is a base. It excludes c if every type of X that is still possible does.
bool clashX(const vector<char>&on,int v,const vector<int>&X,int c){if(OFF)return false;for(int o:X)if(on[o]&&(o==c||!clash(v,o,c)))return false;return true;}
bool empty(const State&S,const vector<int>&X){for(int o:X)if(S.on[o])return false;return true;}
uint32_t side[2];
// classes of types that contain c, large ones first
vector<int> CR;                                                // critical facets and the facets of the events that occur
int PROBE=getenv("PROBE")?atoi(getenv("PROBE")):0;long probes=0,pruned=0;
vector<vector<int>> classes(const State&S,int c){set<vector<int>> r;int L[2]={(1<<n0)-1,((1<<E)-1)&~((1<<n0)-1)};
  for(int t=0;t<2;t++){vector<int> X,Y;bool harmless=!(S.why[c]&side[1-t]);for(int k=0;k<NC;k++)if(S.on[k]&&GG[k]==GG[c]&&!((TR[k]^TR[c])&L[t])){X.push_back(k);if(harmless&&!(S.why[k]&side[1-t]))Y.push_back(k);}r.insert(X);if(!Y.empty())r.insert(Y);}
  if(!CR.empty())for(int t=0;t<2;t++){vector<int> X;for(int k=0;k<NC;k++)if(S.on[k]&&GG[k]==GG[c]&&!((TR[k]^TR[c])&L[t])){bool ok=true;for(int F:CR)if(FA[F].node!=t)ok&=HT[F][k]==HT[F][c];if(ok)X.push_back(k);}r.insert(X);}
  r.insert({c});return vector<vector<int>>(r.begin(),r.end());}
void drop(State&S,int F,int f,int p){for(int c=0;c<NC;c++)if(S.on[c]&&(S.why[c]>>F&1)&&HT[F][c]==f&&one(c,p)){S.why[c]&=~(1u<<F);if(!S.why[c])S.on[c]=0;}}
Row needRow(int F,int f,int p){Row a=form(p),b=form(1+2*E+F);for(int i=0;i<W;i++)a[i]=f*a[i]-b[i];return a;}
auto T0=chrono::steady_clock::now();
double prog=0;uint64_t seed_=getenv("SEED")?atoll(getenv("SEED")):0;double noise(){if(!seed_)return 1;seed_=seed_*6364136223846793005ull+1442695040888963407ull;return 0.5+(seed_>>33)/(double)(1u<<31);}const int TOPN=12;
// remove every type excluded by an occurring class until nothing changes. hint: last compatible member
// Each pass is a level. A witness found on a level of the current path stays valid unless one of its rows changed since.
struct Level{uint32_t ser;uint64_t row[2][2][64],delta[2][2],since[2][2];};static vector<Level> lev(20000);int nlev=0;uint32_t serial=0;long quick=0;
void push(){if(nlev&&!memcmp(lev[nlev-1].row,M[0],sizeof M[0]))return;assert(nlev<(int)lev.size());Level&L=lev[nlev];L.ser=++serial;memcpy(L.row,M[0],sizeof L.row);memset(L.since,0,sizeof L.since);for(int t=0;t<2;t++)for(int g=0;g<2;g++){uint64_t d=0;if(nlev)for(int u=0;u<64;u++)if(L.row[t][g][u]!=lev[nlev-1].row[t][g][u])d|=1ull<<u;L.delta[t][g]=d;for(int k=nlev-1;k>=0;k--)lev[k].since[t][g]=k==nlev-1?d:lev[k+1].since[t][g]|lev[k+1].delta[t][g];}nlev++;}
vector<vector<Hint>> hint;int PM=getenv("PM")?atoi(getenv("PM")):99,PP=getenv("PP")?atoi(getenv("PP")):99,passes=99;
// witnesses of a class with one type are kept under the number of the type, others under their position
static int slotOf[8000],owner[300],clockHand=0;vector<vector<Hint>> single;
vector<Hint>&table(size_t o,int c){if(c<0)return hint[o];if(single.empty()){single.assign(300,vector<Hint>(NC));memset(slotOf,-1,sizeof slotOf);memset(owner,-1,sizeof owner);}int k=slotOf[c];if(k<0){k=clockHand;clockHand=(clockHand+1)%300;if(owner[k]>=0)slotOf[owner[k]]=-1;owner[k]=c;slotOf[c]=k;for(auto&q:single[k])q.h=-1;}return single[k];}
bool settled(const State&S,size_t o){auto&X=S.occ[o];if(X.size()<2)return false;for(size_t k=0;k<S.occ.size();k++)if(k!=o&&S.occ[k].size()==1&&binary_search(X.begin(),X.end(),S.occ[k][0]))return true;return false;}
bool spread(State&T){int left=passes;for(auto&X:T.occ)if(!is_sorted(X.begin(),X.end()))sort(X.begin(),X.end());if(hint.size()<T.occ.size())hint.resize(T.occ.size(),vector<Hint>(NC));
  for(bool ch=true;ch&&left--;){ch=false;view(T.on,0);push();for(size_t o=0;o<T.occ.size();o++){auto&X=T.occ[o];{size_t k=0;for(int x:X)if(T.on[x])X[k++]=x;X.resize(k);}if(X.empty())return false;if(settled(T,o))continue;static vector<char> in;in.assign(NC,0);for(int x:X)in[x]=1;auto&H=table(o,X.size()==1?X[0]:-1);
    for(int c=0;c<NC;c++)if(T.on[c]&&!in[c]){Hint&q=H[c];if(q.h>=0&&in[q.h]){if(q.l<nlev&&lev[q.l].ser==q.ser){auto&s=lev[q.l].since;if(!((s[0][0]&q.m[0][0])|(s[0][1]&q.m[0][1])|(s[1][0]&q.m[1][0])|(s[1][1]&q.m[1][1]))){quick++;continue;}}
        if(!clash(0,q.h,c)){memcpy(q.m,fill_.m,sizeof q.m);q.l=nlev-1;q.ser=lev[nlev-1].ser;continue;}}
      bool ok=false;for(int x:X)if(!clash(0,x,c)){memcpy(q.m,fill_.m,sizeof q.m);q.h=x;q.l=nlev-1;q.ser=lev[nlev-1].ser;ok=true;break;}if(!ok){T.on[c]=0;kills++;ch=true;}}}}
  view(T.on,0);push();for(auto&X:T.occ)if(empty(T,X))return false;return true;}
// Derived occurrences. If w and u occur, the exchanges of their true pairing occur as well. A trace that some exchange of every
// possible pairing reaches therefore occurs, with one of the partners collected in the mask.
int DL=getenv("DL")?atoi(getenv("DL")):0;const int DO=20;long derived=0;vector<string> notes;
int tr(int c,int t){return t?c%nb[1]:c%(nb[0]*nb[1])/nb[1];}
bool derive(State&S,bool log){bool any=false;int N=nb[0]*nb[1];
  for(size_t j=1;j<S.occ.size()&&(int)S.occ.size()<DO;j++)for(size_t i=0;i<j&&(int)S.occ.size()<DO;i++){if(settled(S,i)||settled(S,j))continue;const vector<int>*X=&S.occ[i],*Y=&S.occ[j];if((long)X->size()*(long)Y->size()>DL)continue;if(((*X)[0]<N)!=(X->back()<N)||((*Y)[0]<N)!=(Y->back()<N))continue;if((*X)[0]>=N&&(*Y)[0]<N)swap(X,Y);
    int gc=(*X)[0]<N,gd=(*Y)[0]<N;vector<vector<int>> add;
    for(int t=0;t<2;t++){auto&R=M[0][t];uint64_t mk[2][64];int cnt[2][64];memset(mk,0,sizeof mk);memset(cnt,0,sizeof cnt);int V=0;bool dead=false;
      for(int c:*X){for(int d:*Y){int x=tr(c,t),y=tr(d,t),a=tr(c,1-t),b=tr(d,1-t);if(c==d||x==y){dead=true;break;}uint64_t zm=ZM[1-t][a][b];const signed char*wm=WM[1-t][a][b];
          for(auto&q:CD[t][gc!=gd][x][y]){static uint64_t lm[2][64];static int st[2][64];static int stamp=0;stamp++;bool ok=true;static vector<pair<int,int>> keys;keys.clear();
            auto put=[&](int g,int u,uint64_t m){if(st[g][u]!=stamp){st[g][u]=stamp;lm[g][u]=m;keys.push_back({g,u});}else if(__builtin_popcountll(m)<__builtin_popcountll(lm[g][u]))lm[g][u]=m;};
            for(auto&z:q.m){int u=z.first,w=z.second;uint64_t A=0,B=0;uint64_t h=u>=0?R[gc][u]&zm:zm;while(h){int e=__builtin_ctzll(h);h&=h-1;if(w<0||R[gd][w]>>wm[e]&1)A|=1ull<<e,B|=1ull<<wm[e];}if(!A){ok=false;break;}if(u>=0)put(gc,u,A);if(w>=0)put(gd,w,B);}
            if(!ok)continue;V++;for(auto&k:keys)cnt[k.first][k.second]++,mk[k.first][k.second]|=lm[k.first][k.second];}}
        if(dead)break;}
      if(dead)continue;if(!V){if(log)notes.push_back("D "+to_string(i)+" "+to_string(j)+" "+to_string(t));S.occ.push_back({});return true;}
      for(int g=0;g<2;g++)for(int u=0;u<nb[t];u++)if(cnt[g][u]==V){vector<int> K;for(int z=0;z<nb[1-t];z++)if(mk[g][u]>>z&1)K.push_back(t?typ(g,z,u):typ(g,u,z));sort(K.begin(),K.end());bool imp=false;for(auto&O:S.occ)if(includes(K.begin(),K.end(),O.begin(),O.end()))imp=true;for(auto&O:add)if(includes(K.begin(),K.end(),O.begin(),O.end()))imp=true;
        if(!imp){add.push_back(K);if(log){string q="D "+to_string(i)+" "+to_string(j)+" "+to_string(t);for(int k:K)q+=" "+to_string(k);notes.push_back(q);}derived++;}}}
    for(auto&K:add)S.occ.push_back(K),any=true;}
  return any;}
// Cuts. In every combination of the inequalities with a positive weight on a strict one, some type with a positive value occurs.
// Certificates that use only the inequalities of the case are kept and used at all nodes.
struct Cut{vector<uint64_t> pos;Cert y;long used=0;};vector<Cut> pool;set<vector<uint64_t>> inPool;size_t nbase=0;int CL=getenv("CL")?atoi(getenv("CL")):0,CK=getenv("CK")?atoi(getenv("CK")):2,CM=getenv("CM")?atoi(getenv("CM")):12,CP=0,PS=4000;long cutUse=0,cutShut=0;size_t ring=0;
vector<char> price(const State&S,const Cert&y){vector<Z> T(W,0);for(auto&q:y.y)for(int e=0;e<W;e++)T[e]+=q.second*S.R[q.first][e];vector<char> p(NC,0);int c=0;vector<Z> va,vb;for(int a:B[0]){Z v=T[E+1];for(int e=0;e<n0;e++)if(a>>e&1)v+=T[e];va.push_back(v);}for(int b:B[1]){Z v=0;for(int e=n0;e<E;e++)if(b>>(e-n0)&1)v+=T[e];vb.push_back(v);}
  for(int g=1;g>=0;g--)for(Z a:va)for(Z b:vb)p[c++]=a+b+(g?T[E]:0)>0;return p;}
void keep(const State&S,const Cert&y){if(!CL)return;for(auto&q:y.y)if(q.first>=(int)nbase)return;auto p=price(S,y);vector<uint64_t> b(NC/64+1,0);for(int c=0;c<NC;c++)if(p[c])b[c>>6]|=1ull<<(c&63);if(!inPool.insert(b).second)return;if((int)pool.size()<PS)pool.push_back({b,y});else{inPool.erase(pool[ring].pos);pool[ring]={b,y};ring=(ring+1)%PS;}}
string text(char k,const Cert&y){string o(1,k);for(auto&q:y.y){assert(q.second<(Z)4e18);o+=" "+to_string(q.first)+" "+to_string((long long)q.second);}return o;}
// 1: closed by a cut, 2: some occurrences added, 0: nothing
int cuts(State&S,Cert&out,bool log,int most){if(pool.empty())return 0;vector<uint64_t> on(NC/64+1,0);for(int c=0;c<NC;c++)if(S.on[c])on[c>>6]|=1ull<<(c&63);int w=on.size();vector<pair<int,int>> best;
  for(size_t i=0;i<pool.size();i++){auto&p=pool[i].pos;int k=0;for(int e=0;e<w&&k<=CL;e++)k+=__builtin_popcountll(p[e]&on[e]);if(!k){out=pool[i].y;cutShut++;return 1;}if(k<=CL)best.push_back({k,(int)i});}
  sort(best.begin(),best.end());vector<vector<uint64_t>> have;for(auto&X:S.occ){vector<uint64_t> b(w,0);for(int c:X)if(S.on[c])b[c>>6]|=1ull<<(c&63);have.push_back(b);}int added=0;
  for(auto&z:best){if(added>=most||S.cut>=CM)break;auto&p=pool[z.second].pos;vector<uint64_t> q(w);for(int e=0;e<w;e++)q[e]=p[e]&on[e];bool imp=false;for(auto&h:have){bool in=true;for(int e=0;e<w&&in;e++)in=!(h[e]&~q[e]);if(in){imp=true;break;}}if(imp)continue;
    vector<int> X;for(int c=0;c<NC;c++)if(q[c>>6]>>(c&63)&1)X.push_back(c);S.occ.push_back(X);S.cut++;have.push_back(q);if(log)notes.push_back(text('C',pool[z.second].y));cutUse++;added++;}
  return added?2:0;}
// 0: go on, 1: certificate, 2: an occurring class is empty
int grow(State&S,bool deep,bool log,Cert&out){if(log)notes.clear();while(true){if(!spread(S))return 2;for(auto&X:S.occ)sort(X.begin(),X.end());if(CL){int r=cuts(S,out,log,deep?CK:CP);if(r==1)return 1;if(r==2)continue;}if(!deep||!DL||!derive(S,log))return 0;}}
struct Scope{size_t m=trailK.size();int n=nlev;~Scope(){nlev=n;while(trailK.size()>m){uint64_t kb=trailK.back();known[kb>>6]&=~(1ull<<(kb&63));trailK.pop_back();}}};
// 0: a point exists, 1: certificate, 2: an occurring class is empty
long lps=0;
int relax(State&S,vector<double>&w,Cert&out,bool main){lps++;
  {int r=grow(S,main,main,out);if(r)return r;}
  vector<int>&id=S.ws;{vector<int> k;for(int c:id)if(S.on[c])k.push_back(c);id=k;}
  while(true){int m=id.size();Cert ce;bool feas=false;
    if(m==0){for(size_t t=0;t<S.R.size();t++)if(S.st[t]){ce.y.push_back({(int)t,1});break;}}
    else{vector<Row> A;vector<char> st;vector<int> src;map<pair<Row,bool>,int> seen;bool done=false;
      for(size_t t=0;t<S.R.size();t++){Row a(m);bool zero=true,pos=true;for(int i=0;i<m;i++){int v=0,c=id[i];for(int e=0;e<E;e++)if(TR[c]>>e&1)v+=S.R[t][e];v+=S.R[t][E+1]+(GG[c]?S.R[t][E]:0);a[i]=v;zero&=!v;pos&=v>=0;}
        bool allneg=true;for(int v:a)allneg&=v<=0;if(allneg&&S.st[t]){ce.y.push_back({(int)t,1});done=true;break;}
        if(pos&&!S.st[t])continue;if(seen.insert({{a,S.st[t]},0}).second)A.push_back(a),st.push_back(S.st[t]),src.push_back(t);}
      if(!done){feas=point(A,st,m,w,ce);if(!feas)for(auto&q:ce.y)q.first=src[q.first];}}
    if(feas)break;
    // price all types
    vector<Z> T(W,0);for(auto&q:ce.y)for(int e=0;e<W;e++)T[e]+=q.second*S.R[q.first][e];
    vector<Z> va(1<<n0,0),vb(1<<(E-n0),0);for(int a:B[0]){Z v=T[E+1];for(int e=0;e<n0;e++)if(a>>e&1)v+=T[e];va[a]=v;}for(int b:B[1]){Z v=0;for(int e=n0;e<E;e++)if(b>>(e-n0)&1)v+=T[e];vb[b]=v;}
    int added=0;{vector<pair<Z,int>> pos;for(int c=0;c<NC;c++)if(S.on[c]){Z v=va[TR[c]&((1<<n0)-1)]+vb[TR[c]>>n0]+(GG[c]?T[E]:0);if(v>0)pos.push_back({v,c});}
      size_t K=min<size_t>(pos.size(),40);partial_sort(pos.begin(),pos.begin()+K,pos.end(),[](auto&x,auto&y){return x.first>y.first||(x.first==y.first&&x.second<y.second);});
      for(size_t k=0;k<K&&added<12;k++){id.push_back(pos[k].second);added++;}}
    if(!added){out=ce;keep(S,ce);return 1;}}

  return 0;}
void solve(State S,int depth){Scope scope;struct Done{int&d;bool leaf=true;~Done(){if(leaf)prog+=pow(2.,-d);}}D{depth};
again:if(++leaves>maxNodes)throw Fail{2,"LIMIT"};if(depth>6000)throw Fail{2,"DEEP"};
  if(leaves%500==0){fprintf(stderr,"done %.5f nodes %ld depth %d occ %zu ws %zu clash %ld kills %ld time %.0f\n",prog,leaves,depth,S.occ.size(),S.ws.size(),clashes,kills,chrono::duration<double>(chrono::steady_clock::now()-T0).count());}
  vector<double> w;Cert ce;{passes=PM;int r=relax(S,w,ce,true);if(PR)for(auto&q:notes)puts(q.c_str());if(r==2){if(PR)puts("X");return;}if(r==1){if(PR){printf("L");for(auto&q:ce.y){assert(q.second<(Z)4e18);printf(" %d %lld",q.first,(long long)q.second);}puts("");}return;}}
  vector<int>&id=S.ws;
  int m=id.size();vector<double> x(W,0);vector<int> sup;vector<double> sw;for(int i=0;i<m;i++)if(w[i]>0){sup.push_back(id[i]);sw.push_back(w[i]);x[E]+=GG[id[i]]?w[i]:0;x[E+1]+=w[i];for(int e=0;e<E;e++)if(TR[id[i]]>>e&1)x[e]+=w[i];}
  if(id.size()>260){vector<int> k=sup;for(int i=m-1;i>=0&&k.size()<160;i--)if(!(w[i]>0))k.push_back(id[i]);id=k;}
  vector<double> ps(NP);for(int p=0;p<NP;p++){Row a=form(p);double t=0;for(int e=0;e<W;e++)t+=a[e]*x[e];ps[p]=t;}
  int nf=FA.size();
  auto bad=[&](int F,int f,int p){return f*ps[p]-ps[1+2*E+F]<=1e-7;};
  auto branch=[&](tuple<int,int,int> q){auto[F,f,p]=q;if(PR)printf("N %d %d %d\n",F,f,p);Row r=needRow(F,f,p),neg=r;for(int&z:neg)z=-z;State T=S;drop(T,F,f,p);T.R.push_back(neg);T.st.push_back(0);solve(T,depth+1);S.R.push_back(r);S.st.push_back(1);depth++;};
  for(int lev=0;lev<2;lev++){int top=lev?NP:1;
    // which p are violated for each (F,f)
    map<tuple<int,int,int>,double> sc;
    for(size_t i=0;i<sup.size();i++){int c=sup[i];bool fine=false;map<tuple<int,int,int>,double> loc;for(int F=0;F<nf&&!fine;F++)if(S.why[c]>>F&1){int f=HT[F][c];bool v=false;for(int p=0;p<top;p++)if(one(c,p)&&bad(F,f,p)){v=true;loc[{F,f,p}]=sw[i]*(0.01-f*ps[p]+ps[1+2*E+F]);}if(!v)fine=true;}if(!fine)for(auto&z:loc)sc[z.first]+=z.second;}
    if(!sc.empty()){auto b=sc.begin();for(auto it=sc.begin();it!=sc.end();++it)if(it->second>b->second)b=it;branch(b->first);goto again;}
    auto search=[&](int v,int&a,int&b){a=b=-1;double bst=0;for(size_t i=0;i<sup.size();i++)for(size_t k=i+1;k<sup.size();k++)if(min(sw[i],sw[k])>bst&&clash(v,sup[i],sup[k]))bst=min(sw[i],sw[k]),a=sup[i],b=sup[k];return a>=0;};
    int a,b;if(search(0,a,b)){vector<int> best;vector<int> top;for(size_t i=0;i<sup.size();i++)top.push_back(i);sort(top.begin(),top.end(),[&](int i,int j){return sw[i]>sw[j];});if((int)top.size()>TOPN)top.resize(TOPN);double bs=-1;vector<pair<double,vector<int>>> cand;static int SC=getenv("SCORE")?atoi(getenv("SCORE")):1;static int CW=getenv("CANDW")?atoi(getenv("CANDW")):4;
      vector<int> cw;{map<int,double> q;for(size_t i=0;i<top.size();i++)for(size_t k=i+1;k<top.size();k++)if(clash(0,sup[top[i]],sup[top[k]])){double v=min(sw[top[i]],sw[top[k]]);q[top[i]]+=v;q[top[k]]+=v;}vector<pair<double,int>> r;for(auto&z:q)r.push_back({-z.second,z.first});sort(r.begin(),r.end());for(auto&z:r)if((int)cw.size()<CW)cw.push_back(sup[z.second]);if(cw.empty())cw={a,b};}
      for(int w:cw){auto cl=classes(S,w);for(auto&X:cl){double sco=0,in=0;for(int i:top)if(clashX(S.on,0,X,sup[i]))sco+=sw[i];if(sco<=0&&!(X.size()==1&&best.empty()))continue;for(size_t i=0;i<sup.size();i++)if(binary_search(X.begin(),X.end(),sup[i]))in+=sw[i];
        double v=SC==1?sco*in:SC==2?sco*log(2.+X.size()):SC==3?min(sco,in):sco*in*log(2.+X.size());if(PROBE)cand.push_back({-v*noise(),X});if(v>bs)bs=v,best=X;}}
      static int CSP=getenv("CSP")?atoi(getenv("CSP")):0;if(CSP){int bo=-1;size_t bz=CSP+1;for(size_t o=0;o<S.occ.size();o++){size_t z=0;for(int c:S.occ[o])z+=S.on[c];if(z>1&&z<bz&&!settled(S,o))bz=z,bo=o;}
        if(bo>=0){cand.clear();best.clear();static int GRP=getenv("GRP")?atoi(getenv("GRP")):0;vector<int> X;for(int c:S.occ[bo])if(S.on[c])X.push_back(c);best={X[0]};for(int c:X){double in=0;for(size_t i=0;i<sup.size();i++)if(sup[i]==c)in+=sw[i];cand.push_back({-in-1e-6*noise(),{c}});}
          if(GRP&&X.size()>=8){cand.clear();for(int F=0;F<nf;F++)for(int f=0;f<3;f++){vector<int> Y;for(int c:X)if(HT[F][c]<=f)Y.push_back(c);size_t q=min(Y.size(),X.size()-Y.size());if(q*3>=X.size())cand.push_back({-(double)q,Y});}if(cand.empty())for(int c:X)cand.push_back({0,{c}});}}}
      if(PROBE){sort(cand.begin(),cand.end());cand.erase(unique(cand.begin(),cand.end()),cand.end());double bq=-1;int al=0;for(char z:S.on)al+=z;
        int which=-1;int np=min<int>(cand.size(),PROBE);
        for(int i=0;i<np;i++){double pr[2];bool shut=false;int side_=0;for(int k=0;k<2&&!shut;k++){probes++;Scope sc;State T=S;
            auto&X=cand[i].second;if(k)T.occ.push_back(X);else for(int o:X)T.on[o]=0;
            vector<double> w2;Cert c2;passes=PP;int r=relax(T,w2,c2,false);if(r){shut=true;side_=k;pruned++;break;}int a2=0;for(char z:T.on)a2+=z;pr[k]=1-a2/(double)al;}
          view(S.on,0);if(shut){double sz=cand[i].second.size();double v=1e6*(side_?sz:100./sz);if(v>bq)bq=v,which=i;if(v>=3e7)break;continue;}double q=(pr[0]+1e-3)*(pr[1]+1e-3)*noise();if(q>bq)bq=q,which=i;}
        if(which>=0)best=cand[which].second;}
      if(PR){printf("P");for(int o:best)printf(" %d",o);puts("");}State T=S;T.occ.push_back(best);solve(T,depth+1);for(int o:best)S.on[o]=0;depth++;goto again;}
    vector<char> on=S.on;map<tuple<int,int,int>,int> cnt;
    for(int c=0;c<NC;c++)if(on[c]){bool fine=false;for(int F=0;F<nf&&!fine;F++)if(S.why[c]>>F&1){bool v=false;for(int p=0;p<top&&!v;p++)if(one(c,p)&&bad(F,HT[F][c],p))v=true;if(!v)fine=true;}if(!fine)on[c]=0;}
    view(on,1);bool hid=search(1,a,b);if(hid){for(int c=0;c<NC;c++)if(S.on[c]&&!on[c])for(int F=0;F<nf;F++)if(S.why[c]>>F&1)for(int p=0;p<top;p++)if(one(c,p)&&bad(F,HT[F][c],p))cnt[{F,HT[F][c],p}]++;
      auto t=cnt.begin();for(auto it=cnt.begin();it!=cnt.end();++it)if(it->second>t->second)t=it;branch(t->first);goto again;}}
  string o="OPEN";char t[64];for(double z:x){snprintf(t,64," %.4f",z);o+=t;}for(size_t i=0;i<sup.size();i++){snprintf(t,64," |%.4f %d,%d,%d",sw[i],TR[sup[i]]&((1<<n0)-1),TR[sup[i]]>>n0,GG[sup[i]]);o+=t;}throw Fail{1,o};}
void node(int t,int n,int r,const char*f,int shift){ifstream in(f);string L;in>>L;vector<int> bs;int j=0;for(int v=0;v<1<<n;v++)if(PC(v)==r&&L[j++]=='1')bs.push_back(v);assert(j==(int)L.size());B[t]=bs;
  vector<int> rk(1<<n,0);for(int S=0;S<1<<n;S++)for(int v:bs)rk[S]=max(rk[S],PC(v&S));int U=(1<<n)-1;
  auto conn=[&](int S,int base){for(int T=(S-1)&S;T;T=(T-1)&S)if(rk[T|base]+rk[(S&~T)|base]==rk[S|base]+rk[base])return false;return true;};assert(conn(U,0));
  for(int S=1;S<U;S++)if(PC(S)>1&&PC(U&~S)>1&&conn(S,0)&&conn(U&~S,S))FA.push_back({S<<shift,rk[S],t});}
int main(int c,char**a){assert(c==9);n0=atoi(a[1]);int n1=atoi(a[4]);E=n0+n1;W=E+2;assert(E<=18);maxNodes=atol(a[7]);PR=atoi(a[8]);OFF=getenv("NOEXCHANGE");node(0,n0,atoi(a[2]),a[3],0);node(1,n1,atoi(a[5]),a[6],n0);
  for(int g=1;g>=0;g--)for(int x:B[0])for(int y:B[1]){TR.push_back(x|y<<n0);GG.push_back(g);}NC=TR.size();assert(FA.size()<=32);NP=1+2*E+FA.size();
  for(auto&f:FA){vector<signed char> h(NC);for(int c=0;c<NC;c++)h[c]=f.b-PC(TR[c]&f.m);HT.push_back(h);}
  State S;S.on.assign(NC,1);S.why.assign(NC,0);for(int c=0;c<NC;c++){for(size_t F=0;F<FA.size();F++)if(HT[F][c]>1)S.why[c]|=1u<<F;if(!S.why[c])S.on[c]=0;}
  auto add=[&](Row r,bool s){S.R.push_back(r);S.st.push_back(s);};Row g=form(0);add(g,1);auto sub=[&](Row x,const Row&y,int k){for(int i=0;i<W;i++)x[i]-=k*y[i];return x;};for(int e=0;e<2*E;e++)add(sub(form(1+e),g,1),0);{Row o(W,0);o[E+1]=1;add(sub(o,g,2),0);}for(size_t F=0;F<FA.size();F++)add(form(1+2*E+F),1);
  for(size_t F=0;F<FA.size();F++)side[FA[F].node]|=1u<<F;
  // SPLIT H0 H1 EVENT: facets with slack < 2s (-1: none), and the first event that occurs (-1: none).
  // Event (node t, facet K disjoint from a base T): some base with g=1, trace T on t, and height <=1 at the critical facet of the other node.
  if(const char*q=getenv("SPLIT")){int h[2];sscanf(q,"%d %d",h,h+1);int off[3]={0,0,(int)FA.size()};while(FA[off[1]].node==0)off[1]++;for(int t=0;t<2;t++)if(h[t]>=0)h[t]+=off[t];
    auto lin=[&](int F,int k,bool less){Row d=form(1+2*E+F),r(W);for(int i=0;i<W;i++)r[i]=less?k*g[i]-d[i]:d[i]-k*g[i];add(r,less);if(!less)drop(S,F,k,0);};
    for(int F=0;F<(int)FA.size();F++)if(F==h[0]||F==h[1]){lin(F,2,true);CR.push_back(F);}else lin(F,2,false);
    // events in alternating order of the nodes; pattern letters: + (slack < 3s and the event occurs), - (not so), ? (undecided)
    const char*pat=getenv("PATTERN");string pt=pat?pat:"";vector<int> ev;vector<vector<int>> XF;
    for(int i=0;i<8;i++)for(int t=0;t<2;t++){int F=off[t]+i;if(F==h[t])continue;vector<int> X;for(int c=0;c<NC;c++)if(S.on[c]&&GG[c]&&HT[F][c]==FA[F].b&&!(h[1-t]>=0&&HT[h[1-t]][c]>=2)&&!(h[t]>=0&&HT[h[t]][c]>=2))X.push_back(c);if(X.empty())continue;ev.push_back(F);XF.push_back(X);}
    pt.resize(ev.size(),'?');
    {vector<int> tot(NC,0),neg(NC,0);for(size_t k=0;k<ev.size();k++)for(int c:XF[k]){tot[c]++;neg[c]+=pt[k]=='-';}for(int c=0;c<NC;c++)if(tot[c]&&tot[c]==neg[c])S.on[c]=0;}
    for(size_t k=0;k<ev.size();k++){if(pt[k]=='+'){vector<int> X;for(int c:XF[k])if(S.on[c])X.push_back(c);S.occ.push_back(X);lin(ev[k],FA[ev[k]].b,true);}if(pt[k]=='+')CR.push_back(ev[k]);}
    printf("events %zu ",ev.size());}
  int alive=0;for(char z:S.on)alive+=z;fprintf(stderr,"types %d alive %d facets %zu\n",NC,alive,FA.size());
  nt[0]=n0;nt[1]=n1;for(int t=0;t<2;t++){nb[t]=B[t].size();assert(nb[t]<=64);}known.assign((size_t)NC*NC/64+1,0);setup();fprintf(stderr,"setup %.2f\n",chrono::duration<double>(chrono::steady_clock::now()-T0).count());
  // SRANGE a b c d: a/b <= s < c/d
  if(const char*q=getenv("SRANGE")){int r[4];sscanf(q,"%d %d %d %d",r,r+1,r+2,r+3);Row lo(W,0),hi(W,0);lo[E]=r[1];lo[E+1]=-r[0];hi[E]=-r[3];hi[E+1]=r[2];add(lo,0);add(hi,1);}
  nbase=S.R.size();
  // SCRIPT file: the path to an open branch of an unfinished tree. Lines "- C ..." and "- D ..." are derived sets, "0 N ...", "1 N ...",
  // "0 P ..." and "1 P ..." are branches with the child that is taken. The search continues there and prints the subtree.
  if(const char*q=getenv("SCRIPT")){ifstream in(q);assert(in);string l;passes=99;bool ok=true;while(getline(in,l)){if(ok)ok=spread(S);stringstream z(l);char w,k;z>>w>>k;
      if(k=='C'){Cert y;long long i,v;while(z>>i>>v)y.y.push_back({(int)i,v});auto p=price(S,y);vector<int> X;for(int c=0;c<NC;c++)if(p[c]&&S.on[c])X.push_back(c);S.occ.push_back(X);S.cut++;}
      else if(k=='D'){int a,b,t,c;z>>a>>b>>t;vector<int> X;while(z>>c)X.push_back(c);S.occ.push_back(X);}
      else if(k=='N'){int F,f,p;z>>F>>f>>p;Row r=needRow(F,f,p);if(w=='0'){for(int&e:r)e=-e;drop(S,F,f,p);}S.R.push_back(r);S.st.push_back(w=='1');}
      else if(k=='P'){vector<int> X;int c;while(z>>c)X.push_back(c);if(w=='0')S.occ.push_back(X);else for(int o:X)S.on[o]=0;}
      else assert(false);}}
  try{solve(S,0);printf("%s nodes %ld kills %ld hard %ld\n",PR?"DONE":"PROVED",leaves,kills,hard);}catch(Fail&f){printf("%s nodes %ld %s\n",f.k==1?"OPEN":"STOP",leaves,f.s.c_str());}
  fprintf(stderr,"time %.1f clash calls %ld lps %ld probes %ld closed %ld derived %ld pool %zu cuts %ld shut %ld quick %ld\n",chrono::duration<double>(chrono::steady_clock::now()-T0).count(),clashes,lps,probes,pruned,derived,pool.size(),cutUse,cutShut,quick);}


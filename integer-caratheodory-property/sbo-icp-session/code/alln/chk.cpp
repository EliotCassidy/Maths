// Independent checker for the certificates of covt.cpp (shares no code with it). usage: chkD cert  (compile with -DD=5 or 6)
// Points of the D-cube are integers; a simplex is a (D+1)-subset, coded by its colex rank. ord[rank]=0 unknown, 1 unimodular, 2 degenerate, n+3 = class number n of the certificate.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <map>
#include <set>
#include <algorithm>
#include <numeric>
#include <string>
using namespace std; typedef unsigned long long U;
#ifndef D
#define D 6
#endif
const int V=1<<D,Q=D+1; static U C[V+1][Q+1]; static vector<uint16_t> ord; 
#define REQ(x) do{ if(!(x)){ printf("REJECTED line %d: %s\n",__LINE__,#x); exit(1);} }while(0)
static long long dt(vector<vector<long long>> a){ // determinant by integer row reduction with gcd steps
  int n=a.size(); long long s=1; for(int c=0;c<n;c++){ for(;;){int p=-1; for(int i=c;i<n;i++) if(a[i][c]&&(p<0||llabs(a[i][c])<llabs(a[p][c]))) p=i; if(p<0) return 0; if(p!=c){swap(a[p],a[c]); s=-s;} bool z=true; for(int i=c+1;i<n;i++) if(a[i][c]){long long q=a[i][c]/a[c][c]; for(int j=c;j<n;j++) a[i][j]-=q*a[c][j]; if(a[i][c]) z=false;} if(z) break;}} for(int i=0;i<n;i++) s*=a[i][i]; return s;}
static long long simplexdet(const vector<int>&s){ // edge vectors from s[0]
  vector<vector<long long>> a(D,vector<long long>(D)); for(int i=0;i<D;i++) for(int j=0;j<D;j++) a[i][j]=(s[i+1]>>j&1)-(s[0]>>j&1); return dt(a);}
static U rk(vector<int> s){ sort(s.begin(),s.end()); U r=0; for(int i=0;i<Q;i++) r+=C[s[i]][i+1]; return r;}
static vector<int> L(U m){vector<int> o; for(int i=0;i<V;i++) if(m>>i&1) o.push_back(i); return o;}
// signed volumes: vol(s with s[i] replaced by x) / vol(s) are the barycentric coordinates of x
static vector<long long> bary(const vector<int>&s,int x,long long d){ vector<long long> b(Q); for(int i=0;i<Q;i++){vector<int> t=s; t[i]=x; bool dup=false; for(int j=0;j<Q;j++) if(j!=i&&s[j]==x) dup=true; b[i]=dup?0:simplexdet(t); if(d<0) b[i]=-b[i];} return b;}
static int cur; static bool known(const vector<int>&s){ uint16_t o=ord[rk(s)]; REQ(o!=2); return o==1||(o>=3&&o<cur);}
// is cone(S) covered inside W?  least fixpoint computed by rounds on all simplices reachable from S by exchanges (bounded depth rounds)
struct Fix{ U W; map<vector<int>,int> st; map<vector<int>,vector<vector<vector<int>>>> mv; // moves: list of lists of successors that must all be covered
  const vector<vector<vector<int>>>& moves(const vector<int>&s){ auto it=mv.find(s); if(it!=mv.end()) return it->second; vector<vector<vector<int>>> r; long long d=simplexdet(s); REQ(d!=0); for(int x:L(W)){ if(find(s.begin(),s.end(),x)!=s.end()) continue; auto b=bary(s,x,d); long long sum=0; for(auto y:b) sum+=y; REQ(sum==llabs(d)); vector<vector<int>> n; for(int i=0;i<Q;i++) if(b[i]>0){vector<int> t=s; t[i]=x; sort(t.begin(),t.end()); n.push_back(t);} r.push_back(n);} return mv[s]=r; }
  bool go(const vector<int>&s,int dep){ if(known(s)) return true; if(!dep) return false; auto it=st.find(s); if(it!=st.end()){ if(it->second>0&&it->second<=dep) return true; if(it->second<0&&-it->second>=dep) return false;} auto m=moves(s); for(auto&n:m){bool ok=true; for(auto&t:n) if(!known(t)){ok=false;break;} if(ok){st[s]=1; return true;}} if(dep>1) for(auto&n:m){bool ok=true; for(auto&t:n) if(!go(t,dep-1)){ok=false;break;} if(ok){st[s]=dep; return true;}} st[s]=-dep; return false; } };
static void multis(vector<int> h,int g,int from,U m,set<U>&out){ if(!g){for(int x:h) if(x) return; out.insert(m); return;} for(int x:h) if(x<0||x>g) return; for(int v=from;v<V;v++){vector<int> k=h; bool ok=true; for(int j=0;j<D;j++){k[j]-=v>>j&1; if(k[j]<0||k[j]>g-1) ok=false;} if(ok) multis(k,g-1,v,m|1ull<<v,out);} }
static map<vector<int>,vector<U>> mc;
int main(int c,char**v){ for(int i=0;i<=V;i++) for(int j=0;j<=Q;j++) C[i][j]=j==0?1:(i==0?0:C[i-1][j-1]+C[i-1][j]);
  ord.assign(C[V][Q],0); vector<vector<int>> perms; {vector<int> p(D); iota(p.begin(),p.end(),0); do perms.push_back(p); while(next_permutation(p.begin(),p.end()));}
  // 1. determinants of all simplices, once per translation class is not used: plain enumeration
  { vector<int> s(Q); U n1=0,n0=0,n2=0,r=0; for(int i=0;i<Q;i++) s[i]=i; for(;;){ // colex order = rank order
      vector<vector<long long>> a; long long d=simplexdet(s); ord[r]=d==0?2:(llabs(d)==1?1:0); (d==0?n0:llabs(d)==1?n1:n2)++; r++; int i=0; while(i<Q-1&&s[i]+1==s[i+1]){s[i]=i;i++;} if(++s[i]>=V&&i==Q-1) break; } REQ(r==C[V][Q]); printf("simplices: degenerate %llu, unimodular %llu, other %llu\n",n0,n1,n2); fflush(stdout); }
  FILE*f=fopen(v[1],"r"); char T; int d; U m; int nt; int cls=0; long leaves=0,idp=0,hyp=0; vector<U> reps; int lo=c>2?atoi(v[2]):0,parts=c>3?atoi(v[3]):1; 
  while(fscanf(f," %c %d %llu %d",&T,&d,&m,&nt)==4){ REQ(T=='C'); struct N{int t; U W; vector<int> h; vector<pair<U,int>> ch;}; vector<N> t(nt); for(auto&n:t){REQ(fscanf(f,"%d %llu",&n.t,&n.W)==2); if(n.t){n.h.resize(Q); for(int&x:n.h) REQ(fscanf(f,"%d",&x)==1);} int k; REQ(fscanf(f,"%d",&k)==1); n.ch.resize(k); for(auto&q:n.ch) REQ(fscanf(f,"%llu %d",&q.first,&q.second)==2);}
    vector<int> S=L(m); REQ((int)S.size()==Q); REQ(llabs(simplexdet(S))==d&&d>1); cur=cls+3; REQ(cur<65000);
    if(cls%parts==lo){ REQ(t[nt-1].W==m); for(int i=0;i<nt;i++){auto&n=t[i]; REQ((n.W&m)==m); if(n.t==0){ REQ(n.ch.empty()); Fix F; F.W=n.W; bool ok=false; for(int dep=1;dep<=4&&!ok;dep++) ok=F.go(S,dep); REQ(ok); leaves++; continue;}
        for(auto&q:n.ch){REQ(q.second<i); REQ(t[q.second].W==(n.W|q.first)); REQ((q.first&~n.W)!=0);} auto w=L(n.W);
        if(n.t==1){ idp++; int g=n.h[0]; REQ(g>=2); vector<int> h(n.h.begin()+1,n.h.end()); // h in g*conv(W): find a simplex of W
          bool in=false; vector<char> sel(w.size(),0); fill(sel.begin(),sel.begin()+Q,1); do{ vector<int> s; for(size_t j=0;j<w.size();j++) if(sel[j]) s.push_back(w[j]); long long dd=simplexdet(s); if(!dd) continue; // solve by Cramer: replace edge column by h-g*s0
              vector<vector<long long>> a(D,vector<long long>(D)); for(int x=0;x<D;x++) for(int y=0;y<D;y++) a[x][y]=(s[x+1]>>y&1)-(s[0]>>y&1); long long sum=0; bool ok=true; for(int x=0;x<D&&ok;x++){auto b=a; for(int y=0;y<D;y++) b[x][y]=h[y]-g*(s[0]>>y&1); long long e=dt(b); if(dd<0) e=-e; if(e<0) ok=false; sum+=e;} if(ok&&sum<=g*llabs(dd)) in=true; }while(!in&&prev_permutation(sel.begin(),sel.end())); REQ(in);
          if(!mc.count(n.h)){set<U> o; multis(h,g,0,0,o); mc[n.h]=vector<U>(o.begin(),o.end());} for(U e:mc[n.h]){bool ok=false; for(auto&q:n.ch) if((q.first&~(e|n.W))==0) ok=true; REQ(ok);} }
        else { REQ(n.t==2); hyp++; int g=0,mx=0; vector<int> I; for(int j=0;j<D;j++){g=std::gcd(g,abs(n.h[j+1])); mx=max(mx,abs(n.h[j+1])); if(n.h[j+1]) I.push_back(j);} REQ(g==1&&mx>=2); auto val=[&](int x){int s=n.h[0]; for(int j=0;j<D;j++) if(x>>j&1) s+=n.h[j+1]; return s;}; bool p=false,q=false; vector<int> on; for(int x:w){int y=val(x); if(y>0) p=true; if(y<0) q=true; if(!y) on.push_back(x);} REQ(p!=q); REQ(!on.empty());
          // affine rank of the points on the hyperplane in the coordinates I must be |I|-1: some (|I|-1)-minor of edge vectors is nonzero; computed by elimination over a large prime and confirmed as a lower bound
          const long long P=1000003; vector<vector<long long>> b; int rank=0; vector<int> pv; for(size_t k=1;k<on.size();k++){vector<long long> r; for(int j:I) r.push_back((((on[k]>>j&1)-(on[0]>>j&1))+P)%P); for(int i2=0;i2<rank;i2++){long long z=r[pv[i2]]; for(size_t j=0;j<r.size();j++) r[j]=((r[j]-z*b[i2][j])%P+P)%P;} size_t j=0; while(j<r.size()&&!r[j]) j++; if(j<r.size()){long long inv=1,e=P-2,bb=r[j]; while(e){if(e&1) inv=inv*bb%P; bb=bb*bb%P; e>>=1;} for(auto&x:r) x=x*inv%P; b.push_back(r); pv.push_back(j); rank++;}} REQ(rank==(int)I.size()-1);
          for(int x=0;x<V;x++){int y=val(x); if(p?y<0:y>0){bool ok=false; for(auto&z:n.ch) if(z.first==(1ull<<x)) ok=true; REQ(ok);}} } } }
    // mark the orbit
    for(int o=0;o<V;o++) for(auto&p:perms){vector<int> s; for(int x:S){int y=x^o,z=0; for(int j=0;j<D;j++) z|=(y>>j&1)<<p[j]; s.push_back(z);} auto&r=ord[rk(s)]; REQ(r==0||r==cur); r=cur;} cls++; }
  U left=0; for(auto x:ord) left+=x==0; printf("classes %d (part %d of %d checked), leaves %ld, IDP nodes %ld, hyperplane nodes %ld, simplices left without proof %llu\n",cls,lo,parts,leaves,idp,hyp,left); puts(left?"INCOMPLETE":"ACCEPTED"); }

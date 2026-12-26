// Rule 1' and the general two-base Rule 2* in DIRECT SUMS of many components, exact integers.  stdin: K C ; per component: id N I, slack vector (I ints), N rows of I ints.
// A rule with |det|=1 has integral weights (l,q) (units 1/K).  For every component and grid point: feasibility, set of tight coefficient pairs (a,b), and whether one pair (u,v) has two tight functionals with det +-1.
// Joint rule at (l,q): feasible in all components and either such an inner pair somewhere, or tight pairs from two different components with det +-1.  Only a,b<=7 can occur (rank<=7) .
#include <cstdio>
#include <vector>
#include <algorithm>
#include <set>
#include <cstdlib>
#include <cstdint>
using namespace std; typedef uint64_t u64; static int K;
struct C{ int id; vector<char> f1,g1; vector<char> f,in; vector<u64> t; };
static u64 comp[64];
int main(int argc,char**v){ int nc; if(scanf("%d %d",&K,&nc)!=2) return 1; int W=K+1; for(int x=0;x<64;x++) for(int y=0;y<64;y++){ int d=(x>>3)*(y&7)-(x&7)*(y>>3); if(d==1||d==-1) comp[x]|=1ULL<<y; }
  vector<C> L(nc); for(auto&c:L){ int N,I; if(scanf("%d %d %d",&c.id,&N,&I)!=3) return 1; vector<int> s(I); for(int&x:s) if(scanf("%d",&x)!=1) return 1; vector<vector<int>> h(N,vector<int>(I)); for(auto&r:h) for(int&x:r) if(scanf("%d",&x)!=1) return 1;
    c.f1.assign(W,0); c.g1.assign(W,0); c.f.assign(W*W,0); c.in=c.f; c.t.assign(W*W,0);
    for(auto&u:h) for(int l=1;l<K;l++){ bool ok=true,g=false; for(int i=0;i<I&&ok;i++){ if(l*u[i]>s[i]) ok=false; if(u[i]==1&&s[i]==l) g=true; } if(ok){ c.f1[l]=1; c.g1[l]|=g; } }
    for(int a=0;a<N;a++) for(int b=a;b<N;b++){ int mn[64]; fill(mn,mn+64,1<<30); for(int i=0;i<I;i++){ int z=h[a][i]*8+h[b][i]; mn[z]=min(mn[z],s[i]); } vector<int> z; for(int x=1;x<64;x++) if(mn[x]<(1<<30)) z.push_back(x);
      int lm=1<<30; for(int x:z) if(x>>3) lm=min(lm,mn[x]/(x>>3));
      for(int l=1;l<=lm&&l<K;l++){ int qm=K-1-l; for(int x:z){ int r=mn[x]-l*(x>>3); if(x&7) qm=min(qm,r/(x&7)); } 
        for(int q=1;q<=qm;q++){ u64 t=0; for(int x:z) if(l*(x>>3)+q*(x&7)==mn[x]) t|=1ULL<<x; bool in=false; for(int x=1;x<64&&!in;x++) if(t>>x&1&&(comp[x]&t)) in=true;
          u64 ts=0; for(int x=1;x<64;x++) if(t>>x&1) ts|=1ULL<<((x&7)*8+(x>>3)); int i=l*W+q,j=q*W+l; c.f[i]=c.f[j]=1; c.in[i]|=in; c.in[j]|=in; c.t[i]|=t; c.t[j]|=ts; } } } }
  auto eval=[&](const vector<int>&S,int*o){ int g1=0,g2=0; for(int l=1;l<K;l++){ bool f=true,g=false; for(int c:S){ f&=L[c].f1[l]; g|=L[c].g1[l]; } g1+=f&&g; }
    for(int i=0;i<W*W;i++){ bool f=true,g=false; for(int c:S){ if(!L[c].f[i]){ f=false; break; } g|=L[c].in[i]; } if(!f) continue; for(size_t a=0;a<S.size()&&!g;a++) for(size_t b=0;b<a&&!g;b++){ u64 x=L[S[a]].t[i],y=L[S[b]].t[i]; for(int k=1;k<64&&!g;k++) if(x>>k&1&&(comp[k]&y)) g=true; } g2+=g; } o[0]=g1;o[1]=g2; };
  auto pr=[&](const vector<int>&S,int*o){ printf("%d %d :",o[0],o[1]); for(int c:S) printf(" %d",L[c].id); puts(""); };
  int o[2]; for(int c=0;c<nc;c++){ eval({c},o); int a=0; for(char x:L[c].f) a+=x; int g=0; for(int l=1;l<K;l++) if(L[c].f1[l]) g=l; printf("comp %d good1 %d good2 %d feasible2 %d maxl %d\n",L[c].id,o[0],o[1],a,g); }
  // all pairs, then greedy extension from the best ones (only sets without a rule-1' amount)
  vector<pair<int,vector<int>>> B; for(int a=0;a<nc;a++) for(int b=0;b<a;b++){ eval({a,b},o); if(!o[0]) B.push_back({o[1],{a,b}}); } sort(B.begin(),B.end()); printf("pairs without rule 1': %zu\n",B.size()); for(size_t i=0;i<B.size()&&i<8;i++){ eval(B[i].second,o); pr(B[i].second,o); }
  for(int dep=3;dep<=6;dep++){ set<pair<int,vector<int>>> D; for(size_t i=0;i<B.size()&&i<30;i++) for(int c=0;c<nc;c++){ auto S=B[i].second; if(find(S.begin(),S.end(),c)!=S.end()) continue; S.push_back(c); sort(S.begin(),S.end()); eval(S,o); if(!o[0]) D.insert({o[1],S}); } B.assign(D.begin(),D.end()); if(B.empty()) break; for(size_t i=0;i<B.size()&&i<3;i++){ eval(B[i].second,o); pr(B[i].second,o); } } }

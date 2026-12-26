// Rule 1' and Rule 2* (det +-1 pairs) in a direct sum of components, floating point (candidates only).
// input: number of comps; each: nb ng then ng slacks (normalised by k), then nb rows of ng values. Output: rule1 options, rule2 options (listing a few)
#include <cstdio>
#include <vector>
#include <map>
#include <cmath>
#include <algorithm>
using namespace std; typedef double D; const D E=1e-9;
struct Ln{int a,b;D s;}; struct Pg{ vector<Ln> L; };
struct C{ int nb,ng; vector<D> s; vector<vector<int>> h; vector<Pg> P; };
bool in(const Pg&p,D x,D y){ for(auto&l:p.L) if(l.a*x+l.b*y>l.s+E) return false; return true; }
bool inR(const C&c,D x,D y){ for(auto&p:c.P) if(in(p,x,y)) return true; return false; }
int main(int argc,char**v){ int show=argc>1?atoi(v[1]):5; int m; if(scanf("%d",&m)!=1) return 1; vector<C> c(m); for(auto&z:c){ if(scanf("%d %d",&z.nb,&z.ng)!=2) return 1; z.s.resize(z.ng); for(D&x:z.s) if(scanf("%lf",&x)!=1) return 1; z.h.assign(z.nb,vector<int>(z.ng)); for(auto&r:z.h) for(int&x:r) if(scanf("%d",&x)!=1) return 1;
    for(int i=0;i<z.nb;i++) for(int j=0;j<z.nb;j++){ map<pair<int,int>,D> M; bool ok=true; for(int g=0;g<z.ng&&ok;g++){ int a=z.h[i][g],b=z.h[j][g]; if(!a&&!b) continue; if(z.s[g]<1e-12){ ok=false; break; } auto it=M.find({a,b}); if(it==M.end()) M[{a,b}]=z.s[g]; else it->second=min(it->second,z.s[g]); } if(!ok) continue; Pg p; for(auto&t:M) p.L.push_back({t.first.first,t.first.second,t.second});
      // drop dominated normals
      vector<Ln> K; for(size_t x=0;x<p.L.size();x++){ bool dom=false; for(size_t y=0;y<p.L.size()&&!dom;y++) if(x!=y&&p.L[y].a>=p.L[x].a&&p.L[y].b>=p.L[x].b&&p.L[y].s<=p.L[x].s) dom= !(p.L[y].a==p.L[x].a&&p.L[y].b==p.L[x].b); if(!dom) K.push_back(p.L[x]); } p.L=K; z.P.push_back(p);} }
  // rule 1' : amounts
  for(int i=0;i<m;i++){ D best=0; vector<D> am; for(int b=0;b<c[i].nb;b++){ D l=9; for(int g=0;g<c[i].ng;g++) if(c[i].h[b][g]) l=min(l,c[i].s[g]/c[i].h[b][g]); best=max(best,l); for(int g=0;g<c[i].ng;g++) if(c[i].h[b][g]==1&&c[i].s[g]<=l+E&&l>E) am.push_back(l); } sort(am.begin(),am.end()); am.erase(unique(am.begin(),am.end(),[](D a,D b){return fabs(a-b)<1e-9;}),am.end()); printf("comp %d maxlambda %.5f rule1 amounts",i,best); for(D a:am) printf(" %.5f",a); puts(""); }
  long tot=0; auto rep=[&](int i,int j,const Ln&l,const Ln&q,D x,D y){ tot++; if(tot<=show) printf("  rule2 comps %d %d normals (%d,%d;%.5f) (%d,%d;%.5f) at %.5f %.5f\n",i,j,l.a,l.b,l.s,q.a,q.b,q.s,x,y); };
  auto others=[&](int i,int j,D x,D y){ for(int t=0;t<m;t++) if(t!=i&&t!=j&&!inR(c[t],x,y)) return false; return true; };
  for(int i=0;i<m;i++){ map<pair<long,long>,int> seen; for(auto&p:c[i].P) for(size_t a=0;a<p.L.size();a++) for(size_t b=0;b<a;b++){ auto&l=p.L[a],&q=p.L[b]; int d=l.a*q.b-l.b*q.a; if(abs(d)!=1) continue; D x=(l.s*q.b-l.b*q.s)*d,y=(l.a*q.s-l.s*q.a)*d; if(x<E||y<E||x+y>1-E||!in(p,x,y)) continue; if(seen[{lround(x*1e9),lround(y*1e9)}]++) continue; if(others(i,i,x,y)) rep(i,i,l,q,x,y); } }
  // lines per comp
  struct Li{ Ln l; vector<int> p; }; vector<vector<Li>> G(m); for(int i=0;i<m;i++){ map<tuple<int,int,long>,int> id; for(size_t t=0;t<c[i].P.size();t++) for(auto&l:c[i].P[t].L){ auto k=make_tuple(l.a,l.b,lround(l.s*1e10)); auto it=id.find(k); if(it==id.end()){ id[k]=G[i].size(); G[i].push_back({l,{}}); it=id.find(k);} G[i][it->second].p.push_back(t);} }
  for(int i=0;i<m;i++) for(int j=0;j<i;j++) for(auto&A:G[i]) for(auto&B:G[j]){ auto&l=A.l,&q=B.l; int d=l.a*q.b-l.b*q.a; if(abs(d)!=1) continue; D x=(l.s*q.b-l.b*q.s)*d,y=(l.a*q.s-l.s*q.a)*d; if(x<E||y<E||x+y>1-E) continue; bool o=false; for(int t:A.p) if(in(c[i].P[t],x,y)){o=true;break;} if(!o) continue; o=false; for(int t:B.p) if(in(c[j].P[t],x,y)){o=true;break;} if(!o) continue; if(others(i,j,x,y)) rep(i,j,l,q,x,y); }
  printf("RULE2 options %ld\n",tot); }

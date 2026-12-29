// Exhaustive check of the exchange inequality in the abstract model.
// Units between two bases v (empty set) and u (all units): pure A units (cost h),
// pure B units (cost l), k halves of each of two kinds (costs in {0,1}^2 and {0,-1}^2).
// A state toggles any pure units and equally many halves of both kinds.
// Question (2-SAT): can independent sets VA, VB of traces cover all states of the
// region h <= -D, l <= Y, with v and u outside, u having l >= Y+1, h <= -D?
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <map>
#include <algorithm>
#include <cassert>
using namespace std;
typedef unsigned U;
struct Sat{ int n; vector<vector<int>> g; Sat(int n):n(n),g(2*n){}
  void clause(int a,int b){ g[a^1].push_back(b); g[b^1].push_back(a);} // literal 2v true, 2v+1 false
  bool solve(vector<char>&val){ val.assign(2*n,0); vector<int> st;
    auto set=[&](int l){ size_t b=st.size(); if(val[l^1])return false; if(val[l])return true; val[l]=1; st.push_back(l);
      for(size_t i=b;i<st.size();i++) for(int m:g[st[i]]){ if(val[m^1]) return false; if(!val[m]){val[m]=1; st.push_back(m);} } return true;};
    // unit clauses are given as (a or a): handled by trying values
    for(int v=0;v<n;v++){ if(val[2*v]||val[2*v+1])continue; size_t b=st.size();
      auto undo=[&]{ while(st.size()>b){val[st.back()]=0; st.pop_back();} };
      if(!set(2*v+1)){ undo(); if(!set(2*v)) {undo(); return false;} } }
    return true; } };
static void multis(int t,int m,vector<vector<int>>&out){ vector<int> c;
  struct R{ static void go(int t,int m,int s,vector<int>&c,vector<vector<int>>&o){ if((int)c.size()==m){o.push_back(c);return;} for(int i=s;i<t;i++){c.push_back(i);go(t,m,i,c,o);c.pop_back();} } };
  R::go(t,m,0,c,out);}
// Mode "central a b": v has heights (0,0) and g = 0, u has g = 1, f_K >= a, f_L <= b-1.
// One unit (pure A, pure B or a half of either kind) carries g and must be toggled.
// Region: f_K <= a-1, f_L <= b-1.
int main(int c,char**v){ int PA=atoi(v[1]),PB=atoi(v[2]),KM=atoi(v[3]),slack=0,ca=0,cb=0; // Y = D+slack
  if(c==5) slack=atoi(v[4]); else { assert(c==7); ca=atoi(v[5]); cb=atoi(v[6]); }
  long tot=0,sat=0; bool shown=false;
  for(int k=0;k<=KM;k++) for(int na=0;na<=PA;na++) for(int nb=0;nb<=PB;nb++){
    vector<vector<int>> ma,mb,h1,h2; multis(3,na,ma); multis(3,nb,mb); multis(4,k,h1); multis(4,k,h2);
    // states, independent of costs
    struct S{U a,b; int pa,pb,I,J;}; vector<S> st; map<U,int> ia,ib;
    for(int I=0;I<1<<k;I++)for(int J=0;J<1<<k;J++) if(__builtin_popcount(I)==__builtin_popcount(J))
     for(int p=0;p<1<<na;p++)for(int q=0;q<1<<nb;q++){ U h=I|(J<<4); U a=h,b=h; for(int i=0;i<na;i++) a|=(p>>i&1?1u:2u)<<(8+2*i); for(int i=0;i<nb;i++) b|=(q>>i&1?1u:2u)<<(8+2*i);
       st.push_back({a,b,p,q,I,J}); ia.emplace(a,0); ib.emplace(b,0);}
    int n=0; vector<U> ta,tb; for(auto&x:ia){x.second=n++;ta.push_back(x.first);} int n0=n; for(auto&x:ib){x.second=n++;tb.push_back(x.first);}
    vector<pair<int,int>> adj; for(size_t i=0;i<ta.size();i++)for(size_t j=0;j<i;j++) if(__builtin_popcount(ta[i]^ta[j])==2) adj.push_back({(int)i,(int)j});
    for(size_t i=0;i<tb.size();i++)for(size_t j=0;j<i;j++) if(__builtin_popcount(tb[i]^tb[j])==2) adj.push_back({n0+(int)i,n0+(int)j});
    U full=(1<<k)-1;
    for(auto&A:ma)for(auto&B:mb)for(auto&X:h1)for(auto&Z:h2){
      int H=0,L=0; for(int i:A)H+=i-1; for(int i:B)L+=i-1; for(int i:X){H+=i&1;L+=i>>1;} for(int i:Z){H-=i&1;L-=i>>1;}
      int lo=1,hi=-H; if(ca){ if(H<ca||L>cb-1) continue; lo=0; hi=na+nb+2*k-1; }
      for(int D=lo;D<=hi;D++){ int Y=D+slack; if(!ca&&L<Y+1) break; tot++;
        Sat s(n); for(auto&e:adj) s.clause(2*e.first+1,2*e.second+1);
        int iv=-1,iu=-1;
        for(size_t i=0;i<st.size();i++){ auto&q=st[i]; int h=0,l=0; for(int j=0;j<na;j++)if(q.pa>>j&1)h+=A[j]-1; for(int j=0;j<nb;j++)if(q.pb>>j&1)l+=B[j]-1;
          for(int j=0;j<k;j++){ if(q.I>>j&1){h+=X[j]&1;l+=X[j]>>1;} if(q.J>>j&1){h-=Z[j]&1;l-=Z[j]>>1;} }
          if(!q.I&&!q.J&&!q.pa&&!q.pb) iv=i; if(q.I==(int)full&&q.J==(int)full&&q.pa==(1<<na)-1&&q.pb==(1<<nb)-1) iu=i;
          bool in; if(!ca) in=h<=-D&&l<=Y; else { bool gam= D<na? q.pa>>D&1 : D<na+nb? q.pb>>(D-na)&1 : D<na+nb+k? q.I>>(D-na-nb)&1 : q.J>>(D-na-nb-k)&1; in=gam&&h<=ca-1&&l<=cb-1; }
          if(in) s.clause(2*ia[q.a],2*ib[q.b]); }
        for(int i:{iv,iu}){ int a=2*ia[st[i].a]+1,b=2*ib[st[i].b]+1; s.clause(a,a); s.clause(b,b);}
        vector<char> val; if(s.solve(val)){ sat++; if(!shown){shown=true; printf("covered: D=%d pureA(h+1)",D); for(int i:A)printf(" %d",i); printf(" pureB(l+1)"); for(int i:B)printf(" %d",i); printf(" halves1(h+2l)"); for(int i:X)printf(" %d",i); printf(" halves2"); for(int i:Z)printf(" %d",i); puts("");} }
      } } }
  printf("pureA<=%d pureB<=%d halves<=%d ",PA,PB,KM); if(ca) printf("central a=%d b=%d",ca,cb); else printf("slack=%d",slack); printf(": patterns %ld, coverable %ld\n",tot,sat); }

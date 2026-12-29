// Test of the exchange inequality on actual matroid systems (no code shared with model.cpp).
// Side 1: paving A and B with random hyperplanes of any size >= r, rest partition matroids. Same or opposite sides, ground sets may overlap.
// For every K, L and thresholds a,b with (all bases have f_K>=a or f_L>=b) and both kinds present: check f_K+f_L>=a+b-2.
#include <cstdio>
#include <cstdlib>
#include <random>
#include <vector>
#include <set>
#include <algorithm>
using namespace std; typedef unsigned U; mt19937 R;
int rnd(int n){return R()%n;}
vector<U> sub(int n,int r){vector<U>o;for(U m=0;m<(1u<<n);m++)if(__builtin_popcount(m)==r)o.push_back(m);return o;}
vector<U> paving(int n,int r){ // random hyperplanes of size >= r, pairwise meeting in at most r-2 points; large ones first
 vector<U> h; int big=rnd(4), tries=0, cap=1+rnd(20); vector<int> p(n); for(int i=0;i<n;i++)p[i]=i;
 while((int)h.size()<cap && tries++<400){ int z= big>0? r+rnd(max(1,n-r-1)) : r; if(big>0&&tries%20==0)big--; if(z>n-2)z=n-2; if(z<r)z=r; shuffle(p.begin(),p.end(),R); U m=0; for(int i=0;i<z;i++)m|=1u<<p[i];
  bool ok=true; for(U k:h)if(__builtin_popcount(m&k)>r-2){ok=false;break;} if(ok){h.push_back(m); if(z>r&&big>0)big--;} }
 return h;}
struct Part{ vector<U> bl; vector<int> cap; bool ok(U m){for(size_t i=0;i<bl.size();i++)if(__builtin_popcount(m&bl[i])!=cap[i])return false;return true;} };
int main(int c,char**v){ R.seed(atoi(v[1])); long N=atol(v[2]); long hyp=0,nontriv=0,bad=0,tight=0,sys=0,worst=0;
 while(N--){ int ra=3+rnd(3),rb=3+rnd(2),na=2*ra-1+rnd(4),nb=2*rb-1+rnd(4); if(na>10)na=10; if(nb>9)nb=9;
  auto HA=paving(na,ra),HB=paving(nb,rb); set<U> SA(HA.begin(),HA.end()),SB(HB.begin(),HB.end());
  bool opp=rnd(2); int ov=opp?rnd(min(na,nb)+1):0; int n=na+nb-ov; // A on 0..na-1, B on na-ov..n-1
  vector<U> as,bs; for(U m:sub(na,ra)){bool f=false;for(U h:HA)f|=(m&~h)==0;if(!f)as.push_back(m);} for(U m:sub(nb,rb)){bool f=false;for(U h:HB)f|=(m&~h)==0;if(!f)bs.push_back(m<<(na-ov));} if(as.empty()||bs.empty())continue;
  auto part=[&](U ground,U base){ Part P; vector<int> e; for(int i=0;i<n;i++)if(ground>>i&1)e.push_back(i); shuffle(e.begin(),e.end(),R); size_t i=0; while(i<e.size()){ int k=min<int>(e.size()-i,1+rnd(4)); U b=0; while(k--)b|=1u<<e[i++]; P.bl.push_back(b); P.cap.push_back(__builtin_popcount(b&base)); } return P;};
  U EA=(1u<<na)-1, EB=((1u<<nb)-1)<<(na-ov), E=(1u<<n)-1; vector<pair<U,U>> T;
  U a0=as[rnd(as.size())];
  if(!opp){ U b0=bs[rnd(bs.size())]; Part P=part(E,a0|b0); for(U a:as)for(U b:bs)if(P.ok(a|b))T.push_back({a,b}); }
  else { // choose b0 agreeing with a0 on the overlap
    U O=EA&EB; vector<U> cand; for(U b:bs)if((b&O)==(a0&O))cand.push_back(b); if(cand.empty())continue; U b0=cand[rnd(cand.size())]; U base=a0|b0;
    Part P1=part(EB&~EA,base),P2=part(EA&~EB,base); // rest of side 1 lives off A, rest of side 2 off B
    for(U a:as)if(P2.ok(a))for(U b:bs)if((a&O)==(b&O)&&P1.ok(b))T.push_back({a,b}); }
  // random face: fix some elements as in one base
  if(T.empty())continue; auto t=T[rnd(T.size())]; U fix=0; int q=rnd(5); while(q--)fix|=1u<<rnd(n); U w=(t.first|t.second)&fix; vector<pair<U,U>> G; for(auto&p:T)if(((p.first|p.second)&fix)==w)G.push_back(p); sys++;
  for(U K:HA)for(U L0:HB){ U L=L0<<(na-ov); int mn[8]; fill(mn,mn+8,99); int mxs=0,ms=99; for(auto&p:G){int x=ra-1-__builtin_popcount(p.first&K),y=rb-1-__builtin_popcount(p.second&L); mn[x]=min(mn[x],y); ms=min(ms,x+y);}
    for(int a=1;a<ra;a++){ int lo=99,hi=99; for(int x=0;x<a;x++)lo=min(lo,mn[x]); for(int x=a;x<8;x++)hi=min(hi,mn[x]); if(lo==99||hi==99)continue; int b=lo; if(b<1||hi>=b)continue; // largest b: all with f_K<a have f_L>=b
      hyp++; if(a+b-2>min(a,b)) nontriv++; if(ms<a+b-2){bad++; worst=max(worst,(long)(a+b-ms));  if(bad<4)printf("VIOLATION a=%d b=%d min=%d opp=%d\n",a,b,ms,opp);} if(ms==a+b-2)tight++; } } }
 printf("seed %s systems %ld, hypotheses met %ld (nontrivial %ld), equality %ld, violations %ld, worst constant %ld\n",v[1],sys,hyp,nontriv,tight,bad,worst); }

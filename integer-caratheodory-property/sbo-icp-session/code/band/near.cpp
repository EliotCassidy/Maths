// SAMPLING, real systems. Lemma 39: if a base u has g = 0 and f_L(u) <= b-2, and some base has g = 1 and
// f_L <= b-1, then some base w has g = 1, f_L(w) <= b-1 and a trace on A within two exchanges of that of u.
// Also counts how often distance two is needed. No code shared with bound.py.
#include <cstdio>
#include <cstdlib>
#include <random>
#include <set>
#include <vector>
#include <algorithm>
using namespace std; typedef unsigned U; mt19937 R; int rnd(int n){return R()%n;} int pc(U x){return __builtin_popcount(x);}
vector<U> sub(int n,int r){vector<U>o;for(U m=0;m<(1u<<n);m++)if(pc(m)==r)o.push_back(m);return o;}
vector<U> paving(int n,int r){auto s=sub(n,r);shuffle(s.begin(),s.end(),R);vector<U>h;size_t cap=1+rnd(25);
  for(U m:s){bool ok=true;for(U k:h)ok=ok&&pc(m&k)<=r-2;if(ok)h.push_back(m);if(h.size()>=cap)break;}return h;}
int main(int c,char**v){R.seed(atoi(v[1]));long N=atol(v[2]),tests=0,two=0,bad=0,sys=0;
 while(N--){int ra=3+rnd(3),rb=3+rnd(2),na=min(10,2*ra-1+rnd(4)),nb=min(9,2*rb-1+rnd(4));auto HA=paving(na,ra),HB=paving(nb,rb);
  set<U>SA(HA.begin(),HA.end()),SB(HB.begin(),HB.end());bool opp=rnd(2);int ov=opp?rnd(min(na,nb)+1):0,n=na+nb-ov,sh=na-ov;
  U EA=(1u<<na)-1,EB=((1u<<nb)-1)<<sh,O=EA&EB;vector<U>as,bs;for(U m:sub(na,ra))if(!SA.count(m))as.push_back(m);for(U m:sub(nb,rb))if(!SB.count(m))bs.push_back(m<<sh);
  U a0=as[rnd(as.size())];vector<U>cand;for(U b:bs)if((b&O)==(a0&O))cand.push_back(b);if(cand.empty())continue;U base=a0|cand[rnd(cand.size())];
  auto part=[&](U ground){vector<pair<U,int>>P;vector<int>e;for(int i=0;i<n;i++)if(ground>>i&1)e.push_back(i);shuffle(e.begin(),e.end(),R);size_t i=0;while(i<e.size()){int k=min<int>(e.size()-i,1+rnd(5));U b=0;while(k--)b|=1u<<e[i++];P.push_back({b,pc(b&base)});}return P;};
  auto fits=[&](U m,vector<pair<U,int>>&P){for(auto&p:P)if(pc(m&p.first)!=p.second)return false;return true;};
  vector<pair<U,U>>T;
  if(!opp){auto P=part(EA|EB);for(U a:as)for(U b:bs)if(fits(a|b,P))T.push_back({a,b});}
  else{auto P=part(EB&~EA),Q=part(EA&~EB);vector<U>a2,b2;for(U a:as)if(fits(a,Q))a2.push_back(a);for(U b:bs)if(fits(b,P))b2.push_back(b);for(U a:a2)for(U b:b2)if((a&O)==(b&O))T.push_back({a,b});}
  if(T.size()<2)continue;U fix=0;for(int q=rnd(4);q--;)fix|=1u<<rnd(n);auto t=T[rnd(T.size())];vector<pair<U,U>>G;for(auto&p:T)if((((p.first|p.second)^(t.first|t.second))&fix)==0)G.push_back(p);
  sys++;
  for(int rep=0;rep<6;rep++){int g=rnd(n);bool val=rnd(2);U L=HB[rnd(HB.size())]<<sh;int b=2+rnd(rb-1);set<U>W;
   auto f=[&](U y){return rb-1-pc(y&L);};
   for(auto&p:G)if((bool)((p.first|p.second)>>g&1)==val&&f(p.second)<=b-1)W.insert(p.first);
   if(W.empty())continue;
   for(int q=0;q<40;q++){auto&p=G[rnd(G.size())];if((bool)((p.first|p.second)>>g&1)==val||f(p.second)>b-2)continue;int d=99;for(U w:W)d=min(d,pc(w&~p.first));tests++;two+=d==2;if(d>2){bad++;if(bad<4)printf("VIOLATION distance %d\n",d);}}}}
 printf("seed %s: systems %ld, bases tested %ld, distance two needed %ld, violations %ld\n",v[1],sys,tests,two,bad);}

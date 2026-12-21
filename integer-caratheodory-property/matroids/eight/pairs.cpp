// Pairs of SBO matroids (rank R, 8 elements) for which some feasible choice of critical families admits no removable common base.
#include <vector>
#include <set>
#include <algorithm>
#include <cstdio>
#include <cstring>
#include <string>
#include <iostream>
#include <fstream>
#include <sstream>
#include <thread>
#include <mutex>
#include <atomic>
#include <numeric>
#include <unordered_set>
using namespace std; typedef unsigned U; typedef unsigned __int128 M128; typedef unsigned long long L;
#define pc __builtin_popcount
const int n=8;int R=4;vector<U> T;int idx[256];
struct Mt{M128 b;vector<vector<M128>> e;vector<vector<M128>> f;vector<M128> no;vector<M128> t;vector<U> par,ser;M128 all=0;};
M128 rd(const string&s){auto p=s.find(':');return ((M128)stoull(s.substr(0,p),0,16)<<64)|stoull(s.substr(p+1),0,16);}
int main(int c,char**v){if(c>2)R=atoi(v[2]);for(U x=0;x<256;x++)if(pc(x)==R){idx[x]=T.size();T.push_back(x);}int K=T.size();
  M128 inE[8],one=1;for(int e=0;e<8;e++){inE[e]=0;for(int i=0;i<K;i++)if(T[i]>>e&1)inE[e]|=one<<i;}
  vector<Mt> A;ifstream in(v[1]);string line;while(getline(in,line)){stringstream s(line);string a;s>>a;if(a=="M"){A.emplace_back();string q;s>>q;Mt&m=A.back();m.b=0;for(int i=0;i<K;i++)if(q[i]=='1')m.b|=one<<i;
      for(int x=0;x<n;x++)for(int y=x+1;y<n;y++){if(!(m.b&inE[x]&inE[y]))m.par.push_back(1u<<x|1u<<y);if(!(m.b&~inE[x]&~inE[y]))m.ser.push_back(1u<<x|1u<<y);}continue;}
    Mt&m=A.back();int x;s>>x;string q;if(a=="t"){s>>q;m.t.push_back(rd(q));continue;}int k;s>>k;vector<M128> p;while(s>>q)p.push_back(rd(q));if(a=="n")m.no=p;else if(a=="e")m.e.push_back(p);else m.f.push_back(p);}
  int N=A.size();vector<vector<int>> P;vector<int> p(n);iota(p.begin(),p.end(),0);vector<vector<int>> PE;do{vector<int> t(K);for(int i=0;i<K;i++){U y=0;for(int e=0;e<n;e++)if(T[i]>>e&1)y|=1u<<p[e];t[i]=idx[y];}P.push_back(t);PE.push_back(p);}while(next_permutation(p.begin(),p.end()));
  auto ap=[&](const vector<int>&t,M128 x){M128 y=0;while(x){int i=(L)x?__builtin_ctzll((L)x):64+__builtin_ctzll((L)(x>>64));x&=x-1;y|=one<<t[i];}return y;};
  atomic<int> nx(0);mutex mu;auto par=[&](auto f){nx=0;vector<thread> th;for(int t=0;t<8;t++)th.emplace_back([&]{for(;;){int i=nx++;if(i>=N)break;f(N-1-i);}});for(auto&t:th)t.join();};
  vector<vector<int>> aut(N);par([&](int i){for(int q=0;q<(int)P.size();q++)if(ap(P[q],A[i].b)==A[i].b)aut[i].push_back(q);});
  atomic<long> tests(0),skip(0),good(0),raw(0);vector<pair<pair<int,int>,M128>> out;
  auto miss=[](const vector<M128>&x,const vector<M128>&y){for(M128 a:x)for(M128 b:y)if(!(a&b))return true;return false;};
  auto cnt=[](M128 x){return __builtin_popcountll((L)x)+__builtin_popcountll((L)(x>>64));};
  par([&](int j){set<M128> sn;vector<pair<pair<int,int>,M128>> loc;vector<set<M128>> done(j+1);const Mt&J=A[j];long s1=0,g1=0,r1=0,t1=0;
    for(int z=0;z<(int)P.size();z++){auto&t=P[z];M128 y=ap(t,J.b);if(!sn.insert(y).second)continue;
      auto mp=[&](const vector<M128>&x){vector<M128> r;for(M128 q:x)r.push_back(ap(t,q));return r;};
      Mt Q;Q.b=y;Q.no=mp(J.no);Q.t=mp(J.t);Q.e.resize(8);for(int e=0;e<8;e++)Q.e[PE[z][e]]=mp(J.e[e]);for(auto&x:J.f)Q.f.push_back(mp(x));
      for(int i=0;i<=j;i++){const Mt&I=A[i];t1++;M128 B=I.b&y;bool sk=0;
        for(int e=0;e<8&&!sk;e++)if(!(B&inE[e])||!(B&~inE[e]))sk=1;for(M128 q:I.t)if(!(B&q)){sk=1;break;}if(!sk)for(M128 q:Q.t)if(!(B&q)){sk=1;break;}
        if(!sk)for(U q:I.par){int a=__builtin_ctz(q),b=31-__builtin_clz(q);if(!(y&inE[a]&inE[b])){sk=1;break;}}if(!sk)for(U q:I.ser){int a=__builtin_ctz(q),b=31-__builtin_clz(q);if(!(y&~inE[a]&~inE[b])){sk=1;break;}}
        if(sk){s1++;continue;}
        bool bad=0;for(int e=0;e<8&&!bad;e++)bad=miss(I.e[e],Q.e[e]);for(size_t f=0;f<I.f.size()&&!bad;f++)bad=miss(I.f[f],Q.no);for(size_t f=0;f<Q.f.size()&&!bad;f++)bad=miss(Q.f[f],I.no);
        if(!bad){g1++;continue;}r1++;if(done[i].count(y))continue;for(int a:aut[i])done[i].insert(ap(P[a],y));loc.push_back({{i,j},y});}}
    tests+=t1;skip+=s1;good+=g1;raw+=r1;lock_guard<mutex> g(mu);out.insert(out.end(),loc.begin(),loc.end());});
  sort(out.begin(),out.end());printf("# matroids %d labelled pairs %ld, reducible %ld, removable base %ld, remaining %ld, up to symmetry %zu\n",N,tests.load(),skip.load(),good.load(),raw.load(),out.size());
  auto str=[&](M128 x){string s;for(int i=0;i<K;i++)s+=(x>>i&1)?'1':'0';return s;};for(auto&o:out)printf("%s %s\n",str(A[o.first.first].b).c_str(),str(o.second).c_str());}

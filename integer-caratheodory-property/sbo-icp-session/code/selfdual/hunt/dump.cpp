// bad split cells F0*F1 of index 2^c: is every point covered by unimodular simplices on F0,F1 and one pair g0+g1=half-sum? args: file n secs seed
#include "eng.h"
int main(int c,char**a){int n=atoi(a[2]);double secs=atof(a[3]);ifstream f(a[1]);vector<vector<int>>L;string ln;while(getline(f,ln)){vector<int>v;if(n<=5){unsigned u=stoul(ln);for(int S=0;S<1<<n;S++)if(u>>S&1)v.push_back(S);}else{istringstream q(ln);int z;while(q>>z)v.push_back(z);}L.push_back(v);}
 atomic<size_t>nx{0};auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};mutex mu;long cells=0,pts=0,f1=0,fall=0,fQ=0;map<int,long>cc;set<size_t>ty,tf;int shown=0;vector<thread>th;
 for(int w=0;w<4;w++)th.emplace_back([&,w]{Rng R;R.g.seed(atoi(a[4])*100+w);while(el()<secs){size_t k=nx++%L.size();DM D;D.n=n;D.F=L[k];D.build();set<pair<vector<int>,vector<int>>>seen;
  for(int tr=0;tr<60&&el()<secs;tr++){vector<int>B;if(!randbasis(D,R,B))break;Vd p(n,0);{double s=0;Vd l(n+1);for(auto&z:l)s+=z=R.u()+.02;for(int i=0;i<=n;i++)for(int j=0;j<n;j++)if(D.F[B[i]]>>j&1)p[j]+=l[i]/s;}int e=R.i(n);Sx s;if(!s.init(D,B,p))continue;vector<int>F0,F1;if(probe(D,s,p,e,R,&F0,&F1)!=0)continue;sort(F0.begin(),F0.end());sort(F1.begin(),F1.end());if(!seen.insert({F0,F1}).second)continue;
   vector<int>dv;for(int X:F0)dv.push_back(X^F0[0]);for(int X:F1)dv.push_back(X^F1[0]);int cn=n-1-gf2(dv);
   set<int>S(D.F.begin(),D.F.end());set<pair<int,int>>P;auto half=[&](int x,int y,int z,int t,vector<int>&q){for(int i=0;i<n;i++){int v=(x>>i&1)+(y>>i&1)+(z>>i&1)+(t>>i&1);if(v&1)return false;q[i]=v/2;}return true;};
   set<vector<int>>Q;vector<int>q(n);for(size_t i=0;i<F0.size();i++)for(size_t j=i+1;j<F0.size();j++)for(size_t x=0;x<F1.size();x++)for(size_t y=x+1;y<F1.size();y++)if(half(F0[i],F0[j],F1[x],F1[y],q))Q.insert(q);
   for(auto&z:Q){int two=0,one=0;for(int i=0;i<n;i++)two|=(z[i]==2)<<i,one|=(z[i]==1)<<i;for(int s1=one;;s1=(s1-1)&one){int g=two|s1,h=two|(one^s1);if(!(g>>e&1)&&S.count(g)&&S.count(h))if(!(binary_search(F0.begin(),F0.end(),g)&&binary_search(F1.begin(),F1.end(),h)))P.insert({g,h});if(!s1)break;}}
   if(P.empty())continue;
   {lock_guard<mutex>l(mu);cells++;if(cells>4000)return;printf("%d;%d;%d;",n,e,cn);for(int X:F0)printf("%d ",X);printf(";");for(int X:F1)printf("%d ",X);printf(";");for(auto&g:P)printf("%d %d ",g.first,g.second);puts("");}}}});
 for(auto&t:th)t.join();}

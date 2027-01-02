#include "eng.h"
// args: file n secs. each type: points in random basic simplices and in bad cells, every coordinate
int main(int c,char**a){int n=atoi(a[2]);double secs=atof(a[3]);ifstream f(a[1]);vector<U>L;U x;while(f>>x)L.push_back(x);vector<DM>D(L.size());for(size_t k=0;k<L.size();k++){D[k].n=n;for(int S=0;S<1<<n;S++)if(L[k]>>S&1)D[k].F.push_back(S);D[k].build();}
 vector<set<int>>fc(L.size());vector<int>mx(L.size(),0);vector<long>pt(L.size(),0);vector<Vd>arg(L.size());atomic<size_t>nx{0};auto t0=chrono::steady_clock::now();mutex mu;
 vector<thread>th;for(int w=0;w<4;w++)th.emplace_back([&,w]{Rng R;R.g.seed(77+w);while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<secs){size_t k=nx++%L.size();const DM&d=D[k];for(int rep=0;rep<12;rep++){vector<int>B;if(!randbasis(d,R,B))break;Vd p(n,0),q(n+1);double s=0;double pw=R.i(2)?1:4;for(auto&z:q)z=pow(R.u(),pw)+.01,s+=z;
   if(R.i(2)){ // move to the centre region of a bad cell
     for(int i=0;i<=n;i++)for(int j=0;j<n;j++)if(d.F[B[i]]>>j&1)p[j]+=q[i]/s;Sx sx;if(!sx.init(d,B,p))continue;int e=R.i(n);vector<int>f0,f1;int got=-1;for(int t=0;t<8;t++)if(probe(d,sx,p,e,R,&f0,&f1)==0){got=1;break;}if(got<0)continue;vector<int>T=f0;T.insert(T.end(),f1.begin(),f1.end());Vd z(T.size());double Z=0;for(auto&y:z)y=R.u()+.05,Z+=y;
     // rebuild a feasible basis by solving from the old one is awkward: mix p towards the new point through a fresh basis search
     Vd r(n,0);for(size_t i=0;i<T.size();i++)for(int j=0;j<n;j++)if(T[i]>>j&1)r[j]+=z[i]/Z;bool ok=0;for(int t=0;t<300&&!ok;t++)if(randbasis(d,R,B)){Sx y;ok=y.init(d,B,r);}if(!ok)continue;p=r;}
   else for(int i=0;i<=n;i++)for(int j=0;j<n;j++)if(d.F[B[i]]>>j&1)p[j]+=q[i]/s;
   Sx sx;if(!sx.init(d,B,p))continue;int bad=0;set<int>es;for(int e=0;e<n;e++){if(d.S0[e].V.empty()||d.S1[e].V.empty())continue;int t=first(d,sx,p,e,R,40);if(!t)t=first(d,sx,p,e,R,2000);if(!t)bad++,es.insert(e);}lock_guard<mutex>g(mu);pt[k]++;fc[k].insert(es.begin(),es.end());if(bad>mx[k])mx[k]=bad,arg[k]=p;}}});
 for(auto&t:th)t.join();long P=0,mn=1e9,ty=0;int M=0;for(size_t k=0;k<L.size();k++){P+=pt[k];mn=min(mn,pt[k]);M=max(M,mx[k]);if(mx[k])ty++;}printf("n %d types %zu points %ld least per type %ld types with failures %ld most failures at a point %d\n",n,L.size(),P,mn,ty,M);
 for(size_t k=0;k<L.size();k++)if(mx[k]){printf("  %u sets %d failing coordinates",L[k],__builtin_popcount(L[k]));for(int e:fc[k])printf(" %d",e);printf(" most %d at",mx[k]);for(double z:arg[k])printf(" %.4f",z);puts("");}}

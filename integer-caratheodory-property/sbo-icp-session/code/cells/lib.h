#pragma once
#include <bits/stdc++.h>
using namespace std; typedef unsigned U; typedef unsigned __int128 W; typedef long long ll;
static int n,r; static vector<U> R; static vector<int> id; // r-sets
static inline int pcw(W q){return __builtin_popcountll((uint64_t)q)+__builtin_popcountll((uint64_t)(q>>64));}
static inline int ctzw(W q){uint64_t l=(uint64_t)q;return l?__builtin_ctzll(l):64+__builtin_ctzll((uint64_t)(q>>64));}
static void setR(int N,int K,vector<U>&R,vector<int>&id){R.clear();id.assign(1u<<N,-1);for(U s=0;s<(1u<<N);s++)if(__builtin_popcount(s)==K){id[s]=R.size();R.push_back(s);}}
static string hexw(W q){char b[40];sprintf(b,"%llx%016llx",(unsigned long long)(q>>64),(unsigned long long)q);return b;}
static W unhex(const string&s){W q=0;for(char c:s)q=q<<4|(W)(isdigit(c)?c-'0':c-'a'+10);return q;}
struct Cat{int n,r;vector<U>R;vector<int>id;Cat(int N,int K):n(N),r(K){setR(N,K,R,id);}
 bool has(W m,U b)const{return id[b]>=0&&(m>>id[b]&1);}
 bool isM(W m)const{vector<U>B;for(size_t i=0;i<R.size();i++)if(m>>i&1)B.push_back(R[i]);if(B.empty())return 0;for(U a:B)for(U b:B)for(U p=a&~b;p;p&=p-1){bool g=0;for(U q=b&~a;q&&!g;q&=q-1)g=has(m,a^(p&-p)^(q&-q));if(!g)return 0;}return 1;}
 bool sbo(W m)const{vector<U>B;for(size_t i=0;i<R.size();i++)if(m>>i&1)B.push_back(R[i]);for(U a:B)for(U b:B)if(a<b){U p=a&~b,q=b&~a;int k=__builtin_popcount(p);if(k<2)continue;int P[8],Q[8],c=0,d=0;for(int i=0;i<n;i++){if(p>>i&1)P[c++]=i;if(q>>i&1)Q[d++]=i;}bool ok=0;do{bool g=1;for(U s=1;s+1<(1u<<k)&&g;s++){U z=a;for(int i=0;i<k;i++)if(s>>i&1)z^=1u<<P[i]|1u<<Q[i];g=has(m,z);}if(g){ok=1;break;}}while(next_permutation(Q,Q+k));if(!ok)return 0;}return 1;}
 W perm(W m,const int*p)const{W o=0;while(m){int i=ctzw(m);m&=m-1;U t=0;for(U s=R[i];s;s&=s-1)t|=1u<<p[__builtin_ctz(s)];o|=(W)1<<id[t];}return o;}
 // canonical form: refine colours then minimise
 W canon(W m)const{vector<uint64_t>c(n,1);for(int it=0;it<3;it++){vector<uint64_t>d(n,0);for(W q=m;q;q&=q-1){U b=R[ctzw(q)];uint64_t h=0;for(U s=b;s;s&=s-1)h+=c[__builtin_ctz(s)]*c[__builtin_ctz(s)]*0x9E3779B97F4A7C15ULL^(c[__builtin_ctz(s)]>>7);h^=h>>31;h*=0xBF58476D1CE4E5B9ULL;h^=h>>29;for(int e=0;e<n;e++)d[e]+=(b>>e&1)?h*3:h*7+1;}for(int e=0;e<n;e++)c[e]=d[e]*0x94D049BB133111EBULL+c[e]*5;}
  // pair invariants to separate parallel classes are inside the base hash already
  vector<int>o(n);iota(o.begin(),o.end(),0);sort(o.begin(),o.end(),[&](int a,int b){return c[a]<c[b];});vector<pair<int,int>>cl;for(int i=0;i<n;){int j=i;while(j<n&&c[o[j]]==c[o[i]])j++;cl.push_back({i,j});sort(o.begin()+i,o.begin()+j);i=j;}
  W best=~(W)0;int p[16];while(1){for(int i=0;i<n;i++)p[o[i]]=i;W z=perm(m,p);if(z<best)best=z;int k=cl.size()-1;while(k>=0&&!next_permutation(o.begin()+cl[k].first,o.begin()+cl[k].second))k--;if(k<0)break;}return best;}
};
// unrooted binary trees as split lists (sides missing the last element, size>=2)
static vector<vector<U>> trees;
static void gentrees(){trees.clear();vector<vector<U>>T={{1u}};for(int k=1;k<n-1;k++){vector<vector<U>>Z;for(auto&F:T)for(U s:F){vector<U>q;for(U t:F)q.push_back((t&s)==s&&t!=s?t|1u<<k:t);q.push_back(1u<<k);q.push_back(s|1u<<k);Z.push_back(q);}T.swap(Z);}for(auto&F:T){vector<U>q;for(U s:F)if((s&(s-1))&&s!=(1u<<(n-1))-1)q.push_back(s);trees.push_back(q);}}

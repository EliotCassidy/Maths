// Conjecture S, exact in integers. mode cells: rank r matroids on 2r elements, all pairings; good set G in {0,1}^r; all cells of p in conv(G).
// Reads lines "goodmask(2^r bits hex)" and for each enumerates cells of the arrangement sum_{A}p - sum_{B}p in Z inside [0,1]^r, tests p in conv(G) by LP-free method: cell representative given in file.
// usage: S4 r goodfile pointfile ; pointfile lines: D p1..pr (integers/D). membership in conv(G) decided by exact rational simplex on small system (fraction via __int128).
#include <bits/stdc++.h>
using namespace std;typedef unsigned U;typedef long long ll;typedef __int128 I;
int r,n;
struct Fr{I a,b;};static I g(I a,I b){if(a<0)a=-a;if(b<0)b=-b;while(b){I t=a%b;a=b;b=t;}return a;}
static Fr mk(I a,I b){if(b<0){a=-a;b=-b;}I d=g(a,b);if(d>1){a/=d;b/=d;}return{a,b};}static Fr operator-(Fr x,Fr y){return mk(x.a*y.b-y.a*x.b,x.b*y.b);}static Fr operator*(Fr x,Fr y){return mk(x.a*y.a,x.b*y.b);}static Fr operator/(Fr x,Fr y){return mk(x.a*y.b,x.b*y.a);}
// phase-one simplex (Bland): exists w>=0 with sum w_t (1,t)=(1,p)
bool inhull(const vector<int>&G,const vector<ll>&p,ll D){int m=r+1,k=G.size();vector<vector<Fr>>A(m+1,vector<Fr>(k+1,{0,1}));for(int j=0;j<k;j++){A[0][j]={1,1};for(int i=0;i<r;i++)A[i+1][j]={G[j]>>i&1,1};}A[0][k]={1,1};for(int i=0;i<r;i++)A[i+1][k]=mk(p[i],D);
 for(int j=0;j<=k;j++){Fr s{0,1};for(int i=0;i<m;i++)s=s-(Fr{-A[i][j].a,A[i][j].b});A[m][j]=s;}vector<int>bs(m,-1);
 while(1){int c=-1;for(int j=0;j<k;j++)if(A[m][j].a>0){c=j;break;}if(c<0)break;int q=-1;Fr best{0,1};for(int i=0;i<m;i++)if(A[i][c].a>0){Fr t=A[i][k]/A[i][c];if(q<0||(t-best).a<0||((t-best).a==0&&bs[i]<bs[q])){q=i;best=t;}}if(q<0)break;Fr d=A[q][c];for(auto&t:A[q])t=t/d;for(int i=0;i<=m;i++)if(i!=q&&A[i][c].a){Fr f=A[i][c];for(int j=0;j<=k;j++)A[i][j]=A[i][j]-f*A[q][j];}bs[q]=c;}
 return A[m][k].a==0;}
typedef bitset<128> B;struct Hs{size_t operator()(const B&b)const{return hash<B>()(b);}};
void mx(vector<B>&v){vector<pair<int,int>>o;for(size_t i=0;i<v.size();i++)o.push_back({-(int)v[i].count(),(int)i});sort(o.begin(),o.end());vector<B>q;for(auto&p:o){B a=v[p.second];bool d=0;for(auto&b:q)if((a&~b).none()){d=1;break;}if(!d)q.push_back(a);}v.swap(q);}
size_t peak=0;
// one laminar family on the 2r elements (binary tree over subsets, last element at the root)
int solve(const vector<int>&bad,const vector<ll>&p,ll D,size_t cap){U N=1u<<n;vector<ll>x(n);for(int i=0;i<r;i++){x[i]=p[i];x[i+r]=D-p[i];}vector<U>bs;for(int t:bad){U s=0;for(int i=0;i<r;i++)s|=1u<<(t>>i&1?i:i+r);bs.push_back(s);}B full;for(size_t i=0;i<bad.size();i++)full[i]=1;if(full.none())return 1;
 vector<B>kill(N);for(U S=1;S<N;S++){ll y=0;for(int i=0;i<n;i++)if(S>>i&1)y+=x[i];ll lo=y/D,hi=(y+D-1)/D;for(size_t i=0;i<bs.size();i++){int z=__builtin_popcount(bs[i]&S);if(z<lo||z>hi)kill[S][i]=1;}}
 vector<vector<B>>F(N);bool capd=0;for(U S=1;S<N/2;S++){if(!(S&(S-1))){F[S]={kill[S]};continue;}vector<B>v;U lo=S&-S;for(U A=(S-1)&S;A;A=(A-1)&S)if(A&lo){for(auto&a:F[A])for(auto&b:F[S^A])v.push_back(a|b|kill[S]);if(v.size()>20000)mx(v);}mx(v);if(cap&&v.size()>cap){v.resize(cap);capd=1;}peak=max(peak,v.size());for(auto&a:v)if((a|kill[N/2])==full)return 1;F[S].swap(v);}
 return capd?-1:0;}
#ifndef LIB
int main(int c,char**v){r=atoi(v[1]);n=2*r;vector<pair<ll,vector<ll>>>P;{ifstream f(v[3]);ll D;while(f>>D){vector<ll>p(r);for(auto&t:p)f>>t;P.push_back({D,p});}}ifstream f(v[2]);string h;long inst=0,in=0,fail=0,nf=0;while(f>>h){unsigned long long g=stoull(h,0,16);vector<int>G,bad;for(int t=0;t<(1<<r);t++)(g>>t&1?G:bad).push_back(t);if(G.empty())continue;inst++;bool any=0;for(auto&q:P){if(!inhull(G,q.second,q.first))continue;in++;if(solve(bad,q.second,q.first,0)!=1){fail++;if(!any&&nf<20){printf("FAIL good %s D %lld p",h.c_str(),q.first);for(ll t:q.second)printf(" %lld",t);puts("");}any=1;}}nf+=any;}printf("r %d good sets %ld (point,set) tests %ld failures %ld in %ld good sets; points %zu\n",r,inst,in,fail,nf,P.size());}
#endif

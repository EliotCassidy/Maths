// all delta-matroids on n<=5 elements up to permutations and reflections of coordinates; prints those of full dimension with decomposition in degree 2
#include <bits/stdc++.h>
using namespace std;typedef unsigned U;
bool delta(U f,int n){int N=1<<n;for(int X=0;X<N;X++)if(f>>X&1)for(int Y=0;Y<N;Y++)if(f>>Y&1){int D=X^Y;for(int x=0;x<n;x++)if(D>>x&1){bool ok=f>>(X^1<<x)&1;for(int y=0;y<n&&!ok;y++)if(y!=x&&(D>>y&1))ok=f>>(X^1<<x^1<<y)&1;if(!ok)return 0;}}return 1;}
vector<vector<int>> group(int n){vector<vector<int>>G;vector<int>p(n);iota(p.begin(),p.end(),0);do for(int r=0;r<1<<n;r++){vector<int>m(1<<n);for(int S=0;S<1<<n;S++){int T=0;for(int i=0;i<n;i++)if(S>>i&1)T|=1<<p[i];m[S]=T^r;}G.push_back(m);}while(next_permutation(p.begin(),p.end()));return G;}
U canon(U f,const vector<vector<int>>&G,int n){U b=~0u;for(auto&m:G){U g=0;for(U t=f;t;t&=t-1)g|=1u<<m[__builtin_ctz(t)];b=min(b,g);}return b;}
int rk(U f,int n){ // affine rank over GF(3): equals the real rank, as minors are 0 or powers of two
 vector<vector<int>>A;int z=__builtin_ctz(f);for(U t=f&(f-1);t;t&=t-1){int s=__builtin_ctz(t);vector<int>v(n);for(int i=0;i<n;i++)v[i]=((s>>i&1)-(z>>i&1)+3)%3;A.push_back(v);}int r=0;for(int c=0;c<n;c++){int q=-1;for(int i=r;i<(int)A.size();i++)if(A[i][c]){q=i;break;}if(q<0)continue;swap(A[q],A[r]);for(int i=r+1;i<(int)A.size();i++)if(A[i][c]){int k=A[i][c]*A[r][c]%3;for(int j=0;j<n;j++)A[i][j]=(A[i][j]+(3-k)*A[r][j])%3;}r++;}return r;}
bool idp2(U f,int n){vector<array<int,8>>s;int T=1;for(int i=0;i<n;i++)T*=3;vector<char>h(T,0);auto en=[&](int S){int c=0;for(int i=n-1;i>=0;i--)c=3*c+(S>>i&1);return c;};for(int a=0;a<1<<n;a++)if(f>>a&1)for(int b=a;b<1<<n;b++)if(f>>b&1)h[en(a)+en(b)]=1;
 vector<array<int,6>>nor;for(int c=0;c<T;c++){array<int,6>v;int t=c;for(int i=0;i<n;i++)v[i]=t%3-1,t/=3;int m=-99;for(int S=0;S<1<<n;S++)if(f>>S&1){int q=0;for(int i=0;i<n;i++)if(S>>i&1)q+=v[i];m=max(m,q);}v[5]=m;nor.push_back(v);}
 for(int c=0;c<T;c++)if(!h[c]){int x[5],t=c;for(int i=0;i<n;i++)x[i]=t%3,t/=3;bool in=1;for(auto&v:nor){int q=0;for(int i=0;i<n;i++)q+=v[i]*x[i];if(q>2*v[5]){in=0;break;}}if(in)return 0;}return 1;}
int main(){auto G4=group(4),G5=group(5);vector<U>L;for(U f=1;f<65536;f++)if(delta(f,4))L.push_back(f);set<U>R;for(U f:L)R.insert(canon(f,G4,4));
 auto out=[&](const set<U>&S,int n){int full=0,ok=0;ofstream o("t"+to_string(n)+".txt");for(U f:S)if(rk(f,n)==n){full++;if(idp2(f,n)){ok++;o<<f<<"\n";}}printf("n %d types %zu full dimension %d decomposable in degree two %d\n",n,S.size(),full,ok);};
 printf("labelled on 4: %zu\n",L.size());out(R,4);set<U>S;unordered_set<U>seen;vector<U>c;for(U a:R){for(U b:L){U f=a|b<<16;if(__builtin_popcount(b)<=__builtin_popcount(a)&&delta(f,5))c.push_back(f);}}
 printf("candidates %zu\n",c.size());fflush(stdout);vector<set<U>>P(4);vector<thread>th;for(int t=0;t<4;t++)th.emplace_back([&,t]{for(size_t i=t;i<c.size();i+=4)P[t].insert(canon(c[i],G5,5));});for(auto&x:th)x.join();for(auto&p:P)S.insert(p.begin(),p.end());out(S,5);}

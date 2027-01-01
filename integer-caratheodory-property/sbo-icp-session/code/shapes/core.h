#include <cassert>
#include <bits/stdc++.h>
using namespace std;
typedef array<int,4> V; // (d;u1,u2,u3), u4=-u1-u2-u3
static V operator+(V a,V b){for(int i=0;i<4;i++)a[i]+=b[i];return a;}
static V operator*(int n,V a){for(int&x:a)x*=n;return a;}
static int f7(int s,const V&v){return (s&1?v[1]:0)+(s&2?v[2]:0)+(s&4?v[3]:0);}
static int cls(V v){return (v[0]&1)|(v[1]&1)<<1|(v[2]&1)<<2|(v[3]&1)<<3;}
static int fdiv(int a,int b){return a>=0?a/b:-((-a+b-1)/b);}
// classes, as a 16-bit mask, of the integral points of the smallest region containing the points p, in the degrees of p.
// pos: a slack that is constant on p must be at least one.  Slopes outside the range used give weaker bounds.
static int met(const vector<V>&p,bool pos){
 int lo=INT_MAX,hi=INT_MIN;for(auto&v:p){lo=min(lo,v[0]);hi=max(hi,v[0]);}int L=hi-lo;
 static thread_local vector<array<int,15>> B;B.assign(L+1,{});
 for(int s=1;s<8;s++)for(int sg=0;sg<2;sg++){ // lower bound of sg*f at each degree: max over integral slopes
  vector<int> mn(L+1,INT_MAX),mx(L+1,INT_MIN);for(auto&v:p){int x=f7(s,v);if(sg)x=-x;mn[v[0]-lo]=min(mn[v[0]-lo],x);mx[v[0]-lo]=max(mx[v[0]-lo],x);}
  int R=0;{int a=INT_MAX,b=INT_MIN;for(int x:mn)if(x!=INT_MAX){a=min(a,x);b=max(b,x);}R=b-a;}
  for(int d=0;d<=L;d++)B[d][s+7*sg]=INT_MIN;
  for(int l=-R-1;l<=R+1;l++){int m=INT_MAX,M=INT_MIN;for(int d=0;d<=L;d++)if(mn[d]!=INT_MAX){m=min(m,mn[d]+l*d);M=max(M,mx[d]+l*d);}if(pos&&m==M)m--;for(int d=0;d<=L;d++)B[d][s+7*sg]=max(B[d][s+7*sg],m-l*d);}
 }
 int r=0;for(int d=0;d<=L;d++){auto&b=B[d];int D=(d+lo)&1;
  for(int x=b[1];x<=-b[8];x++)for(int y=max(b[2],b[3]-x);y<=min(-b[9],-b[10]-x);y++){int z0=max({b[4],b[5]-x,b[6]-y,b[7]-x-y}),z1=min({-b[11],-b[12]-x,-b[13]-y,-b[14]-x-y});
   if(z0<=z1){r|=1<<(D|(x&1)<<1|(y&1)<<2|(z0&1)<<3);if(z1>z0)r|=1<<(D|(x&1)<<1|(y&1)<<2|(~z0&1)<<3);}}}
 return r;}
static vector<V> zono(const vector<V>&e){vector<V> p{V{}};for(V v:e){int n=p.size();for(int i=0;i<n;i++)p.push_back(p[i]+v);}return p;}
static int missz(const vector<V>&e){return 0xffff&~met(zono(e),false);}
static int shiftm(int m,int c){int r=0;for(int i=0;i<16;i++)if(m>>i&1)r|=1<<(i^c);return r;}
static long det4(const vector<V>&e){long a[4][4];for(int i=0;i<4;i++)for(int j=0;j<4;j++)a[i][j]=e[i][j];auto m3=[&](int r0,int r1,int r2,int c0,int c1,int c2){return a[r0][c0]*(a[r1][c1]*a[r2][c2]-a[r1][c2]*a[r2][c1])-a[r0][c1]*(a[r1][c0]*a[r2][c2]-a[r1][c2]*a[r2][c0])+a[r0][c2]*(a[r1][c0]*a[r2][c1]-a[r1][c1]*a[r2][c0]);};
 return a[0][0]*m3(1,2,3,1,2,3)-a[0][1]*m3(1,2,3,0,2,3)+a[0][2]*m3(1,2,3,0,1,3)-a[0][3]*m3(1,2,3,0,1,2);}
static vector<array<V,3>> syms(){vector<array<V,3>> r;array<int,4> p{0,1,2,3};do for(int s:{1,-1}){array<V,3> m;for(int i=0;i<3;i++){V c{};if(p[i]<3)c[p[i]+1]=s;else c=V{0,-s,-s,-s};m[i]=c;}r.push_back(m);}while(next_permutation(p.begin(),p.end()));return r;}
static V app(const array<V,3>&m,V v){V r{v[0],0,0,0};for(int i=0;i<3;i++)r[i+1]=m[i][1]*v[1]+m[i][2]*v[2]+m[i][3]*v[3];return r;}
static V orient(V v){if(v[0]<0)return -1*v;if(v[0]==0){for(int i=1;i<4;i++)if(v[i]){if(v[i]<0)return -1*v;break;}}return v;}
static vector<V> canon(const vector<V>&e){static auto S=syms();int D=0;for(V v:e)D=max(D,v[0]);vector<V> best;
 for(auto&m:S)for(size_t k=0;k<e.size();k++){if(e[k][0]!=D)continue;V q=app(m,e[k]);int n[3];for(int i=0;i<3;i++)n[i]=D?fdiv(q[i+1],D):0;
  vector<V> t;for(V v:e){V w=app(m,v);for(int i=0;i<3;i++)w[i+1]-=n[i]*w[0];t.push_back(orient(w));}sort(t.begin(),t.end());if(best.empty()||t<best)best=t;}
 return best;}
static int ent(const vector<V>&e){int r=0;for(V v:e)for(int s=1;s<8;s++)r=max(r,abs(f7(s,v)));return r;}
static int rk(vector<V> a){int r=0;for(int c=0;c<4&&r<(int)a.size();c++){int p=-1;for(int i=r;i<(int)a.size();i++)if(a[i][c]){p=i;break;}if(p<0)continue;swap(a[p],a[r]);for(int i=r+1;i<(int)a.size();i++)if(a[i][c]){int u=a[i][c],w=a[r][c],g=0;for(int j=0;j<4;j++){a[i][j]=a[i][j]*w-a[r][j]*u;g=__gcd(g,abs(a[i][j]));}if(g>1)for(int&x:a[i])x/=g;}r++;}return r;}
static V sub(const vector<V>&e,int J){V s{};for(size_t i=0;i<e.size();i++)if(J>>i&1)s=s+e[i];return s;}
static int bar(vector<V> e){int n=e.size();for(;;){int J=0;for(int K=1;K<1<<n;K++)if(!cls(sub(e,K))){J=K;break;}if(!J)break;V s=sub(e,J);for(int&x:s)x/=2;e[__builtin_ctz(J)]=s;}int b=0;for(int K=0;K<1<<n;K++)b|=1<<cls(sub(e,K));return b;}
static int miss3(const vector<V>&e){int b=bar(e)&~(1<<cls(sub(e,(1<<e.size())-1)));return b&~met(zono(e),true);}

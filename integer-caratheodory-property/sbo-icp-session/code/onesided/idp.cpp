// Conjecture M of onesided_REPORT, tested through IDP in degree 2 (3).
// args: seed seconds t [K=2] [naive=0]; naive=1 allows only U_{k,t+1} on the other side, naive=0 all matroids on t+1 elements.
// Test: M1 = N1 (+)_2 N2 at e, M2 = partition with t crossing blocks; is IDP (deg 2,3) of glue implied by IDP of the pieces
// arbitrary random linear matroids, SBO or not
#include <bits/stdc++.h>
using namespace std; typedef unsigned U; typedef unsigned long long L; mt19937 R;
struct M{int n,r;vector<U>b;};
M rnd(int n,int r,int q){ // linear over GF(q), element n-1 = e
  while(1){vector<vector<int>>v(n,vector<int>(r));for(auto&x:v)for(auto&y:x)y=(R()%3==0)?0:R()%q;
  M m{n,r,{}};
  for(U s=0;s<(1u<<n);s++)if(__builtin_popcount(s)==r){vector<vector<int>>a;for(int i=0;i<n;i++)if(s>>i&1)a.push_back(v[i]);
    bool ok=true;for(int c=0;c<r&&ok;c++){int p=c;while(p<r&&!a[p][c])p++;if(p==r){ok=false;break;}swap(a[p],a[c]);
      for(int i=c+1;i<r;i++){int f=a[i][c],g=a[c][c];if(f)for(int j=c;j<r;j++)a[i][j]=((a[i][j]*g-a[c][j]*f)%q+q)%q;}}
    if(ok)m.b.push_back(s);}
  int e=0;for(U s:m.b)e+=s>>(n-1)&1;
  U un=0,in=~0u;for(U s:m.b)un|=s,in&=s; if(m.b.empty()||e==0||e==(int)m.b.size()||un!=(1u<<n)-1||(in&((1u<<n)-1)))continue;
  return m;}}
M uni(int k,int n){M m{n,k,{}};for(U s=0;s<(1u<<n);s++)if(__builtin_popcount(s)==k)m.b.push_back(s);return m;}
M sum2(const M&a,const M&b){int x=a.n-1,y=b.n-1;M m{x+y,a.r+b.r-1,{}};U X=(1u<<x)-1,Y=(1u<<y)-1;
  for(U s:a.b)for(U t:b.b)if((s>>x&1)!=(t>>y&1))m.b.push_back((s&X)|((t&Y)<<x));return m;}
vector<M> allm(int k,int n){vector<U>S;for(U s=0;s<(1u<<n);s++)if(__builtin_popcount(s)==k)S.push_back(s);vector<M>o;
  for(U f=1;f<(1u<<S.size());f++){vector<U>b;for(size_t i=0;i<S.size();i++)if(f>>i&1)b.push_back(S[i]);
   int ec=0;for(U x:b)ec+=x>>(n-1)&1;if(!ec||ec==(int)b.size())continue;bool ok=true;set<U>T(b.begin(),b.end());
   for(U x:b){for(U y:b){for(int i=0;i<n&&ok;i++)if((x&~y)>>i&1){bool g=false;for(int j=0;j<n;j++)if((y&~x)>>j&1&&T.count(x^(1u<<i)^(1u<<j)))g=true;ok=g;}if(!ok)break;}if(!ok)break;}
   if(ok)o.push_back(M{n,k,b});}return o;}
static L sp(U s){L r=0;while(s){int i=__builtin_ctz(s);s&=s-1;r|=1ull<<(2*i);}return r;}
// returns first degree (2..K) failing IDP or 0; bl = blocks
int idp(const M&m,const vector<U>&bl,int K,int*ncb=0){
  vector<L>all,cb;for(U s:m.b){all.push_back(sp(s));bool ok=true;for(U b:bl)if(__builtin_popcount(s&b)!=1){ok=false;break;}if(ok)cb.push_back(sp(s));}
  if(ncb)*ncb=cb.size(); if(cb.empty())return -1;
  vector<L>A=all,C=cb;vector<L>Bl;for(U b:bl)Bl.push_back(3*sp(b));
  for(int k=2;k<=K;k++){auto step=[&](vector<L>&X,const vector<L>&Y,bool f){vector<L>Z;Z.reserve(X.size()*Y.size());for(L x:X)for(L y:Y){L z=x+y;
      if(f){bool ok=true;for(L b:Bl){L t=z&b;int c=__builtin_popcountll(t&0x5555555555555555ull)+2*__builtin_popcountll(t&0xAAAAAAAAAAAAAAAAull);if(c>k){ok=false;break;}}if(!ok)continue;}
      Z.push_back(z);}sort(Z.begin(),Z.end());Z.erase(unique(Z.begin(),Z.end()),Z.end());X.swap(Z);};
    step(A,all,true);step(C,cb,false);
    size_t cnt=0;for(L z:A){bool ok=true;for(L b:Bl){L t=z&b;int c=__builtin_popcountll(t&0x5555555555555555ull)+2*__builtin_popcountll(t&0xAAAAAAAAAAAAAAAAull);if(c!=k){ok=false;break;}}cnt+=ok;}
    if(cnt!=C.size())return k;}
  return 0;}
int main(int c,char**v){int seed=atoi(v[1]); bool NAIVE=c>5&&atoi(v[5]); int best=99;double lim=atof(v[2]);int t=atoi(v[3]);int K=c>4?atoi(v[4]):2;R.seed(seed);auto t0=time(0);
  int qs[]={2,3,5,7};long N=0,gf=0,pf=0,bad=0,pfok=0;
  while(time(0)-t0<lim){int k=1+R()%t; // number of f present at low level
    // side: level i (e in base of N1) : k of the f's present => served in E1: t-k ; inner blocks a = r1-1-(t-k)
    int a=R()%3,b=R()%3;int r1=a+1+t-k,r2=b+k; // side2: e in N2 base <-> level i+1: served in E2: k-1, inner b, r2-1=b+k-1
    vector<int>s1,s2;auto part=[&](int m,int cr,int mx){vector<int>z(m+cr,1);for(int i=0;i<m;i++)z[i]=2;int ex=R()%mx;while(ex--)if(z.size())z[R()%z.size()]++;return z;};
    s1=part(a,t,3);s2=part(b,t,3);int n1=1+accumulate(s1.begin(),s1.end(),0),n2=1+accumulate(s2.begin(),s2.end(),0);
    if(n1+n2-2>13||r1<1||r2<1||r1>=n1||r2>=n2)continue;
    int q1=qs[R()%4],q2=qs[R()%4];M A=rnd(n1,r1,q1),B=rnd(n2,r2,q2);
    auto blocks=[&](vector<int>&s,int off){vector<U>z;for(int x:s){z.push_back(((1u<<x)-1)<<off);off+=x;}return z;};
    auto b1=blocks(s1,0),b2=blocks(s2,n1-1);vector<U>g;for(int i=0;i<a;i++)g.push_back(b1[i]);for(int i=0;i<b;i++)g.push_back(b2[i]);for(int i=0;i<t;i++)g.push_back(b1[a+i]|b2[b+i]);
    M G=sum2(A,B);int nc;int fg=idp(G,g,K,&nc);if(fg<0)continue;N++;
    int f1=0,f2=0; if(NAIVE){
    M P1=sum2(A,uni(k,t+1));auto h1=b1;for(int i=0;i<t;i++)h1[a+i]|=1u<<(n1-1+i);
    M P2=sum2(B,uni(t+1-k,t+1));auto h2=blocks(s2,0);for(int i=0;i<t;i++)h2[b+i]|=1u<<(n2-1+i);
    f1=idp(P1,h1,K); f2=idp(P2,h2,K);
    } else {
    static map<pair<int,int>,vector<M>> cache;auto get=[&](int kk){auto key=make_pair(kk,t);if(!cache.count(key))cache[key]=allm(kk,t+1);return cache[key];};
    if(fg>0){auto h1=b1;for(int i=0;i<t;i++)h1[a+i]|=1u<<(n1-1+i);auto h2=blocks(s2,0);for(int i=0;i<t;i++)h2[b+i]|=1u<<(n2-1+i);
      for(auto&N:get(k)){f1=idp(sum2(A,N),h1,K);if(f1>0)break;} if(f1<=0){f1=0;for(auto&N:get(t+1-k)){f2=idp(sum2(B,N),h2,K);if(f2>0)break;}if(f2<0)f2=0;}}
    }
    if(fg>0)gf++;if(f1>0||f2>0){pf++;if(fg==0)pfok++;}
    if(fg>0&&f1<=0&&f2<=0){bad++;if(n1+n2-2<best){best=n1+n2-2;printf("BAD deg %d t=%d k=%d n1=%d r1=%d n2=%d r2=%d q=%d,%d ncb=%d f=%d,%d\n N1:",fg,t,k,n1,r1,n2,r2,q1,q2,nc,f1,f2);for(U s:A.b)printf(" %u",s);printf("\n N2:");for(U s:B.b)printf(" %u",s);printf("\n s1:");for(int x:s1)printf(" %d",x);printf(" s2:");for(int x:s2)printf(" %d",x);puts("");fflush(stdout);}}
  }
  printf("t=%d K=%d seed=%d pairs=%ld glueFail=%ld pieceFail=%ld pieceFail&glueOK=%ld BAD=%ld\n",t,K,seed,N,gf,pf,pfok,bad);}

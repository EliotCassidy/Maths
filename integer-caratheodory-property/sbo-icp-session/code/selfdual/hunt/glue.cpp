#include "eng.h"
// anneal the point so that as many coordinates as possible fail. args: seed secs nmin nmax mode(0 glue,1 sums allowed)
typedef pair<int,vector<char>> Fam;
Rng R;
bool delta(const vector<char>&f,int n){int N=1<<n;vector<int>L;for(int X=0;X<N;X++)if(f[X])L.push_back(X);if(L.empty())return 0;for(int X:L)for(int Y:L){int D=X^Y;for(int a=D;a;a&=a-1){int x=a&-a;bool ok=f[X^x];for(int b=D^x;b&&!ok;b&=b-1)ok=f[X^x^(b&-b)];if(!ok)return 0;}}return 1;}
Fam compose(const Fam&A,const Fam&B){int a=A.first,b=B.first,z=R.i(a),w=R.i(b),flip=R.i(2);Fam C;C.first=a+b-2;C.second.assign(1<<C.first,0);auto cut=[](int S,int z){return (S&((1<<z)-1))|(S>>(z+1)<<z);};for(int S=0;S<1<<a;S++)if(A.second[S])for(int T=0;T<1<<b;T++)if(B.second[T]&&((S>>z&1)==((T>>w&1)^flip)))C.second[cut(S,z)|cut(T,w)<<(a-1)]=1;return C;}
Fam sum(const Fam&A,const Fam&B){Fam C;C.first=A.first+B.first;C.second.assign(1<<C.first,0);for(int S=0;S<1<<A.first;S++)if(A.second[S])for(int T=0;T<1<<B.first;T++)if(B.second[T])C.second[S|T<<A.first]=1;return C;}
// add a symmetric set: F xor-sum with {empty,{x,y}} or {empty,{x}} keeps the axiom
Fam thick(const Fam&A){Fam C=A;int k=R.i(3)?(1<<R.i(A.first)|1<<R.i(A.first)):1<<R.i(A.first);for(int S=0;S<1<<A.first;S++)if(A.second[S])C.second[S^k]=1;return C;}
bool connected(const Fam&A){ // union-find over single exchanges of size two
 int n=A.first;vector<int>p(n);iota(p.begin(),p.end(),0);function<int(int)>f=[&](int x){return p[x]==x?x:p[x]=f(p[x]);};for(int S=0;S<1<<n;S++)if(A.second[S])for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(A.second[S^1<<i^1<<j]&&!(A.second[S^1<<i]&&A.second[S^1<<j]))p[f(i)]=f(j);for(int i=0;i<n;i++)if(f(i)!=f(0))return 0;return 1;}
bool idp2(const DM&d){int n=d.n,T=1;for(int i=0;i<n;i++)T*=3;vector<char>h(T,0);vector<int>en;for(int S:d.F){int c=0;for(int i=n-1;i>=0;i--)c=3*c+(S>>i&1);en.push_back(c);}for(size_t i=0;i<en.size();i++)for(size_t j=i;j<en.size();j++)h[en[i]+en[j]]=1;
 vector<array<int,10>>nor;for(int c=0;c<T;c++){array<int,10>v{};int t=c;for(int i=0;i<n;i++)v[i]=t%3-1,t/=3;int m=-99;for(int S:d.F){int q=0;for(int i=0;i<n;i++)if(S>>i&1)q+=v[i];m=max(m,q);}v[9]=2*m;nor.push_back(v);}
 size_t last=0;for(int c=0;c<T;c++)if(!h[c]){int x[9],t=c;for(int i=0;i<n;i++)x[i]=t%3,t/=3;auto viol=[&](const array<int,10>&v){int q=0;for(int i=0;i<n;i++)q+=v[i]*x[i];return q>v[9];};if(viol(nor[last]))continue;bool in=1;for(size_t k=0;k<nor.size();k++)if(viol(nor[k])){in=0;last=k;break;}if(in)return 0;}return 1;}
int main(int c,char**a){R.g.seed(atoi(a[1]));double secs=atof(a[2]);int lo=atoi(a[3]),hi=atoi(a[4]),mode=atoi(a[5]);ifstream f("block.txt");vector<Fam>L;U x;int k;while(f>>x>>k){Fam A;A.first=k;A.second.assign(1<<k,0);for(int S=0;S<1<<k;S++)A.second[S]=x>>S&1;L.push_back(A);}
 auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};map<int,map<int,long>>H;long fam=0,pts=0,rej=0;map<int,int>mx;map<int,string>arg;
 while(el()<secs){Fam A=L[R.i(3)?0:R.i(L.size())];int parts=1;while(A.first<lo){Fam B=L[R.i(2)?0:R.i(L.size())];A=(mode&&!R.i(3))?sum(A,B):compose(A,B);parts++;if(A.first>hi)break;}if(A.first>hi||A.first<lo)continue;for(int t=R.i(3);t--;)A=thick(A);
  DM d;d.n=A.first;for(int S=0;S<1<<d.n;S++)if(A.second[S])d.F.push_back(S);if((int)d.F.size()>200||!delta(A.second,d.n)||(!mode&&!connected(A))||!idp2(d)){rej++;continue;}vector<int>B;if(!randbasis(d,R,B))continue;d.build();fam++;int n=d.n;
  auto score=[&](Sx&s,const Vd&p,int&bad){double q=0;bad=0;for(int e=0;e<n;e++){if(d.S0[e].V.empty()||d.S1[e].V.empty())continue;int t=first(d,s,p,e,R,60);if(!t)t=first(d,s,p,e,R,1500);if(!t)bad++,q+=8;else q+=log(t);}return q;};
  // walk in weights on all sets; the basis stays feasible by re-solving from a random basis containing the point
  Sx s;Vd p(n,0),w(n+1);double Z=0;for(auto&z:w)z=R.u()+.02,Z+=z;for(int i=0;i<=n;i++)for(int j=0;j<n;j++)if(d.F[B[i]]>>j&1)p[j]+=w[i]/Z;if(!s.init(d,B,p))continue;int bad;double sc=score(s,p,bad);pts++;
  for(int it=0;it<250&&el()<secs;it++){Sx u=s;Vd lam(n+1);double S=0;for(int i=0;i<=n;i++){lam[i]=max(0.,u.x[i]+(R.i(3)?0:R.n()*.08))+(R.i(6)?0:.05*R.u());S+=lam[i];}Vd q(n,0);for(int i=0;i<=n;i++)for(int j=0;j<n;j++)if(d.F[u.B[i]]>>j&1)q[j]+=lam[i]/S;bool in=1;for(double z:q)in&=z>.003&&z<.997;if(!in)continue;vector<int>b2=u.B;if(!u.init(d,b2,q))continue;int b;double r=score(u,q,b);pts++;H[n][b]++;
   if(b>mx[n]){mx[n]=b;string o="";for(int S:d.F)o+=to_string(S)+",";o+=" at";for(double z:q)o+=" "+to_string(z);o+=connected(A)?" connected":" sum";arg[n]=o;if(b==n){printf("ALL FAIL n %d %s\n",n,o.c_str());fflush(stdout);}}
   if(r>=sc||R.u()<exp((r-sc)/.5))s=u,sc=r;}}
 printf("families %ld rejected %ld points %ld\n",fam,rej,pts);for(auto&z:H){printf("  n %d most %d histogram",z.first,mx[z.first]);for(auto&y:z.second)printf(" %d:%ld",y.first,y.second);printf("\n    %s\n",arg[z.first].substr(0,900).c_str());}}

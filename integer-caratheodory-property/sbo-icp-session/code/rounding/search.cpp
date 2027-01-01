// Annealing search over SBO pairs and points for failures of joint rounding. Floating point, not verification.
// Arguments: n r seed seconds pool(file, ag, or least number of nonbases) control(1: not SBO) steps. Writes points with two families.
// Floating-point search for barrier points of SBO pairs, with two laminar families. Not verification.
// laminar rounding. For generic x: trees T (unrooted binary); N(T)= r-sets B with |B∩S| in {floor,ceil} of x(S) for all splits S.
#include <bits/stdc++.h>
using namespace std; typedef unsigned U; typedef unsigned __int128 W; mt19937_64 rng; double rd(){return (rng()>>11)*(1.0/9007199254740992.0);} int ri(int a){return rng()%a;}
int n,r; vector<U> R; vector<vector<U>> trees;
void gen(){ // unrooted binary trees as split lists (side not containing leaf n-1); rooted at leaf n-1
 struct Nd{vector<U> c;};function<void(int,vector<U>)> go=[&](int k,vector<U> T){if(k==n-1){vector<U> q;for(U s:T)if(s&(s-1))q.push_back(s);trees.push_back(q);return;}
  // insert leaf k on edge above each cluster
  for(U s:T){vector<U> q;for(U t:T)q.push_back(((t&s)==s&&t!=s)?t|1u<<k:t);q.push_back(1u<<k);q.push_back(s|1u<<k);go(k+1,q);}};go(1,{1u});}
typedef vector<char> M; // by mask
bool sbo(const M&m){vector<U> B;for(U b:R)if(m[b])B.push_back(b);for(U a:B)for(U b:B)if(a<b){U p=a&~b,q=b&~a;int k=__builtin_popcount(p);if(k<3){ }vector<int> P,Qq;for(int i=0;i<n;i++){if(p>>i&1)P.push_back(i);if(q>>i&1)Qq.push_back(i);}bool ok=0;do{bool g=1;for(U s=1;s+1<(1u<<k)&&g;s++){U z=a;for(int i=0;i<k;i++)if(s>>i&1)z^=1u<<P[i]|1u<<Qq[i];g=m[z];}if(g){ok=1;break;}}while(next_permutation(Qq.begin(),Qq.end()));if(!ok)return 0;}return 1;}
bool isM(const M&m){vector<U> B;for(U b:R)if(m[b])B.push_back(b);if(B.empty())return 0;for(U a:B)for(U b:B)for(U p=a&~b;p;p&=p-1){bool g=0;for(U q=b&~a;q&&!g;q&=q-1)g=m[a^(p&-p)^(q&-q)];if(!g)return 0;}return 1;}
M paving(int tries){ // random paving matroid: hyperplane blocks of size>=r meeting in <=r-2
 vector<U> H;for(int t=0;t<tries;t++){int s=r+(ri(4)==0&&n>r+2);U h=0;while(__builtin_popcount(h)<s)h|=1u<<ri(n);bool ok=1;for(U g:H)if(__builtin_popcount(g&h)>r-2)ok=0;if(ok)H.push_back(h);}M m(1u<<n,0);for(U b:R){m[b]=1;for(U h:H)if((b&~h)==0)m[b]=0;}return m;}
int main(int c,char**v){n=atoi(v[1]);r=atoi(v[2]);rng.seed(atoi(v[3]));double secs=atof(v[4]);auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 for(U s=0;s<(1u<<n);s++)if(__builtin_popcount(s)==r)R.push_back(s);gen();
 // pool of SBO matroids

 // args: n r seed secs pool(file, "ag", or number = least nonbases) control(1: not SBO) climb
 vector<M> pool;string pa=v[5];bool ctl=atoi(v[6]);int climb=atoi(v[7]);
 if(pa=="ag"){M m(1u<<n,0);for(U q:R){int a=0,b=0;for(int i=0;i<9;i++)if(q>>i&1){a+=i/3;b+=i%3;}m[q]=(a%3||b%3);}pool.push_back(m);}
 else if(isdigit(pa[0])){int least=stoi(pa);while(pool.size()<300&&el()<secs*.2){M m=paving(300);int nb=0;for(U q:R)nb+=!m[q];if(nb>=least&&isM(m)&&sbo(m)!=ctl)pool.push_back(m);}}
 else{ifstream f(pa);string q;while(f>>q){M m(1u<<n,0);for(size_t i=0;i<R.size();i++)m[R[i]]=q[i]=='1';if(isM(m)&&sbo(m))pool.push_back(m);}}
 auto pc=[](W q){return __builtin_popcountll(q)+__builtin_popcountll(q>>64);};
 // number of covering pairs among maximal masks (0 = not jointly roundable)
 auto cnt=[&](const vector<double>&x,const M&a,const M&b,bool all)->long{vector<W> viol(1u<<n,0);W NC=0;for(size_t i=0;i<R.size();i++)if(!a[R[i]]||!b[R[i]])NC|=(W)1<<i;W base=0;
  for(U S=1;S<(1u<<n);S++){if(S>=(1u<<(n-1))&&(S&(S-1)))continue;double y=0;for(int e=0;e<n;e++)if(S>>e&1)y+=x[e];double q0=round(y);int lo,hi;if(fabs(y-q0)<1e-8)lo=hi=(int)q0;else{lo=floor(y);hi=lo+1;}W q=0;for(size_t i=0;i<R.size();i++)if(NC>>i&1){int z=__builtin_popcount(R[i]&S);if(z<lo||z>hi)q|=(W)1<<i;}viol[S]=q;if(!(S&(S-1)))base|=q;}
  vector<W> m;m.reserve(trees.size());for(auto&T:trees){W q=base;for(U s:T)q|=viol[s];if(!all&&q==NC)return 1000000;m.push_back(q);}sort(m.begin(),m.end());m.erase(unique(m.begin(),m.end()),m.end());long c=0;if(all){for(size_t i=0;i<m.size();i++)for(size_t k=i;k<m.size();k++)c+=!(NC&~(m[i]|m[k]));return c;}
  sort(m.begin(),m.end(),[&](W p,W q){return pc(p)>pc(q);});vector<W> mx;for(W q:m){bool d=0;for(W g:mx)if(!(q&~g)){d=1;break;}if(!d)mx.push_back(q);}for(size_t i=0;i<mx.size();i++)for(size_t k=i;k<mx.size();k++)if(!(NC&~(mx[i]|mx[k])))return 1;return 0;};

 auto emit=[&](const vector<double>&x,const M&a,const M&b){W NC=0;for(size_t i=0;i<R.size();i++)if(!a[R[i]]||!b[R[i]])NC|=(W)1<<i;vector<W> m;for(auto&T:trees){W q=0;auto add=[&](U S){double y=0;for(int e=0;e<n;e++)if(S>>e&1)y+=x[e];double q0=round(y);int lo,hi;if(fabs(y-q0)<1e-8)lo=hi=(int)q0;else{lo=floor(y);hi=lo+1;}for(size_t i=0;i<R.size();i++)if(NC>>i&1){int z=__builtin_popcount(R[i]&S);if(z<lo||z>hi)q|=(W)1<<i;}};
   static vector<W> memo;if(memo.empty()||&T==&trees[0]){memo.assign(1u<<n,0);for(U S=1;S<(1u<<n);S++){q=0;add(S);memo[S]=q;}q=0;}for(U S:T)q|=memo[S];for(int e=0;e<n;e++)q|=memo[1u<<e];m.push_back(q);}
  vector<W> u=m;sort(u.begin(),u.end());u.erase(unique(u.begin(),u.end()),u.end());W p=0,q=0;bool ok=0;for(size_t i=0;i<u.size()&&!ok;i++)for(size_t k=i;k<u.size();k++)if(!(NC&~(u[i]|u[k]))){p=u[i];q=u[k];ok=1;break;}
  if(!ok)return;printf("%d %d;",n,r);for(U t:R)if(!a[t])printf(" %u",t);printf(";");for(U t:R)if(!b[t])printf(" %u",t);printf(";");for(double t:x)printf(" %.6f",t);printf(";");for(U s:trees[find(m.begin(),m.end(),p)-m.begin()])printf(" %u",s);printf(";");for(U s:trees[find(m.begin(),m.end(),q)-m.begin()])printf(" %u",s);puts("; 1");fflush(stdout);};
 auto rd6=[&](vector<double>&x){double t=0;for(int i=0;i+1<n;i++){x[i]=round(x[i]*1e6)/1e6;t+=x[i];}x[n-1]=r-t;};
 vector<vector<int>> rk(pool.size(),vector<int>(1u<<n,0));for(size_t q=0;q<pool.size();q++)for(U b:R)if(pool[q][b])for(U S=0;S<(1u<<n);S++)rk[q][S]=max(rk[q][S],__builtin_popcount(b&S));
 long runs=0,fail=0,ev=0;map<int,long> low;
 struct St{int a,b;array<int,16> p;vector<double> x;};auto build=[&](const St&s,M&b,vector<int>&r2){b.assign(1u<<n,0);r2.assign(1u<<n,0);for(U S=0;S<(1u<<n);S++){U t=0;for(int i=0;i<n;i++)if(S>>i&1)t|=1u<<s.p[i];b[t]=pool[s.b][S];r2[t]=rk[s.b][S];}};
 auto feas=[&](const St&s,const vector<int>&r2){vector<double> X(1u<<n,0);for(U S=1;S+1<(1u<<n);S++){X[S]=X[S&(S-1)]+s.x[__builtin_ctz(S)];if(X[S]>min(rk[s.a][S],r2[S])-1e-4)return false;}return true;};
 while(el()<secs){St s;s.a=ri(pool.size());s.b=ri(pool.size());for(int i=0;i<16;i++)s.p[i]=i;shuffle(s.p.begin(),s.p.begin()+n,rng);M b;vector<int> r2;build(s,b,r2);vector<U> C;for(U q:R)if(pool[s.a][q]&&b[q])C.push_back(q);if((int)C.size()<n)continue;s.x.assign(n,0);double tot=0;for(int k=0;k<4*n;k++){U q=C[ri(C.size())];double w=rd();tot+=w;for(int e=0;e<n;e++)s.x[e]+=w*(q>>e&1);}for(double&t:s.x)t/=tot;rd6(s.x);if(!feas(s,r2))continue;emit(s.x,pool[s.a],b);
  long c=cnt(s.x,pool[s.a],b,1);ev++;runs++;double T=.5;int stale=0;
  for(int st=0;st<climb&&c>0&&el()<secs;st++){St y=s;int mv=ri(4);if(mv==0)swap(y.p[ri(n)],y.p[ri(n)]);else if(mv==1){if(ri(2))y.b=ri(pool.size());else y.a=ri(pool.size());}else{for(int z=1+ri(2);z--;){int i=ri(n),j=ri(n);double w=pow(10,-.5-2.5*rd());y.x[i]+=w;y.x[j]-=w;}bool ok=1;for(double t:y.x)if(t<1e-4||t>1-1e-4)ok=0;if(!ok)continue;rd6(y.x);}
   M bb;vector<int> rr;build(y,bb,rr);if(!feas(y,rr))continue;long k=cnt(y.x,pool[y.a],bb,1);ev++;if(k<=c||rd()<exp((log(c)-log(max(k,1L)))/T*3)){c=k;s=y;b=bb;}T=max(.15,T*.998);if(k==0)break;}
  if(c>0&&climb)emit(s.x,pool[s.a],b);low[(int)min(c,(long)20)]++;if(c==0){fail++;printf("FAIL A:");for(U q:R)if(!pool[s.a][q])printf(" %u",q);printf(" B:");for(U q:R)if(!b[q])printf(" %u",q);printf(" x:");for(double t:s.x)printf(" %.7f",t);puts("");fflush(stdout);}}
fflush(stdout); fprintf(stderr,"anneal n %d r %d pool %zu control %d: runs %ld evaluations %ld failures %ld; final counts",n,r,pool.size(),ctl,runs,ev,fail);for(auto&q:low)printf(" %d:%ld",q.first,q.second);puts("");}

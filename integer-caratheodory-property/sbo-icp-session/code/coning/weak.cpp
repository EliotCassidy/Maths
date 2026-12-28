// Exact proof of the weak ray condition: an interior point p of B(N) in no listed cell is never
// a convex combination of bad bases. A base v is good at p if the ray from v through p leaves
// B(N) at a facet of height one or meets a wall of a listed cell at height one.
// weak N R STRING CELLS START STEP LIMIT
// CELLS has one cell per line: 'kind side k sets' (kinds 0 to 3, see gcnine/README.md), all of
// them recomputed here. Let s be the least of p_e, 1-p_e, attained at g. The bases with g(v)=1
// have total weight s>0. We branch until every branch, a system of strict and weak linear
// inequalities in the weights, has an exact certificate. Ties must stay weak
// inequalities: M(K4) is a control for this. START/STEP select the functionals g.
#define main check_main
#include "../gcnine/check.cpp"
#undef main
#include <algorithm>
#include <cmath>
#include <set>
struct Ineq{Row a;bool strict;};
// Is there x>=0 with a.x>0 for strict rows and a.x>=0 for the others? Maximize t subject to
// a.x>=t (strict), a.x>=0, sum x<=1, starting from x=0. If the maximum is zero we check the
// certificate y>=0 with sum y_i a_i<=0 in every coordinate and y nonzero on the strict rows.
bool mixedPoint(const vector<Ineq>&A,int nv,vector<Z>&x){
  int m=A.size(),w=nv+1+m+1+1;                    // x, t, slacks, right side
  vector<vector<Z>> T(m+2,vector<Z>(w,0));vector<int> basis(m+1);
  for(int i=0;i<m;i++){for(int j=0;j<nv;j++)T[i][j]=-A[i].a[j];T[i][nv]=A[i].strict;T[i][nv+1+i]=1;basis[i]=nv+1+i;}
  for(int j=0;j<nv;j++)T[m][j]=1;
  T[m][nv+1+m]=1;T[m][w-1]=1;basis[m]=nv+1+m;T[m+1][nv]=1;
  Z den=1;
  for(;;){
    int j=0;while(j<w-1&&T[m+1][j]<=0)j++;
    if(j==w-1)break;
    int p=-1;
    for(int i=0;i<=m;i++)if(T[i][j]>0){if(p<0){p=i;continue;}
      Z a=mul(T[i][w-1],T[p][j]),b=mul(T[p][w-1],T[i][j]);if(a<b||(a==b&&basis[i]<basis[p]))p=i;}
    assert(p>=0);Z q=T[p][j];
    for(int i=0;i<=m+1;i++)if(i!=p){Z c=T[i][j];if(c==0&&q==den)continue;
      for(int h=0;h<w;h++){if(!T[i][h]&&(!c||!T[p][h]))continue;Z v=sub(mul(T[i][h],q),mul(c,T[p][h]));assert(v%den==0);T[i][h]=v/den;}}
    den=q;basis[p]=j;
    if(T[m+1][w-1]<0)break;                       // t>0 reached
  }
  if(T[m+1][w-1]==0){
    vector<Z> sum(nv,0);Z total=0;
    for(int i=0;i<m;i++){Z y=-T[m+1][nv+1+i];assert(y>=0);if(!y)continue;if(A[i].strict)total=add(total,y);
      for(int e=0;e<nv;e++)sum[e]=add(sum[e],mul(y,A[i].a[e]));}
    assert(total>0);for(Z s:sum)assert(s<=0);
    return false;
  }
  x.assign(nv,0);for(int i=0;i<=m;i++)if(basis[i]<nv)x[basis[i]]=T[i][w-1];
  for(Z z:x)assert(z>=0);
  for(auto&a:A){Z v=0;for(int e=0;e<nv;e++)v=add(v,mul(a.a[e],x[e]));assert(a.strict?v>0:v>=0);}
  return true;
}
struct Bound{int S,k;};
typedef vector<Row> Region;                       // rows a with a.p>=0
vector<Bound> kept(const vector<int>&R,const vector<int>&M){
  vector<Bound> b;for(auto&a:cuts(R,M)){long long hi=*max_element(a.begin(),a.end());int S=0;
    for(int e=0;e<n;e++)if(a[e]!=hi)S|=1<<e;b.push_back({S,(int)hi});}
  return b;
}
long long at(const Row&a,int v){long long t=0;for(int e=0;e<n;e++)if(v>>e&1)t+=a[e];return t;}
Row comb(long long s,const Row&a,long long t,const Row&b){Row c(n);for(int e=0;e<n;e++)c[e]=s*a[e]+t*b[e];return c;}
vector<Row> facet;vector<int> B;vector<vector<Region>> good;vector<Region> cells;
long leaves=0,limit_,base_=0;int failed=0;
struct State{vector<char> on;vector<Ineq> rows;};
bool solve(State s,int g,const vector<int>&gv,int depth){
  if(failed)return false;
  for(;;){
    vector<int> idx;for(size_t j=0;j<B.size();j++)if(s.on[j])idx.push_back(j);
    bool any=false;for(int j:gv)any|=s.on[j];
    if(!any){leaves++;return true;}               // g(p)=s would be zero
    int m=idx.size();vector<Ineq> A;
    set<pair<Row,bool>> seen;bool dead=false;
    for(auto&f:s.rows){Row a(m);bool zero=true,pos=true;for(int i=0;i<m;i++){a[i]=at(f.a,B[idx[i]]);zero&=!a[i];pos&=a[i]>=0;}
      if(zero&&f.strict){dead=true;break;}if(pos&&!f.strict)continue;if(seen.insert({a,f.strict}).second)A.push_back({a,f.strict});}
    if(dead){leaves++;return true;}
    vector<Z> x;bool ok=mixedPoint(A,m,x);
    if(++leaves-base_>limit_){failed=2;return false;}
    if(!ok)return true;
    vector<char> sup(B.size(),0);for(int i=0;i<m;i++)sup[idx[i]]=x[i]>0;
    vector<Z> p(n,0);for(int i=0;i<m;i++)for(int e=0;e<n;e++)if(B[idx[i]]>>e&1)p[e]=add(p[e],x[i]);
    // margin of p in a region, negative if outside; only used to choose where to branch
    double pn=0;for(Z z:p)pn+=double(z);
    auto depthIn=[&](const Region&R){double d=1e9;for(auto&a:R){Z t=0;double q=0;for(int e=0;e<n;e++){t=add(t,mul(a[e],p[e]));q+=double(a[e])*a[e];}
      if(t<0)return -1.0;d=min(d,double(t)/pn/sqrt(q));}return d/(1+R.size());};
    const Region*best=nullptr;int who=-1;double bd=-1;
    for(int j:gv)if(sup[j]&&good[j].back().size()<10&&depthIn(good[j].back())>=0&&(!best||good[j].back().size()<best->size()))best=&good[j].back(),who=j;
    if(!best)for(auto&c:cells){double d=depthIn(c);if(d>bd)bd=d,best=&c;}
    if(!best){
      for(int pass=0;pass<2&&who<0;pass++)for(int j:pass?idx:gv)if(sup[j])for(auto&R:good[j]){double d=depthIn(R);if(d>bd)bd=d,best=&R,who=j;}
      if(who<0){failed=1;printf("ALL BAD at");for(Z z:p)printf(" %lld",(long long)z);printf(" support");for(int j:idx)if(sup[j])printf(" %d",B[j]);puts("");return false;}
    }
    // outside the region: violate row i, satisfy the rows before it
    Region R=*best;State t=s;
    for(auto&a:R){
      bool have=false;for(auto&f:t.rows)if(f.a==a)have=true;
      if(have)continue;
      State u=t;u.rows.push_back({comb(-1,a,0,a),true});if(!solve(u,g,gv,depth+1))return false;
      t.rows.push_back({a,false});
    }
    if(who<0)return true;                         // inside a cell
    s.on[who]=0;                                  // v is good on the region, so not in the support
  }
}
int main(int argc,char**argv){
  assert(argc==8);n=atoi(argv[1]);r=atoi(argv[2]);full=(1<<n)-1;string L=argv[3];int start=atoi(argv[5]),step=atoi(argv[6]);limit_=atol(argv[7]);
  vector<int> all;for(int x=0;x<=full;x++)if(pc(x)==r)all.push_back(x);assert(L.size()==all.size());
  vector<char> isB(full+1,0);for(size_t j=0;j<all.size();j++)if(L[j]=='1'){isB[all[j]]=1;B.push_back(all[j]);}
  vector<int> M=rankTable(isB),none(full+1,n+1);vector<Bound> top=kept(M,none);
  // functionals scaled so that they take the value r*height at bases
  int el=0;auto addf=[&](Row a){for(auto&f:facet){bool same=true;for(int v:B)same&=at(f,v)==at(a,v);if(same)return false;}facet.push_back(a);return true;};
  for(int e=0;e<n;e++){Row a(n,0);a[e]=r;assert(addf(a));el++;}
  for(int e=0;e<n;e++)if(addf(bound(1<<e,1)))el++;
  for(auto&b:top)addf(bound(b.S,b.k));
  auto h=[&](size_t i,int v){long long t=at(facet[i],v);assert(t>=0&&t%r==0);return t/r;};
  good.resize(B.size());
  for(size_t j=0;j<B.size();j++)for(size_t i=0;i<facet.size();i++)if(h(i,B[j])==1){
    Region R;for(size_t k=0;k<facet.size();k++)if(k!=i&&h(k,B[j])>0)R.push_back(comb(1,facet[k],-h(k,B[j]),facet[i]));good[j].push_back(R);}
  ifstream f(argv[4]);string line;long walls=0;
  while(getline(f,line)){
    istringstream q(line);int kind,side,k,a;vector<int> sets;if(!(q>>kind>>side>>k))continue;while(q>>a)sets.push_back(a);
    assert(kind>=0&&kind<=3);int R=side?n-r:r;vector<int> node=nodeBases(kind,sets.size());vector<char> G(full+1,0);bool any=false;
    for(int b=0;b<=full;b++)if(pc(b)==R){vector<int> lab;for(int e=0;e<n;e++)if(b>>e&1)lab.push_back(e);for(int z=0;z<k;z++)lab.push_back(n+z);
      for(int m:node){assert(pc(m)==R+k);vector<int> part;for(size_t t=0;t<sets.size();t++)if(m>>t&1)part.push_back(sets[t]);
        if(matchable(lab,part)){int c=side?full^b:b;assert(isB[c]);G[c]=1;any=true;break;}}}
    assert(any);vector<int> RG=rankTable(G);vector<Bound> bs=kept(RG,M);Region c;for(auto&b:bs)c.push_back(bound(b.S,b.k));cells.push_back(c);
    for(size_t j=0;j<B.size();j++)for(auto&b:bs)if(pc(B[j]&b.S)==b.k+1){
      Row l=comb(-1,bound(b.S,b.k),0,facet[0]);Region W{l};   // l=r*lambda
      for(auto&d:bs)if(d.S!=b.S){Row z=comb(1,bound(d.S,d.k),-(d.k-pc(B[j]&d.S)),l);W.push_back(z);}
      for(size_t i=0;i<facet.size();i++)W.push_back(comb(1,facet[i],-h(i,B[j]),l));
      // drop rows that are nonnegative on all of B(N)
      Region V;for(auto&z:W){bool pos=true;for(int v:B)pos&=at(z,v)>=0;if(!pos)V.push_back(z);}
      good[j].push_back(V);walls++;}
  }
  printf("bases %zu facets %zu cells %zu walls %ld\n",B.size(),facet.size(),cells.size(),walls);
  for(int g=start;g<el;g+=step){
    State s;s.on.assign(B.size(),1);
    for(auto&a:facet)s.rows.push_back({a,true});
    for(int i=0;i<el;i++)if(i!=g)s.rows.push_back({comb(1,facet[i],-1,facet[g]),false});
    vector<int> gv;for(size_t j=0;j<B.size();j++)if(h(g,B[j])==1)gv.push_back(j);
    // if g(v)=1 and f(p)>=f(v)*g(p) for all facets f with f(v)>=2, a facet of height one comes first
    auto save=good;
    for(int j:gv){Region R;for(size_t k=0;k<facet.size();k++)if(h(k,B[j])>=2)R.push_back(comb(1,facet[k],-h(k,B[j]),facet[g]));good[j].push_back(R);}
    long before=base_=leaves;bool ok=solve(s,g,gv,0);good=save;
    printf("functional %d %s systems %ld\n",g,ok?"PROVED":failed==2?"LIMIT":"FAILED",leaves-before);fflush(stdout);
    if(failed==1)return 1;failed=0;
  }
}

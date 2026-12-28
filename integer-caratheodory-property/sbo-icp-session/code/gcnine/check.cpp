// Independent verification of gammoid covers. Shares no code with gc.cpp.
// check TYPES CERT N R START STEP
// Presentation lines are 'T k sets', 'D k sets' (transversal, dual) or 'kind side k sets' with
// the node kinds of cells.cpp; the node bases are entered here a second time.
// Gammoids are recomputed from their presentations by augmenting paths. The covering
// statement is proved by branching, and each empty branch by an explicit Gordan
// certificate: a nonnegative nonzero combination of strict homogeneous rows equal to zero.
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
#ifdef NDEBUG
#error Assertions required
#endif
// Every product and difference is overflow-checked; -DWIDE uses 128 bits.
#ifdef WIDE
typedef __int128 Z;
#else
typedef long long Z;
#endif
typedef vector<long long> Row;
int n,r,full;
Z mul(Z a,Z b){Z c;assert(!__builtin_mul_overflow(a,b,&c));return c;}
Z sub(Z a,Z b){Z c;assert(!__builtin_sub_overflow(a,b,&c));return c;}
Z add(Z a,Z b){Z c;assert(!__builtin_add_overflow(a,b,&c));return c;}
int pc(int x){return __builtin_popcount(x);}

bool augment(int u,const vector<vector<int>>&adj,vector<int>&mate,vector<char>&seen){
  for(int j:adj[u]) if(!seen[j]){
    seen[j]=1;
    if(mate[j]<0||augment(mate[j],adj,mate,seen)){mate[j]=u;return true;}
  }
  return false;
}
bool matchable(const vector<int>&labels,const vector<int>&sets){
  vector<vector<int>> adj;
  for(int x:labels){vector<int> a;for(size_t j=0;j<sets.size();j++)if(sets[j]>>x&1)a.push_back(j);adj.push_back(a);}
  vector<int> mate(sets.size(),-1);
  for(size_t u=0;u<adj.size();u++){vector<char> seen(sets.size(),0);if(!augment(u,adj,mate,seen))return false;}
  return true;
}
vector<int> rankTable(const vector<char>&base){
  vector<char> ind=base;vector<int> k(full+1,0);
  for(int x=full;x>=0;x--) for(int e=0;e<n&&!ind[x];e++) if(!(x>>e&1)&&ind[x|1<<e]) ind[x]=1;
  for(int x=1;x<=full;x++){
    if(ind[x]) k[x]=pc(x);
    else for(int e=0;e<n;e++) if(x>>e&1) k[x]=max(k[x],k[x&~(1<<e)]);
  }
  return k;
}
Row bound(int S,int k){Row a(n);for(int e=0;e<n;e++)a[e]=k-r*(S>>e&1);return a;}

// Returns true with x satisfying a.x>0 for all rows, or false after checking a Gordan certificate.
bool strictPoint(const vector<Row>&A,vector<Z>&x){
  int m=A.size(),k=n+1,w=m+k+1; // columns: rows of A, artificials, right side
  vector<vector<Z>> T(k+1,vector<Z>(w,0));
  for(int j=0;j<m;j++){for(int i=0;i<n;i++)T[i][j]=A[j][i];T[n][j]=1;}
  for(int i=0;i<k;i++)T[i][m+i]=1;
  T[n][w-1]=1;
  for(int j=0;j<w;j++)for(int i=0;i<k;i++)if(j<m||j==w-1)T[k][j]=add(T[k][j],T[i][j]);
  // objective row in artificial columns holds multiplier minus one
  Z den=1;vector<int> basis(k);for(int i=0;i<k;i++)basis[i]=m+i;
  for(;;){
    int j=0;while(j<m&&T[k][j]<=0)j++;
    if(j==m)break;
    int p=-1;
    for(int i=0;i<k;i++)if(T[i][j]>0){
      if(p<0){p=i;continue;}
      Z a=mul(T[i][w-1],T[p][j]),b=mul(T[p][w-1],T[i][j]);
      if(a<b||(a==b&&basis[i]<basis[p]))p=i;
    }
    assert(p>=0);
    Z q=T[p][j];
    for(int i=0;i<=k;i++)if(i!=p){
      Z c=T[i][j];
      for(int h=0;h<w;h++){Z v=sub(mul(T[i][h],q),mul(c,T[p][h]));assert(v%den==0);T[i][h]=v/den;}
    }
    den=q;basis[p]=j;
  }
  if(T[k][w-1]==0){
    vector<Z> sum(n,0);Z total=0;
    for(int i=0;i<k;i++)if(basis[i]<m){Z y=T[i][w-1];assert(y>=0);total=add(total,y);for(int e=0;e<n;e++)sum[e]=add(sum[e],mul(y,A[basis[i]][e]));}
    assert(total>0);for(Z s:sum)assert(s==0);
    return false;
  }
  x.assign(n,0);
  for(int e=0;e<n;e++)x[e]=sub(0,add(T[k][m+e],den));
  for(auto&a:A){Z v=0;for(int e=0;e<n;e++)v=add(v,mul(a[e],x[e]));assert(v>0);}
  return true;
}
long nodes;
vector<int> nodeBases(int kind,int targets){
  static const vector<vector<string>> non={{},{"014","025","135","126","346"},{"014","025","135","126","346"},
    {"0125","0136","0246","2356","1247","0347","1357","4567"},{"015","026","136","456","127","047","357"},
    {"014","025","135","126","346","037","247","567"},{"0126","0346","1356","0137","1247","2357","0567"},
    {"0126","0346","1356","0237","1347","1257","2467","0567"},{"0126","0346","1356","0237","1457","2467","0567"},
    {"0125","0136","0236","1246","0346","0356","0147","1357","2457","0367"},
    {"0125","0136","0246","3456","0237","1247","3457","3467","3567","4567"}};
  if(kind==0)return {(1<<targets)-1};
  int t=kind<=2?7:8,q=non.at(kind)[0].size();vector<char> bad(1<<t,0);vector<int> out;
  for(auto&l:non[kind]){int x=0;for(char c:l)x|=1<<(c-'0');bad[x]=1;}
  assert(targets>=t);int add=((1<<targets)-1)^((1<<t)-1);
  for(int x=0;x<(1<<t);x++)if(pc(x)==q&&!bad[x])out.push_back((kind==2?((1<<t)-1)^x:x)|add);
  return out;
}
bool cover(vector<Row> A,const vector<vector<Row>>&cells){
  vector<Z> x;
  if(!strictPoint(A,x))return true;
  nodes++;
  int best=-1;
  for(size_t c=0;c<cells.size();c++){
    if(best>=0&&cells[c].size()>=cells[best].size())continue;
    bool in=true;
    for(auto&f:cells[c]){Z v=0;for(int e=0;e<n;e++)v=add(v,mul(f[e],x[e]));if(v<0){in=false;break;}}
    if(in)best=c;
  }
  if(best<0)return false;
  for(auto&f:cells[best]){
    Row g=f;for(auto&v:g)v=-v;
    A.push_back(g);if(!cover(A,cells))return false;
    A.back()=f;
  }
  return true;
}
// x(S)<=R[S] follows from the kept bounds, the bounds of M and nonnegativity.
bool implied(int S,const vector<int>&R,const vector<int>&M,const vector<char>&keep){
  if(S==full||R[S]==M[S]||keep[S])return true;
  for(int e=0;e<n;e++)if(!(S>>e&1)&&R[S|1<<e]==R[S])return implied(S|1<<e,R,M,keep);
  for(int X=(S-1)&S;X;X=(X-1)&S)if(R[X]+R[S^X]==R[S]&&implied(X,R,M,keep)&&implied(S^X,R,M,keep))return true;
  return false;
}
vector<Row> cuts(const vector<int>&R,const vector<int>&M){
  vector<char> keep(full+1,0);vector<Row> out;
  for(int S=1;S<full;S++)if(R[S]<M[S]){
    bool k=true;
    for(int e=0;e<n;e++)if(!(S>>e&1)&&R[S|1<<e]==R[S])k=false;
    for(int X=(S-1)&S;X&&k;X=(X-1)&S)if(R[X]+R[S^X]==R[S])k=false;
    if(k){keep[S]=1;out.push_back(bound(S,R[S]));}
  }
  for(int S=1;S<full;S++)assert(implied(S,R,M,keep));
  return out;
}
int main(int argc,char**argv){
  assert(argc==7);
  n=atoi(argv[3]);r=atoi(argv[4]);full=(1<<n)-1;int start=atoi(argv[5]),step=atoi(argv[6]);
  vector<string> L;{ifstream f(argv[1]);string s;while(f>>s)L.push_back(s);}
  vector<int> all;for(int x=0;x<=full;x++)if(pc(x)==r)all.push_back(x);
  ifstream f(argv[2]);string line;vector<string> pres;int num=0,good=0;long presentations=0;
  // presentations follow the header line of their type
  int cur=-1;
  auto finish=[&]{
    if(cur<0)return;
    if(num++%step==start){
      vector<char> B(full+1,0);assert(L[cur].size()==all.size());
      for(size_t j=0;j<all.size();j++)B[all[j]]=L[cur][j]=='1';
      vector<int> M=rankTable(B);
      vector<Row> A;
      for(int e=0;e<n;e++){Row a(n,0);a[e]=1;A.push_back(a);}
      // irreducible bounds only; cuts() asserts that they imply all others
      vector<int> none(full+1,n+1);for(auto&a:cuts(M,none))A.push_back(a);
      if(r==1)abort();
      vector<Z> x;assert(strictPoint(A,x)); // full dimension
      vector<vector<Row>> cells;
      for(auto&s:pres){
        istringstream q(s);string head;int kind=0,side=0,k,a;vector<int> sets;q>>head;
        if(head=="T"||head=="D")side=head=="D";else{kind=stoi(head);q>>side;}
        q>>k;while(q>>a)sets.push_back(a);
        int R=side?n-r:r;vector<int> node=nodeBases(kind,sets.size());
        vector<char> G(full+1,0);bool any=false;
        for(int b=0;b<=full;b++)if(pc(b)==R){
          vector<int> lab;for(int e=0;e<n;e++)if(b>>e&1)lab.push_back(e);
          for(int z=0;z<k;z++)lab.push_back(n+z);
          bool ok=false;
          for(int m:node){
            assert(pc(m)==R+k);vector<int> part;for(size_t j=0;j<sets.size();j++)if(m>>j&1)part.push_back(sets[j]);
            if(matchable(lab,part)){ok=true;break;}
          }
          if(ok){int c=side?full^b:b;assert(B[c]);G[c]=1;any=true;}
        }
        assert(any);cells.push_back(cuts(rankTable(G),M));presentations++;
      }
      if(!cover(A,cells)){printf("FAIL %d\n",cur);return;}
      good++;
    }
  };
  while(getline(f,line)){
    istringstream q(line);string t;q>>t;
    if(line[0]==' '){pres.push_back(line);continue;}
    finish();pres.clear();
    string cnt,res;q>>cnt>>res;cur=res=="GC"||res=="NODES"?atoi(t.c_str()):-1;
  }
  finish();
  printf("verified %d of %d shard %d/%d presentations %ld nodes %ld\n",good,num,start,step,presentations,nodes);
}

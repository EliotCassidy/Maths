// Independent verification of the ray condition. Shares no code with star.cpp and ray.cpp.
// verify TYPES CERT N R START STEP
// CERT has a header 'index bases GC|NODES' and one presentation per line (gcnine/README.md).
// First the star condition is tried: for every base v and every facet x(S)=r(S) of B(M) with
// |v&S|<=r(S)-2, the cone conv(v,facet) is covered by the cones conv(v,facet&B(G)) over the
// listed cells G having a base equal or adjacent to v. If that fails, the ray condition:
// for every base v, B(M) is covered by the listed cells G, by the cones conv(v, facet of G)
// with v at height one, and by the cones over facets of B(M) at height one. Cells are
// recomputed from their presentations and each empty branch has an exact Gordan certificate.
#define main check_main
#include "../gcnine/check.cpp"
#undef main
struct Bound{int S,k;};
vector<Bound> kept(const vector<int>&R,const vector<int>&M){
  vector<Bound> b;for(auto&a:cuts(R,M)){int S=0;long long hi=-(1LL<<60);for(auto x:a)hi=max(hi,(long long)x);
    for(int e=0;e<n;e++)if(a[e]!=hi)S|=1<<e;b.push_back({S,(int)hi});}
  return b;
}
// rows of {x : y=x-lam*v lies in the cone over the bounds}, lam=(form L)/(r*h)
vector<Row> cone(int v,const Row&L,const vector<Bound>&bs,int h=1){
  vector<Row> out{L};
  auto put=[&](Row a,int gap){bool zero=true;for(int e=0;e<n;e++){a[e]=h*a[e]-gap*L[e];zero&=!a[e];}if(!zero)out.push_back(a);};
  for(auto&b:bs)put(bound(b.S,b.k),b.k-pc(v&b.S));
  for(int e=0;e<n;e++){Row a(n,0);a[e]=r;put(a,v>>e&1);}
  return out;
}
int main(int argc,char**argv){
  assert(argc==7);n=atoi(argv[3]);r=atoi(argv[4]);full=(1<<n)-1;int start=atoi(argv[5]),step=atoi(argv[6]);
  vector<string> L;{ifstream f(argv[1]);string s;while(f>>s)L.push_back(s);}
  vector<int> all;for(int x=0;x<=full;x++)if(pc(x)==r)all.push_back(x);
  ifstream f(argv[2]);string line;vector<string> pres;int cur=-1,num=0,good=0,stars=0;long apices=0,far=0;
  auto finish=[&]{
    if(cur<0||num++%step!=start)return;
    vector<char> B(full+1,0);assert(L[cur].size()==all.size());
    for(size_t j=0;j<all.size();j++)B[all[j]]=L[cur][j]=='1';
    vector<int> M=rankTable(B),none(full+1,n+1);vector<Bound> top=kept(M,none);
    vector<Row> A;for(int e=0;e<n;e++){Row a(n,0);a[e]=1;A.push_back(a);}
    for(auto&b:top)A.push_back(bound(b.S,b.k));
    vector<Z> x;assert(strictPoint(A,x));
    vector<vector<Row>> cells;vector<vector<Bound>> cb;vector<vector<int>> rg;
    for(auto&s:pres){
      istringstream q(s);int kind,side,k,a;vector<int> sets;q>>kind>>side>>k;while(q>>a)sets.push_back(a);
      assert(kind>=0&&kind<=2); // gammoids, P7 and its dual
      int R=side?n-r:r;vector<int> node=nodeBases(kind,sets.size());vector<char> G(full+1,0);bool any=false;
      for(int b=0;b<=full;b++)if(pc(b)==R){
        vector<int> lab;for(int e=0;e<n;e++)if(b>>e&1)lab.push_back(e);for(int z=0;z<k;z++)lab.push_back(n+z);
        for(int m:node){assert(pc(m)==R+k);vector<int> part;for(size_t j=0;j<sets.size();j++)if(m>>j&1)part.push_back(sets[j]);
          if(matchable(lab,part)){int c=side?full^b:b;assert(B[c]);G[c]=1;any=true;break;}}
      }
      assert(any);vector<int> RG=rankTable(G);cells.push_back(cuts(RG,M));cb.push_back(kept(RG,M));rg.push_back(RG);
    }
    bool star=true;
    for(int v:all)if(B[v]&&star)for(auto&b:top){
      int h=b.k-pc(v&b.S);if(h<2||!star)continue;
      Row l=bound(b.S,b.k);vector<vector<Row>> reg;
      for(size_t c=0;c<cb.size();c++){
        bool near=true;for(int S=1;S<=full;S++)if(pc(v&S)>rg[c][S]+1)near=false;
        if(!near)continue;
        vector<Bound> bs=cb[c];bs.insert(bs.end(),top.begin(),top.end());reg.push_back(cone(v,l,bs,h));
      }
      far++;if(!cover(cone(v,l,top,h),reg)){star=false;break;}
    }
    if(star){good++;stars++;return;}
    for(int v:all)if(B[v]){
      apices++;vector<vector<Row>> reg=cells;
      for(auto&b:top)if(b.k-pc(v&b.S)==1)reg.push_back(cone(v,bound(b.S,b.k),top));
      for(int e=0;e<n;e++)if(v>>e&1){Row a(n,0);a[e]=r;reg.push_back(cone(v,a,top));}
      for(size_t c=0;c<cb.size();c++)for(auto&b:cb[c])if(pc(v&b.S)==b.k+1){
        Row l=bound(b.S,b.k);for(auto&t:l)t=-t;vector<Bound> bs=cb[c];bs.insert(bs.end(),top.begin(),top.end());
        reg.push_back(cone(v,l,bs));}
      if(!cover(A,reg)){printf("FAIL %d apex %d\n",cur,v);return;}
    }
    good++;
  };
  while(getline(f,line)){
    if(line[0]==' '){pres.push_back(line);continue;}
    finish();pres.clear();istringstream q(line);string cnt,res;q>>cur>>cnt>>res;assert(res=="GC"||res=="NODES");
  }
  finish();printf("verified %d of %d shard %d/%d star %d ray %d far %ld apices %ld nodes %ld\n",good,num,start,step,stars,good-stars,far,apices,nodes);
}

// Full-dimensional regions {a_S<=u(S)<=b_S}, integral bounds, S nonempty subset of {1,2,3} (u4=-u1-u2-u3), that
// contain no point of (2Z)^3.  PART OF THE PROOF of Lemma 2 in zerorank_REPORT.md.  Exhaustive growth by chambers of the arrangement u(S) in Z.  Integers only.
#include <bits/stdc++.h>
using namespace std;
typedef array<int,14> R; // lower bounds a_1..a_7, upper bounds b_1..b_7
int dotS(int s,int x,int y,int z){return (s&1?x:0)+(s&2?y:0)+(s&4?z:0);}
int fl(int a,int q){return a>=0?a/q:-((-a+q-1)/q);}
// visit grid points in (1/q)Z^3 of the region scaled by q
template<class F> bool grid(const R&r,int q,F fn){for(int x=q*r[0];x<=q*r[7];x++)for(int y=max(q*r[1],q*r[2]-x);y<=min(q*r[8],q*r[9]-x);y++)
 for(int z=max({q*r[3],q*r[4]-x,q*r[5]-y,q*r[6]-x-y});z<=min({q*r[10],q*r[11]-x,q*r[12]-y,q*r[13]-x-y});z++)if(fn(x,y,z))return true;return false;}
// all vertices lie in (1/2)Z^3 since 3x3 minors of the normals are at most two in absolute value
R tight(const R&r){int lo[8],hi[8];fill(lo,lo+8,INT_MAX);fill(hi,hi+8,INT_MIN);grid(r,2,[&](int x,int y,int z){for(int s=1;s<8;s++){int v=dotS(s,x,y,z);lo[s]=min(lo[s],v);hi[s]=max(hi[s],v);}return false;});
 R t;for(int s=1;s<8;s++){t[s-1]=fl(lo[s],2);t[s+6]=-fl(-hi[s],2);}return t;}
R join(const R&a,const R&b){R t;for(int i=0;i<7;i++){t[i]=min(a[i],b[i]);t[i+7]=max(a[i+7],b[i+7]);}return t;} // smallest region containing both, if both tight
bool meets(const R&r){auto e=[](int a){return a+(a&1);};for(int x=e(r[0]);x<=r[7];x+=2)for(int y=e(max(r[1],r[2]-x));y<=min(r[8],r[9]-x);y+=2){int z=e(max({r[3],r[4]-x,r[5]-y,r[6]-x-y}));if(z<=min({r[10],r[11]-x,r[12]-y,r[13]-x-y}))return true;}return false;}
R shift(R r,int x,int y,int z){for(int s=1;s<8;s++){int v=dotS(s,x,y,z);r[s-1]+=v;r[s+6]+=v;}return r;}
R norm(const R&r){auto f=[](int a){return -(a-(a&1));};return shift(r,f(r[0]),f(r[1]),f(r[3]));}
int width(const R&r){int w=0;for(int i=0;i<7;i++)w=max(w,r[i+7]-r[i]);return w;}
// u_i and u_j,u_i+u_j: pairs of elements {i,j} of {1,2,3,4} by masks; u(S)=-u(complement)
array<int,2> iv(const R&r,int mask){if(mask&8){int c=15^mask;return {-r[c+6],-r[c-1]};}return {r[mask-1],r[mask+6]};}
int prism(const R&r){ // for some pair i,j the values (u_i,u_j) lie in a unit triangle without even corner
 for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){auto a=iv(r,1<<i),b=iv(r,1<<j),c=iv(r,1<<i|1<<j);if(a[1]-a[0]>1||b[1]-b[0]>1||c[1]-c[0]>1)continue;
  bool bad=false;for(int x=a[0];x<=a[1];x++)for(int y=b[0];y<=b[1];y++)if(x+y>=c[0]&&x+y<=c[1]&&!(x&1)&&!(y&1))bad=true;if(!bad)return 1;}
 return 0;}
int main(int ac,char**av){const int L=atoi(av[1]);
 // chambers in [0,1)^3: generic points with denominator 32
 set<R> ch;for(int x=1;x<32;x++)for(int y=1;y<32;y++)for(int z=1;z<32;z++){R r;bool g=true;for(int s=1;s<8;s++){int v=dotS(s,x,y,z);if(v%32==0){g=false;break;}r[s-1]=fl(v,32);r[s+6]=r[s-1]+1;}if(g)ch.insert(r);}
 for(auto&c:ch)assert(tight(c)==c);
 set<R> seen;vector<R> q;for(auto&c:ch)for(int k=0;k<8;k++){R r=norm(shift(c,k&1,k>>1&1,k>>2&1));if(!meets(r)&&seen.insert(r).second)q.push_back(r);}
 size_t start=q.size();long longer=0,bad=0;set<R> maxi;int wb=0;
 for(size_t i=0;i<q.size();i++){R r=q[i];bool mx=true;
  for(int x=r[0]-1;x<=r[7];x++)for(int y=r[1]-1;y<=r[8];y++)for(int z=r[3]-1;z<=r[10];z++)for(auto&c0:ch){R c=shift(c0,x,y,z);
    bool touch=true,in=true;for(int s=0;s<7;s++){if(c[s]>r[s+7]||c[s+7]<r[s])touch=false;if(c[s]<r[s]||c[s+7]>r[s+7])in=false;}if(!touch||in)continue;
    R t=join(r,c);if(meets(t))continue;mx=false;t=tight(t);assert(!meets(t));
    if(width(t)>L){longer++;if(!prism(t))bad++;continue;}
    t=norm(t);if(seen.insert(t).second)q.push_back(t);}
  if(mx)maxi.insert(r);}
 long np=0;for(auto&r:seen)if(!prism(r)){np++;wb=max(wb,width(r));}
 printf("chambers per unit cube %zu, starting regions %zu\n",ch.size(),start);
 printf("regions of width at most %d: %zu, in a prism %zu, others %ld with width at most %d\n",L,seen.size(),seen.size()-np,np,wb);
 printf("larger regions reached in one step %ld, not in a prism %ld\n",longer,bad);
 // maximal regions up to permutations of the four coordinates, sign and translation by even vectors
 set<vector<R>> orb;map<string,int> types;for(auto&r:maxi){if(prism(r)&&width(r)>=L-1)continue;vector<R> o;array<int,4> p{0,1,2,3};do for(int sg=0;sg<2;sg++){R t;for(int s=1;s<8;s++){int mk=0;for(int i=0;i<3;i++)if(s>>i&1)mk|=1<<p[i];auto v=iv(r,mk);if(sg)v={-v[1],-v[0]};t[s-1]=v[0];t[s+6]=v[1];}o.push_back(norm(t));}while(next_permutation(p.begin(),p.end()));sort(o.begin(),o.end());o.erase(unique(o.begin(),o.end()),o.end());if(!orb.insert(o).second)continue;
  R t=o[0];int n=0;grid(t,1,[&](int,int,int){n++;return false;});printf("maximal: widths of u1,u2,u3,u4 %d %d %d %d, of pairs %d %d %d, integral points %d, prism %d, bounds",t[7]-t[0],t[8]-t[1],t[10]-t[3],t[13]-t[6],t[9]-t[2],t[11]-t[4],t[12]-t[5],n,prism(t));for(int s=0;s<7;s++)printf(" [%d,%d]",t[s],t[s+7]);puts("");}
 printf("maximal bounded types %zu\n",orb.size());
 if(ac>2){FILE*f=fopen(av[2],"w");assert(f);for(auto&r:seen){fprintf(f,"%d",prism(r));for(int x:r)fprintf(f," %d",x);fprintf(f,"\n");}fclose(f);} // used by ../shapes
}

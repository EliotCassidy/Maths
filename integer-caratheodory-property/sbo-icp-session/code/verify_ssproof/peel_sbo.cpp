// strict SBO and matroid test for all pairs of bases (own backtracking). input: n k masks ; args: part parts
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std; typedef unsigned u;
static vector<char> in; static u A,B,d[32]; static int m; static u SX[1<<12],SY[1<<12];
static bool rec(int k,u free_){ // SX/SY[0..2^k) : subsets of d[0..k) and their images
  if(k==m) return true;
  for(u c=free_;c;c&=c-1){u y=c&-c; bool ok=true; int N=1<<k;
    for(int i=0;i<N&&ok;i++){u X=SX[i]|d[k],Y=SY[i]|y; ok=in[(A&~X)|Y]&&in[(B&~Y)|X]; SX[N+i]=X; SY[N+i]=Y;}
    if(ok&&rec(k+1,free_&~y)) return true;}
  return false;}
int main(int c,char**v){int n,k; if(scanf("%d %d",&n,&k)!=2) return 1; vector<u> M(k); in.assign(1u<<n,0); for(auto&x:M){if(scanf("%u",&x)!=1) return 1; in[x]=1;}
  int part=atoi(v[1]),parts=atoi(v[2]); long np=0,bad=0,ex=0;
  for(int i=0;i<k;i++) if(i%parts==part) for(int j=0;j<k;j++) if(i!=j){A=M[i];B=M[j];
    for(u a=A&~B;a;a&=a-1){bool f=false; for(u b=B&~A;b&&!f;b&=b-1) f=in[(A^(a&-a))|(b&-b)]; ex+=!f;}
    if(j<i) continue; m=0; for(u a=A&~B;a;a&=a-1) d[m++]=a&-a; SX[0]=SY[0]=0; np++; bad+=!rec(0,B&~A);}
  printf("%ld %ld %ld\n",np,ex,bad);}

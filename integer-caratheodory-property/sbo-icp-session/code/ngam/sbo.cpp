// exact strict SBO test. stdin: lines "n k B1..Bk" ; prints for each line: matroid? SBO? (all unordered pairs of bases, all bijections by backtracking,
// all subsets, both sides)
#include <cstdio>
#include <vector>
#include <unordered_set>
using namespace std; typedef unsigned U;
static vector<char> is; static int d; static U A,B; static int x[32],y[32],s[32]; static U X[1<<16],Y[1<<16];
static bool rec(int k,U used){ if(k==d) return true;
  for(int j=0;j<d;j++) if(!(used>>j&1)){ s[k]=j; bool ok=true; int N=1<<k; for(int m=0;m<N&&ok;m++){ U a=X[m]|1u<<x[k], b=Y[m]|1u<<y[j]; X[N+m]=a; Y[N+m]=b; if(!is[(A&~a)|b]||!is[(B&~b)|a]) ok=false; }
    if(ok&&rec(k+1,used|1u<<j)) return true; } return false; }
int main(){ int n,k; while(scanf("%d %d",&n,&k)==2){ vector<U> L(k); is.assign(1u<<n,0); for(auto&b:L){ if(scanf("%u",&b)!=1) return 1; is[b]=1; }
  bool mat=true; long pairs=0,bad=0; for(U a:L) for(U b:L){ if(!mat) break; for(int i=0;i<n&&mat;i++) if((a&~b)>>i&1){ bool f=false; for(int j=0;j<n&&!f;j++) if((b&~a)>>j&1) f=is[(a^1u<<i)|1u<<j]; mat=f; } }
  if(mat) for(int i=0;i<k;i++) for(int j=0;j<i;j++){ A=L[i];B=L[j]; d=0; int e=0; for(int q=0;q<n;q++){ if((A&~B)>>q&1) x[d++]=q; if((B&~A)>>q&1) y[e++]=q; } X[0]=Y[0]=0; pairs++; if(!rec(0,0)) bad++; }
  printf("n %d bases %d matroid %d SBO %d pairs %ld bad %ld\n",n,k,mat,mat&&!bad,pairs,bad); fflush(stdout); } }

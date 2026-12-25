// Strict SBO check. stdin: n k b1 ... bk (bases as bitmasks). Output: "SBO" / "NOTSBO A B" / "NOTMATROID".
#include <cstdio>
#include <vector>
#include <cstdint>
using namespace std;
static vector<char> isB; static int n;
static int d[32], c[32], r, sig[32]; static bool used[32]; static uint32_t A_, B_;
static bool rec(int j){
  if(j==r) return true;
  for(int t=0;t<r;t++) if(!used[t]){
    sig[j]=t; bool ok=true;
    // all subsets X of {0..j} containing j
    for(uint32_t s=0; s<(1u<<j) && ok; s++){
      uint32_t mx=1u<<d[j], my=1u<<c[t];
      for(int i=0;i<j;i++) if(s>>i&1){ mx|=1u<<d[i]; my|=1u<<c[sig[i]]; }
      if(!isB[(A_&~mx)|my] || !isB[(B_&~my)|mx]) ok=false;
    }
    if(ok){ used[t]=true; if(rec(j+1)) return true; used[t]=false; }
  }
  return false;
}
int main(){
  int k; if(scanf("%d %d",&n,&k)!=2) return 1; vector<uint32_t> bs(k);
  isB.assign(1u<<n,0); for(int i=0;i<k;i++){ scanf("%u",&bs[i]); isB[bs[i]]=1; }
  // basis exchange
  for(int i=0;i<k;i++) for(int j=0;j<k;j++){ uint32_t A=bs[i],B=bs[j];
    for(int a=0;a<n;a++) if((A>>a&1)&&!(B>>a&1)){ bool f=false;
      for(int b=0;b<n;b++) if((B>>b&1)&&!(A>>b&1)&&isB[(A&~(1u<<a))|(1u<<b)]){f=true;break;}
      if(!f){ printf("NOTMATROID\n"); return 0; } } }
  for(int i=0;i<k;i++) for(int j=i+1;j<k;j++){ A_=bs[i]; B_=bs[j]; r=0; int rc=0;
    for(int e=0;e<n;e++){ if((A_>>e&1)&&!(B_>>e&1)) d[r++]=e; if((B_>>e&1)&&!(A_>>e&1)) c[rc++]=e; }
    for(int t=0;t<r;t++) used[t]=false;
    if(!rec(0)){ printf("NOTSBO %u %u\n",A_,B_); return 0; } }
  printf("SBO\n"); return 0; }

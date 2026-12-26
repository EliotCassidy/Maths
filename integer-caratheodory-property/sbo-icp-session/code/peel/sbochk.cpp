// strict SBO + base exchange test of one matroid. stdin: n k B1..Bk (masks). argv: part parts. Exhaustive over ordered index pairs i>j with i%parts==part.
#include <cstdio>
#include <vector>
#include <cstdlib>
using namespace std; static int n,d[20],c[20],K; static vector<char> b; static int X[1<<16],Y[1<<16],A,B;
static bool rec(int i,int used,int cnt){ if(i==K) return true; for(int j=0;j<K;j++) if(!(used>>j&1)){ bool ok=true; for(int s=0;s<cnt&&ok;s++){ int x=X[s]|1<<d[i],y=Y[s]|1<<c[j]; if(!b[(A&~x)|y]||!b[(B&~y)|x]) ok=false; X[cnt+s]=x; Y[cnt+s]=y; } if(ok&&rec(i+1,used|1<<j,2*cnt)) return true; } return false; }
int main(int argc,char**v){ int k,part=atoi(v[1]),parts=atoi(v[2]); if(scanf("%d %d",&n,&k)!=2) return 1; vector<int> L(k); b.assign(1<<n,0); for(int&x:L){ if(scanf("%d",&x)!=1) return 1; b[x]=1; } long np=0; bool mat=true;
  for(int i=0;i<k;i++) if(i%parts==part) for(int j=0;j<k;j++) if(j!=i){ A=L[i];B=L[j]; int D=A&~B,E=B&~A; K=0; int q=0; for(int x=0;x<n;x++){ if(D>>x&1) d[K++]=x; if(E>>x&1) c[q++]=x; } for(int s=0;s<K;s++){ bool ok=false; for(int t=0;t<K&&!ok;t++) ok=b[(A^(1<<d[s]))|1<<c[t]]; if(!ok) mat=false; } if(j<i){ X[0]=Y[0]=0; np++; if(!rec(0,0,1)){ printf("NOT SBO %d %d\n",A,B); return 0; } } }
  printf("part %d/%d bases %d pairs %ld exchange %s SBO ok\n",part,parts,k,np,mat?"ok":"FAILS"); }

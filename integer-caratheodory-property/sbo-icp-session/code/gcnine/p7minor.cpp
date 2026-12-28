// Print 1 for each nine-point rank-four type with a P7 or P7* minor, else 0. In an SBO matroid
// a seven-point rank-three minor whose non-bases are five triples meeting in at most one point
// is P7 (p7.py), and P7* minors are P7 minors of the dual.
#include <cstdio>
#include <iostream>
#include <string>
#include <vector>
#include <bitset>
using namespace std; int pc(int x){return __builtin_popcount(x);}
bool test(const vector<char>&in,int r){ // family on 512 masks, rank r
 for(int C=0;C<512;C++) if(pc(C)==r-3) for(int X=0;X<512;X++) if(pc(X)==7&&!(X&C)){
  vector<int> nb;for(int t=X;t;t=(t-1)&X) if(pc(t)==3&&!in[t|C]) nb.push_back(t);
  if(nb.size()!=5) continue; bool ok=true;
  for(int i=0;i<5;i++)for(int j=0;j<i;j++) if(pc(nb[i]&nb[j])>1) ok=false;
  if(ok) return true;}
 return false;}
int main(){string s;vector<int>F;for(int x=0;x<512;x++)if(pc(x)==4)F.push_back(x);
 while(cin>>s){vector<char>a(512),b(512);for(int j=0;j<126;j++)if(s[j]=='1')a[F[j]]=1,b[511^F[j]]=1;puts(test(a,4)||test(b,5)?"1":"0");}}

// Print 1 for each nine-point rank-four type violating Ingleton's inequality, else 0.
// A violation shows that the matroid is not linearly representable, hence no gammoid.
// Restrict to disjoint pairs X1..X4, and to X1,...,X4 of size at most two.
#include <cassert>
#include <cstdio>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
int main(){
 vector<int> F,P;for(int x=0;x<512;x++){int c=__builtin_popcount(x);if(c==4)F.push_back(x);if(c==1||c==2)P.push_back(x);}
 string s;
 while(cin>>s){
  assert(s.size()==126);int r[512]{};
  for(int j=0;j<126;j++)if(s[j]=='1')for(int a=0;a<512;a++)r[a]=max(r[a],__builtin_popcount(a&F[j]));
  bool bad=false;
  for(int a:P)for(int b:P)if(!bad&&a<b&&!(a&b))for(int c:P)if(!bad&&!(c&(a|b)))for(int d:P)if(c<d&&!(d&(a|b|c)))
   if(r[a]+r[b]+r[a|b|c]+r[a|b|d]+r[c|d]>r[a|b]+r[a|c]+r[a|d]+r[b|c]+r[b|d]){bad=true;break;}
  puts(bad?"1":"0");
 }
}

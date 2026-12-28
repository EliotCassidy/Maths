#define main unused_split
#include "../onesided/split.cpp"
#undef main
#include <cassert>
int main(){
 n=9;
 t1.assign(512,0); t2=t1;
 int count=0, product=0, cut=0, rigid=0;
 string line;
 while(cin>>line){
  assert(line.size()==126);
  V B;
  int i=0;
  for(U x=0;x<512;x++) if(__builtin_popcount(x)==4 && line[i++]=='1') B.push_back(x);
  count++;
  assert(sbo(B));
  if(!seps(B).empty()){product++; continue;}
  bool reducible=false;
  for(auto [S,k]:splits(B)){
   V low,high;
   for(U b:B){
    int h=__builtin_popcount(b&S);
    if(h<=k) low.push_back(b);
    if(h>=k) high.push_back(b);
   }
   if(sbo(low)&&sbo(high)){reducible=true;break;}
  }
  if(reducible){cut++;continue;}
  rigid++;
  cout<<line<<'\n';
 }
 cerr<<"SBO "<<count<<" product "<<product<<" cut "<<cut<<" rigid "<<rigid<<endl;
}

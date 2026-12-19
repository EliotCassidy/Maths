// Quotient by all row permutations; sorting the resulting columns handles column permutations.
#include <cstdio>
#include <algorithm>
#include <map>
#include <array>
using namespace std;
int main(){
    int n,r[8],p[8];
    using A=array<int,8>;
    map<pair<int,A>,pair<A,int>> classes;
    while(scanf("%d",&n)==1){
        A a={},best={};
        for(int i=0;i<n;++i){if(scanf("%d",r+i)!=1)return 1;a[i]=r[i];p[i]=i;}
        do{
            A cols={};
            for(int i=0;i<n;++i)for(int j=0;j<n;++j)
                cols[j]=2*cols[j]+((r[p[i]]>>j)&1);
            sort(cols.begin(),cols.begin()+n);
            if(cols>best)best=cols;
        }while(next_permutation(p,p+n));
        auto &res=classes[{n,best}];
        res.first=a; ++res.second;
    }
    for(auto &kv:classes){
        printf("%d",kv.second.second);
        for(int i=0;i<kv.first.first;++i)printf(" %d",kv.second.first[i]);puts("");
    }
}

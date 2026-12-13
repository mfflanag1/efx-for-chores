// Independent Burnside count of the terminal alphabet for one inactive agent.
// c++ -std=c++17 -O3 inactive_burnside.cpp -o inactive_burnside
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <stdexcept>
#include <vector>
using namespace std;
using Number=uint64_t;
using Poly=array<Number,15>;
using Perm=array<int,5>;
using Code=pair<vector<int>,vector<int>>;
int pop(int x){return __builtin_popcount(x);}
void check(bool b){if(!b)throw runtime_error("domain count invariant");}
vector<int> shape(Perm p,int support){
    vector<int> out;
    while(support){
        int len=0;
        for(int i=__builtin_ctz(support);support>>i&1;i=p[i]){
            len++;support^=1<<i;
        }
        out.push_back(len);
    }
    sort(out.begin(),out.end());return out;
}
struct Test{int set,need;};
// Hall inequalities for the target group only, with given demand per member.
// A fixed multiset gives equal multiplicities to all labels of a cycle.
struct Count{
    vector<vector<int>> cell;
    vector<Poly> suffix;
    Poly total{};
    int bound;
    void walk(int pos,int n,const Test *a,int size){
        if(size==0){
            for(int d=0;d+n<=bound;d++)total[n+d]+=suffix[pos][d];
            return;
        }
        for(int j=pos;j<int(cell.size());j++){
            int next=n+int(cell[j].size());if(next>bound)continue;
            Test reduced[31];int q=0;bool valid=true;
            for(int i=0;i<size;i++){
                auto t=a[i];
                for(int x:cell[j])t.need-=bool(x&t.set);
                if(t.need>bound-next){valid=false;break;}
                if(t.need>0)reduced[q++]=t;
            }
            if(valid)walk(j,next,reduced,q);
        }
    }
    Poly operator()(Perm p,int group,int demand,int limit){
        bound=limit;
        bool seen[32]{};
        for(int m=1;m<31;m++)if((m&group)&&!seen[m]){
            vector<int> orbit;int x=m;
            do{
                seen[x]=true;orbit.push_back(x);
                int y=0;for(int j=0;j<5;j++)if(x>>j&1)y|=1<<p[j];
                x=y;
            }while(x!=m);
            cell.push_back(orbit);
        }
        // For the double-demand complement, omit masks meeting the first group.
        if(demand==2)cell.erase(remove_if(cell.begin(),cell.end(),[group](const vector<int>& v){
            return (v[0]&~group)!=0;
        }),cell.end());
        sort(cell.begin(),cell.end(),[group](const auto& a,const auto& b){
            return pop(a[0]&group)>pop(b[0]&group);
        });
        suffix.resize(cell.size()+1);suffix.back()[0]=1;
        for(int j=int(cell.size())-1;j>=0;j--){
            int step=int(cell[j].size());
            suffix[j]=suffix[j+1];
            for(int d=step;d<=bound;d++)suffix[j][d]+=suffix[j][d-step];
        }
        Test init[31];int size=0;
        for(int s=group;s;s=(s-1)&group)init[size++]={s,demand*pop(s)};
        walk(0,0,init,size);
        return total;
    }
};
int main(){
    Number grand=0,labelled=0;
    for(int r:{0,2,3,4,5}){
        // r=0 has one group consisting of all active agents.
        int first=(r==0?31:(1<<r)-1),second=first^31;
        Perm p={0,1,2,3,4};int order=0;
        map<Code,pair<Perm,int>> types;
        do{
            int image=0;for(int i=0;i<5;i++)if(first>>i&1)image|=1<<p[i];
            if(image!=first)continue;
            auto &v=types[{shape(p,first),shape(p,second)}];
            v.first=p;v.second++;order++;
        }while(next_permutation(p.begin(),p.end()));
        int lo=r?11:5,hi=r?9+r:10;
        Number sums[15][6]{},raw[15][6]{};
        for(auto &it:types){
            Perm perm=it.second.first;int mult=it.second.second;
            Poly A=Count{}(perm,first,1,r?2*r-1:10);
            Poly B=Count{}(perm,second,2,r?10-r:0);
            for(int m=lo;m<=hi;m++)for(int z=0;z<=5;z++)
            for(int u=r?m+r-10:m-z;u<=(r?2*r-1:m-z);u++){
                int v=m-z-u;if(v<0)continue;
                Number ways=A[u]*B[v];
                sums[m][z]+=ways*mult;
                if(is_sorted(perm.begin(),perm.end()))raw[m][z]=ways;
            }
        }
        for(int m=lo;m<=hi;m++){
            cout<<r<<" "<<m;
            for(int z=0;z<=5;z++){
                check(sums[m][z]%order==0);
                Number orbits=sums[m][z]/order;
                grand+=orbits;labelled+=raw[m][z];
                cout<<" "<<orbits;
            }
            cout<<endl;
        }
    }
    cout<<"orbits "<<grand<<" labelled "<<labelled<<endl;
}

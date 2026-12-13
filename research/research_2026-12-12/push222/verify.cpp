// Full proof checker for positive three-type allocations.
// Reads only a population and a witness stream, never generator output logs.
// C++17. Multiplication in interval and cost tests is bounded by the input caps.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using Counts=array<int,7>;
struct End {int x,y;};
struct Record{uint64_t key;End lo,hi;};
struct Lift{Counts start;int free;};
int n,profile[3],owners[16];
long long comparisons=0,queries=0,emptybases=0,nkeys=0,renamings=0;
vector<vector<Lift>> table;
void insist(bool ok,const char *reason){if(!ok)throw runtime_error(reason);}
bool lt(End a,End b){return a.x*b.y<a.y*b.x;}
int residue(const Counts &x){int k=0;for(int u:x)k=k*n+(u%n);return k;}
uint64_t encode(int f,Counts v){uint64_t key=f;for(int x:v)key=key*64+x;return key;}
Record parse(string line){
    istringstream in(line);
    int f;End a,b;
    insist(bool(in>>f>>a.x>>a.y>>b.x>>b.y),"header");
    insist(0<=f&&f<8&&a.x>=1&&a.x<=256&&a.y>=1&&a.y<=256&&b.x>=1&&b.x<=256&&b.y>=0&&b.y<=256,"header range");
    insist(a.x>=2*a.y&&lt(a,b),"endpoints");
    int cnt[16][3]={},sz[16]={};Counts v{};
    string w;
    for(int i=0;i<n;i++){
        insist(bool(in>>w)&&!w.empty()&&w.size()<256,"owner count");
        sz[i]=int(w.size());
        for(char c:w){
            int mask=c-'0';insist(mask>=0&&mask<=6,"digit");
            v[mask]++;
            for(int t=0;t<3;t++)cnt[i][t]+=(mask>>t)&1;
        }
    }
    insist(!(in>>w),"trailing fields");
    insist(v[0]<n&&*max_element(v.begin(),v.end())<4*n,"inventory range");
    for(End r:{a,b})for(int t=0;t<3;t++){
        int floor=10000000,need=0;
        for(int i=0;i<n;i++){
            int u=cnt[i][t],vhigh=sz[i]-u,val=u*r.y+vhigh*r.x;
            floor=min(floor,val);
            if(owners[i]==t){
                if(vhigh)need=max(need,val-r.x);
                if(u||((f>>t)&1))need=max(need,val-r.y);
            }
        }
        insist(need<=floor,"removal or unit inequality");
        comparisons++;
    }
    return {encode(f,v),a,b};
}
void install(uint64_t key){
    nkeys++;
    Counts v;
    for(int i=6;i>=0;i--){v[i]=int(key%64);key/=64;}
    array<int,3> p={0,1,2};
    do{
        bool allowed=true;
        for(int t=0;t<3;t++)if(profile[t]!=profile[p[t]])allowed=false;
        if(!allowed)continue;
        auto shift=[&](int mask){
          int m=0;for(int t=0;t<3;t++)if((mask>>t)&1)m|=1<<p[t];return m;
        };
        Counts r;
        for(int j=0;j<7;j++)r[shift(j)]=v[j];
        int free=0,g=shift(int(key));
        for(int j=1;j<7;j++)if((j&g)==j)free|=1<<j;
        int idx=residue(r);
        for(int &z:r)z/=n;
        table[idx].push_back({r,free});
        renamings++;
    }while(next_permutation(p.begin(),p.end()));
}
// Prove coverage of a product of integer intervals. A set bit indicates a
// coordinate with no upper bound. Unset bits are fixed at their lower bound.
// Pick any certificate covering the corner. For a point it misses there must
// be a first non-extendible free coordinate i on which the point is larger.
// Fix preceding such coordinates, increment i, and recurse on that region.
void prove(const vector<Lift>& L,Counts &lower,int free){
    queries++;
    int best=-1,width=7;
    for(const Lift& c:L){
        bool hit=true;
        for(int i=1;i<7;i++){
            int d=lower[i]-c.start[i];
            if(d<0||(d>0&&!(c.free&(1<<i)))){hit=false;break;}
        }
        if(hit){
            int bad=free&~c.free;
            if(!bad)return;
            int w=__builtin_popcount(unsigned(bad));
            if(w<width){width=w;best=bad;}
        }
    }
    if(best<0){
        cerr<<"uncovered quotients";for(int z:lower)cerr<<" "<<z;cerr<<endl;
        throw runtime_error("missing corner");
    }
    for(int i=1;i<=6;i++)if(best&(1<<i)){
        insist(lower[i]<=3,"bad recursion");
        lower[i]++;
        prove(L,lower,free);
        lower[i]--;
        free^=1<<i;
    }
}
int main(int argc,char**argv){
    if(argc!=2||string(argv[1]).size()!=3)return 2;
    for(int j=0;j<3;j++){
       int k=profile[j]=argv[1][j]-'0';
       insist(k>=2&&k<=9&&n+k<=12,"profile");
       for(int i=0;i<k;i++)owners[n++]=j;
    }
    int N=1;for(int j=0;j<7;j++)N*=n;
    table.resize(N);
    ios::sync_with_stdio(false);
    vector<Record> records;
    string line;
    while(getline(cin,line))records.push_back(parse(line));
    insist(cin.eof(),"read error");
    sort(records.begin(),records.end(),[](const Record& a,const Record& b){
        return a.key!=b.key?a.key<b.key:lt(a.lo,b.lo);
    });
    for(size_t i=0;i<records.size();){
        auto key=records[i].key;
        End r={2,1};
        while(i<records.size()&&records[i].key==key){
            insist(!lt(r,records[i].lo),"gap");
            if(lt(r,records[i].hi))r=records[i].hi;
            i++;
        }
        insist(!r.y,"no infinite endpoint");
        install(key);
    }
    for(int k=0;k<N;k++){
        int s=0,u=k;Counts v;
        for(int j=6;j>=0;j--){s+=v[j]=u%n;u/=n;}
        if(s<n){
           // Hand lemma for the single quotient vector 0: at most one
           // residual item per owner, then any full expensive rounds.
           table[k].push_back({{},0});emptybases++;
        }
        Counts q{};
        try{prove(table[k],q,126);}
        catch(...){cerr<<"residues";for(int z:v)cerr<<" "<<z;cerr<<endl;throw;}
    }
    cout<<"population "<<argv[1]<<"\nintervals "<<records.size()<<"\nkeys "<<nkeys
        <<"\npermuted_keys "<<renamings<<"\nendpoint_row_checks "<<comparisons
        <<"\nresidues "<<N<<"\ntrivial_origins "<<emptybases<<"\nregions "<<queries<<"\nPASS\n";
}

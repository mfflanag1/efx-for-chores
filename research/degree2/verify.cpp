// Read a decompressed witness stream. No matching code or proposal routines.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
using namespace std;
using Count = uint64_t;
void check(bool b){if(!b)throw runtime_error("rejected certificate");}
int bits(int x){return __builtin_popcount(static_cast<unsigned>(x));}
Count binomial(int n,int k){
    Count c=1;
    for(int j=1;j<=k;j++)c=c*(n+1-j)/j;
    return c;
}
struct Board {
    int k, v, size, last;
    int item[13]{}, deg[5]{}, surplus[32]{}, owner[13]{};
    Count raw=0,kept=0,quad=0,tests=0,bounds=0,runs=0,remaining=0;
    string word;
    Board(int agents,int items):k(agents),v(items),size(2*k+3),last(min(30,(1<<k)-1)){
        for(int j=0;j<v;j++)item[j]=1;
        deg[0]=v;
    }
    // Iterative lexicographic successor updating the column degrees.
    bool advance(){
        int j=v-1;
        while(j>=0 && item[j]==last)--j;
        if(j<0)return false;
        int next=item[j]+1;
        for(int i=0;i<k;i++){
            deg[i]+=(v-j)*((next>>i)&1)-((item[j]>>i)&1)-(v-1-j)*((last>>i)&1);
        }
        fill(item+j,item+v,next);
        return true;
    }
    bool admissible(){
        for(int i=1;i<k;i++)if(deg[i-1]>deg[i])return false;
        if(__builtin_popcount(labelset())<k+1)return false;
        for(int a=1;a<(1<<k);a++){
            int internal=0;
            for(int j=0;j<v;j++)internal+=!(item[j]&a);
            int b=k-bits(a);
            surplus[a]=v-internal-bits(a);
            if(surplus[a]<1||internal>2*b+1)return false;
            if((b==1||b==2)&&internal>=2*b)return false;
        }
        return true;
    }
    void witness(){
        ++kept;
        if(!remaining){
            check(bool(cin>>remaining>>word)&&remaining>0);
            ++runs;
            if(word!="Q"){
                check(int(word.size())==size);
                int length[5]{};
                for(int j=0;j<size;j++){
                    owner[j]=word.at(j)-'0';
                    check(0<=owner[j]&&owner[j]<k);
                    ++length[owner[j]];
                }
                for(int i=0;i<k;i++)check(length[i]==2||length[i]==3);
            }
        }
        --remaining;
        if(word=="Q"){
            check(v==k+5 && (k==4||k==5));
            uint32_t good=(1u<<k)-1;
            for(int a=1;a<(1<<k)-1;a++)if(surplus[a]<6)good&=~uint32_t(a);
            check(__builtin_popcount(good)>=2);
            // If the removed group of two has only internal items, all
            // three of its labels must be distinct by the eight-label test.
            if(k==4)check(__builtin_popcount(labelset())==5);
            cout<<"redirect";
            for(int j=0;j<v;j++)cout<<' '<<item[j];
            cout<<'\n';
            ++quad;
            return;
        }
        for(int i=0;i<k;i++)for(int low=0;low<=1;low++){
            int cost[5]{};
            for(int j=0;j<size;j++)cost[owner[j]]+=low+1-((item[j]>>i)&1);
            for(int j=0;j<size;j++)if(owner[j]==i){
                int left=cost[i]-(low+1-((item[j]>>i)&1));
                check(left<=2*low+1);
                ++bounds;
                for(int other=0;other<k;other++)if(other!=i){
                    check(left<=cost[other]);
                    ++tests;
                }
            }
        }
    }
    uint32_t labelset()const{
        uint32_t set=0;
        for(int j=0;j<v;j++)set|=1u<<item[j];
        return set;
    }
    void audit(){
        do{
            ++raw;
            if(admissible())witness();
        }while(advance());
        check(raw==binomial(v+last-1,v)&&remaining==0);
        check(bounds==2*size*(kept-quad)&&tests==bounds*(k-1));
        cout<<"k "<<k<<" v "<<v<<" raw "<<raw<<" kept "<<kept<<" words "<<kept-quad
            <<" Q "<<quad<<" runs "<<runs<<" comparisons "<<tests<<" external "<<bounds<<endl;
    }
};
int main(){
    ios::sync_with_stdio(false);cin.tie(nullptr);
    try{
        Count raw=0,kept=0,quad=0,tests=0,bounds=0,runs=0;
        for(auto [k,v]:{pair{3,7},pair{4,8},pair{4,9},pair{5,9},pair{5,10}}){
            Board b(k,v);b.audit();
            raw+=b.raw;kept+=b.kept;quad+=b.quad;tests+=b.tests;bounds+=b.bounds;runs+=b.runs;
        }
        string extra;
        check(!(cin>>extra)&&cin.eof()&&!cin.bad());
        cout<<"totals raw "<<raw<<" kept "<<kept<<" words "<<kept-quad<<" Q "<<quad
            <<" runs "<<runs<<" comparisons "<<tests<<" external "<<bounds<<"\nPASS\n";
    }catch(const exception& e){cerr<<e.what()<<'\n';return 1;}
}

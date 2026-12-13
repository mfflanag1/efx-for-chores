// Compare proof.hpp's gap validator with literal item deletions at both endpoints.
#include "../one/proof.hpp"
#include <random>
using namespace std;
int trials=0,accepted=0;
bool literal(const W &m,const W &o,int live,int H,bool unit){
    W items=m,owners=o;
    for(int i=0;i<5;i++)if(live>>i&1){
        items+=char(H);owners+=char(i);
    }
    for(int i=0;i<6;i++)for(int low=0;low<=1;low++){
        int v[6]{};
        for(int j=0;j<int(items.size());j++)v[int(owners[j])]+=items[j]>>i&1?low:low+1;
        int best=*min_element(v,v+6);
        if(i<5&&unit&&v[i]-low>best)return false;
        for(int j=0;j<int(items.size());j++)if(owners[j]==i)
            if(v[i]-(items[j]>>i&1?low:low+1)>best)return false;
    }
    return true;
}
void compare(const W &m,const W &o,int live,int H){
    for(bool unit:{false,true}){
        bool actual=true;
        try{validate(m,live,H,unit,o);}catch(const runtime_error&){actual=false;}
        if(actual!=literal(m,o,live,H,unit))throw runtime_error("endpoint mismatch");
        trials++;accepted+=actual;
    }
}
int main(){
    compare("","",0,0);
    for(int x=0;x<31;x++)for(int i=0;i<6;i++){
        W m(1,char(x)),o(1,char(i));compare(m,o,0,0);
        for(int y=0;y<31;y++)for(int j=0;j<6;j++)compare(m+char(y),o+char(j),0,0);
    }
    mt19937 rng(20261212);
    for(int H=0;H<32;H++)for(int live=0;live<32;live++)if((live&H)==live){
        compare("","",live,H);
        for(int n=1;n<=20-pop(live);n++)for(int round=0;round<12;round++){
            W items,owners;
            for(int j=0;j<n;j++){
                items+=char(rng()%31);
                owners+=char(round%2?j%6:rng()%6);
            }
            compare(items,owners,live,H);
        }
    }
    cout<<"Comparisons "<<trials<<" accepted "<<accepted<<" rejected "<<trials-accepted<<" PASS\n";
}

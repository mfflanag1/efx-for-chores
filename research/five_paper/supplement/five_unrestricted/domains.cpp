// Optional domain regeneration. The verifier review/audit.cpp works independently.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
vector<array<int,32>> permutations;
vector<int> alphabet;
array<int,32> split{};
ofstream seed("seed"), remains("remains"), batches("batches.in");

bool minimal(const string &w){
    int one=0,two=0,three=0;
    for(char c:w){
        int s=split[c-'A'];
        three|=two&s;
        two|=one&s;
        one|=s;
    }
    if(two!=1023)return false;
    for(char c:w)if(!(split[c-'A'] & ~three))return false;
    return true;
}
bool canonical(const string &w){
    for(const auto &p:permutations){
        string z=w;
        for(char &c:z)c='A'+p[c-'A'];
        sort(z.begin(),z.end());
        if(z<w)return false;
    }
    return true;
}
// For a candidate active subset U, discard every item whose mask is not
// contained in U. A matching saturating U plus enough items for padding
// is necessary and sufficient. Bit s of dp records a covered agent set s.
bool has_batch(const string &w){
    if(w.size()<5)return false;
    constexpr uint32_t without[]={0x55555555,0x33333333,0x0f0f0f0f,0x00ff00ff,0x0000ffff};
    for(int u=31;u>=0;--u){
        int available=0;
        uint32_t dp=1;
        for(char c:w){
            int mask=c-'A';
            if(mask & ~u)continue;
            ++available;
            uint32_t before=dp;
            for(int j=mask;j;j&=j-1){
                int i=__builtin_ctz(j);
                dp|=(before&without[i])<<(1<<i);
            }
        }
        if(available>=5 && ((dp>>u)&1))return true;
    }
    return false;
}
void visit(string &w,int start,int left,bool still_possible){
    if(!left){
        if(minimal(w) && canonical(w))seed<<w<<'\n';
        if(still_possible){
            if(!has_batch(w))remains<<w<<'\n';
            else if(w.size()==5)batches<<w<<'\n';
        }
        return;
    }
    if(w.size()>=5 && still_possible && has_batch(w))still_possible=false;
    // The empty mask never belongs to a minimal seed.
    if(!still_possible && w.find('A')!=string::npos)return;
    for(int j=start;j<int(alphabet.size());++j){
        if(!j && w.size()>=4)continue;
        w+=char('A'+alphabet[j]);
        visit(w,j,left-1,still_possible);
        w.pop_back();
    }
}
int main(){
    for(int x=0;x<32;x++)if(__builtin_popcount(x)<=3){
        alphabet.push_back(x);
        int edge=1;
        for(int i=0;i<5;i++)for(int j=0;j<i;j++,edge*=2)
            if(((x>>i)^(x>>j))&1)split[x]|=edge;
    }
    array<int,5> pi={0,1,2,3,4};
    do{
        array<int,32> p{};
        for(int x:alphabet)for(int i=0;i<5;i++)if(x>>i&1)p[x]|=1<<pi[i];
        permutations.push_back(p);
    }while(next_permutation(pi.begin(),pi.end()));
    string w;
    for(int n=0;n<=8;++n)visit(w,0,n,true);
    return !(seed && remains && batches);
}

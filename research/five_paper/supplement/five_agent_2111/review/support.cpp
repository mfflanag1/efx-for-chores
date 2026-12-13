/*
  Independent checker for five-agent EFX. Only two plain text tables are input.
  Compile with C++17, run from review/ with ../projected.txt ../direct.txt.
  No dependence on assertion settings or search code. Invalid files fail closed.
*/
#include <algorithm>
#include <array>
#include <bitset>
#include <charconv>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <sstream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <utility>
#include <vector>
using namespace std;
using Counts = array<unsigned,16>;
using Piles = array<vector<int>,5>;
using Rate = pair<int,int>;
using Span = pair<Rate,Rate>;
using Key = pair<Counts,int>;
using Map = map<Key,vector<Span>>;
constexpr array<int,12> masks{0,1,2,3,4,5,6,8,9,10,12,14};
constexpr uint32_t domains = 244140625; // 5^12
constexpr uint32_t proj = 78125;        // 5^7
uint64_t literal=0,hypothetical=0,matchings=0;
void check(bool ok, const string& msg) {
    if(!ok) throw runtime_error(msg);
}
bool less_rate(Rate a, Rate b) {return a.first*b.second < b.first*a.second;}
int number(const string& s) {
    int n=0;
    auto p=from_chars(s.data(),s.data()+s.size(),n);
    check(!s.empty() && p.ec==errc{} && p.ptr==s.data()+s.size() && n>=0 && n<=10000,"expected small nonnegative integer");
    return n;
}
int price(int mask, int row, Rate r) {return mask&row ? r.second : r.first;}
using Edges = array<array<bool,5>,4>;
void verify_piles(const Piles& piles,int F,Span I,bool projected){
    Edges allowed{};
    for(int row=0;row<(projected?3:4);row++){
        array<bool,5> valid{true,true,true,true,true};
        for(Rate r:{I.first,I.second}){
            int val[5]={};
            for(int b=0;b<5;b++)for(int j:piles[b]) val[b]+=price(j,1<<row,r);
            for(int b=0;b<5;b++)for(int c=0;c<5;c++){
                for(int j:piles[b]){
                    literal++;
                    if(val[b]-price(j,1<<row,r)>val[c])valid[b]=false;
                }
                if(F&(1<<row)){
                    hypothetical++;
                    if(val[b]-r.second>val[c])valid[b]=false;
                }
            }
        }
        allowed[row]=valid;
    }
    if(!projected){
        for(int i=0;i<5;i++) check(allowed[max(i-1,0)][i],"failed direct assignment");
        return;
    }
    for(int omitted=0;omitted<5;omitted++){
        // Permute rows onto the other four piles, keeping even the reserved
        // pile as a comparison target. Require one matching for both endpoints.
        array<int,4> labels{0,0,1,2};
        bool ok=false;
        do{
            bool all=true;
            int k=0;
            for(int p=0;p<5;p++) if(p!=omitted){
                if(!allowed[labels[k++]][p]) all=false;
            }
            if(all){ok=true;break;}
        }while(next_permutation(labels.begin(),labels.end()));
        check(ok,"no joint matching after reserving pile "+to_string(omitted));
        matchings++;
    }
}
Map load(const string& file,bool projected){
    ifstream f(file);
    check(f.good(),"cannot read "+file);
    string line;
    uint64_t n=0;
    Map table;
    while(getline(f,line)){
        n++;
        try{
            istringstream input(line);
            string field[10],tail;
            for(string& token:field)check(bool(input>>token),"short line");
            check(!(input>>tail),"trailing text");
            int F=number(field[0]);
            check(F< (projected?8:16),"bad force");
            Rate a{number(field[1]),number(field[2])},b{number(field[3]),number(field[4])};
            check(a.second>0 && b.first>0 && !less_rate(a,{2,1}) && !less_rate(b,a),"malformed interval");
            Piles piles;
            Counts count{};
            for(int p=0;p<5;p++){
                for(char ch:field[p+5]){
                    int j=-1;
                    if(ch>='0' && ch<='9') j=ch-'0';
                    if(ch>='a' && ch<='f') j=10+ch-'a';
                    if(ch>='A' && ch<='F') j=10+ch-'A';
                    check(projected ? (j>=0 && j<7) : (find(masks.begin(),masks.end(),j)!=masks.end()),"invalid item");
                    check(++count[j] <= (j==0?4:9),"record requires a finer quotient partition");
                    piles[p].push_back(j);
                }
            }
            verify_piles(piles,F,{a,b},projected);
            table[{count,F}].push_back({a,b});
        }catch(const exception& e){throw runtime_error(file+":"+to_string(n)+" "+e.what());}
    }
    check(n && f.eof() && !f.bad(),"empty or corrupt file");
    cout<<(projected?"projected":"direct")<<" records "<<n<<" keys "<<table.size()<<'\n';
    return table;
}
bool complete(vector<Span>& spans){
    sort(spans.begin(),spans.end(),[](Span a,Span b){return less_rate(a.first,b.first);});
    Rate frontier{2,1};
    for(auto s:spans){
        if(less_rate(frontier,s.first))return false;
        if(less_rate(frontier,s.second)) frontier=s.second;
        if(frontier.second==0)return true;
    }
    return false;
}
uint64_t ready[proj];
unordered_map<uint32_t,bitset<2048>> fallback;
int rename(int j,array<int,3> perm){
    int newmask=j&1;
    for(int k=0;k<3;k++)if(j&(2<<k))newmask|=perm[k];
    return newmask;
}
void activate(Map& table,bool projected){
    int used=0;
    for(auto& row:table){
        if(!complete(row.second))continue;
        used++;
        array<int,3> p{2,4,8};
        do{
            if(projected && p[2]!=8)continue;
            Counts count{};
            for(int j:masks)count[rename(j,p)]=row.first.first[j];
            int F=rename(row.first.second,p);
            uint32_t code=0; int required=0,forbidden=0;
            for(int k=0;k<(projected?7:12);k++){
                int j=masks[k];
                code=5*code+count[j]%5;
                if(k!=0){
                    if(count[j]>=5)required|=1<<(k-1);
                    if(j&~F)forbidden|=1<<(k-1);
                }
            }
            // Every positive coordinate must be safe for further identical rounds.
            // We deliberately require this even for a coordinate already in the key.
            if(projected){
                for(int s=0;s<64;s++)if(!(s&forbidden) && (s&required)==required)
                    ready[code]|=uint64_t(1)<<s;
            }else{
                auto& entry=fallback[code];
                for(int s=0;s<2048;s++)if(!(s&forbidden) && (s&required)==required)
                    entry.set(s);
            }
        }while(next_permutation(p.begin(),p.end()));
    }
    cout<<(projected?"projected":"direct")<<" complete keys "<<used<<'\n';
}
int project[3][16]; // project[dropped singleton index][old mask]
int folded[3][2048]; // project support of arbitrary extra rounds
void init(){
    for(unsigned i=0;i<proj;i++){
        unsigned sum=0;
        for(unsigned n=i;n;n/=5)sum+=n%5;
        if(sum<=5)ready[i]|=1; // at most one per pile, plus uniform projected 0 rounds
    }
    for(int drop=0;drop<3;drop++){
        for(int j:masks){
            int k=1;int m=j&1;
            for(int bit=0;bit<3;bit++)if(bit!=drop){
                if(j&(2<<bit))m|=1<<k;
                k++;
            }
            check(m>=0 && m<7,"invalid projection");
            project[drop][j]=m;
        }
        for(int s=0;s<2048;s++)for(int k=0;k<11;k++)if(s&(1<<k)){
            int m=project[drop][masks[1+k]];
            if(m>0)folded[drop][s]|=1<<(m-1);
        }
    }
}
uint64_t full_vectors=0,partial_vectors=0,choice[3]{},directs=0,missing=0;
void finish(uint32_t i,const Counts& x){
    unsigned carry[3]{},id[3]{};
    for(int d=0;d<3;d++){
        unsigned qty[7]={};
        for(int j:masks) qty[project[d][j]]+=x[j];
        for(int k=0;k<7;k++){
            id[d]=id[d]*5+qty[k]%5;
            if(k && qty[k]>=5)carry[d]|=1u<<(k-1);
        }
        if(ready[id[d]]==~uint64_t(0)){
            full_vectors++;
            return;
        }
    }
    partial_vectors++;
    auto direct=fallback.find(i);
    for(int s=0;s<2048;s++){
        bool enabled=false;
        for(int d=0;d<3;d++){
            int merged=carry[d]|folded[d][s];
            if((ready[id[d]]>>merged)&1u){
                choice[d]++;enabled=true;break;
            }
        }
        if(enabled)continue;
        if(direct!=fallback.end() && direct->second.test(s)){directs++;continue;}
        missing++;
        if(missing<=10){
            cerr<<"uncovered [";
            for(int j:masks)cerr<<" "<<x[j];
            cerr<<" ] full-round support";
            for(int k=0;k<11;k++)if(s&(1<<k))cerr<<" "<<masks[k+1];
            cerr<<'\n';
        }
    }
}
void scan(Counts& x,int k,unsigned code){
    if(k==12){finish(code,x);return;}
    int j=masks[k];
    for(x[j]=0;x[j]<5;x[j]++)scan(x,k+1,code*5+x[j]);
}
int main(int argc,char**argv){
    try{
        check(argc==3,"usage: checker PROJECTED DIRECT");
        init();
        auto a=load(argv[1],true);
        activate(a,true);
        auto b=load(argv[2],false);
        activate(b,false);
        int complete_count=0;
        for(auto r:ready)complete_count+=(r==~uint64_t(0));
        cout<<"literal tests "<<literal<<" hypothetical tests "<<hypothetical<<" joint matchings "<<matchings<<'\n';
        cout<<"universally covered projected residues "<<complete_count<<" of "<<proj<<'\n'<<flush;
        Counts x{};
        scan(x,0,0);
        cout<<"full-support shortcut "<<full_vectors<<" remaining residues "<<partial_vectors<<'\n';
        cout<<"resolved via projection "<<choice[0]+choice[1]+choice[2]<<" via direct "<<directs<<" uncovered "<<missing<<'\n';
        check(full_vectors+partial_vectors==domains,"residue count");
        check(directs+missing+choice[0]+choice[1]+choice[2]==partial_vectors*2048,"support count");
        check(!missing,"coverage failure");
        cout<<"PASS "<<uint64_t(domains)*2048<<" labelled support classes\n";
        return 0;
    }catch(const exception& e){
        cerr<<"FAIL: "<<e.what()<<'\n';
        return 1;
    }
}

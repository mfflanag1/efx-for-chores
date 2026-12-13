// Independent compressed certification for A^a B^b C^c. Inputs: a b c file.
#include <algorithm>
#include <array>
#include <bitset>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using State=bitset<4096>;
using Triple=array<int,3>;
struct R {
    int p,q;
    bool operator<(R r)const{return int64_t(p)*r.q<int64_t(q)*r.p;}
    bool operator==(R r)const{return !(*this<r)&&!(r<*this);}
};
const R firstR={2,1},lastR={1,0};
struct Row { int residue, selection; R a,b; };
struct Action { array<int,8> rename{}; };
int lineNo=0;
void demand(bool b,const string &msg){
 if(!b)throw runtime_error("line "+to_string(lineNo)+": "+msg);
}
const int cube=4096;
array<State,8*cube> table;
void setup(){
 for(int f=0;f<8;f++)for(int e=0;e<cube;e++)for(int j=0;j<cube;j++){
     bool fits=true;
     for(int mask=1,i=e,k=j;mask<=6;mask++,i/=4,k/=4){
         int base=i%4,target=k%4;
         if(base>target || ((base!=target || target==3)&&((f&mask)!=mask))){fits=false;break;}
     }
     if(fits)table[f*cube+e].set(j);
 }
}
int main(int argc,char**argv)try{
 demand(argc==5,"usage check_grid a b c file");
 Triple size={stoi(argv[1]),stoi(argv[2]),stoi(argv[3])};
 int n=size[0]+size[1]+size[2];
 demand(*min_element(size.begin(),size.end())>=1 && n>=5 && n<=10,"split");
 vector<Action> actions;
 Triple perm={0,1,2};
 do{
    bool valid=true;
    for(int i=0;i<3;i++)if(size[i]!=size[perm[i]])valid=false;
    if(!valid)continue;
    Action a;
    for(int k=0;k<8;k++){
       for(int i=0;i<3;i++) if(k&(1<<i))a.rename[k]|=1<<perm[i];
       for(int i=0;i<3;i++) demand(((a.rename[k]>>perm[i])&1)==((k>>i)&1),"incidence");
    }
    actions.push_back(a);
 }while(next_permutation(perm.begin(),perm.end()));
 setup();
 ifstream in(argv[4]);demand(bool(in),"input");
 vector<Row> rows;
 vector<R> cuts={firstR,lastR};
 vector<uint64_t> keys;
 int largest=0;
 string line;
 while(getline(in,line)){
    lineNo++;
    istringstream inrow(line);
    int f;
    R lo,hi;
    demand(bool(inrow>>f>>lo.p>>lo.q>>hi.p>>hi.q),"header");
    demand(f>=0 && f<8 && lo.p>0 && lo.q>0 && hi.p>0 && hi.q>=0,"header range");
    demand(!(lo<firstR) && lo<hi && (hi.q>0||hi.p==1),"interval");
    if(find(cuts.begin(),cuts.end(),lo)==cuts.end())cuts.push_back(lo);
    if(find(cuts.begin(),cuts.end(),hi)==cuts.end())cuts.push_back(hi);
    array<int,7> counts{};
    vector<string> words(n);
    for(auto &word:words){
        demand(bool(inrow>>word),"missing pile");
        for(char c:word){
            demand(c>='0'&&c<='6',"mask");
            int k=c-'0';
            ++counts[k];
            demand(counts[k]<(k?4*n:n),"base count outside grid");
            largest=max(largest,counts[k]);
        }
    }
    string excess;
    demand(!(inrow>>excess),"extra pile");
    for(R price:{lo,hi}){
        int owner=0;
        for(int t=0;t<3;t++){
            auto value=[&](char c){return ((c-'0')&(1<<t))?price.q:price.p;};
            vector<int64_t> total(n);
            for(int j=0;j<n;j++)for(char c:words[j])total[j]+=value(c);
            int64_t bottom=*min_element(total.begin(),total.end());
            for(int i=0;i<size[t];i++,owner++){
                for(char c:words[owner])demand(total[owner]-value(c)<=bottom,"removal");
                if(f&(1<<t))demand(total[owner]-price.q<=bottom,"forced unit bound");
            }
        }
    }
    uint64_t key=f;
    for(int z:counts)key=key*(4*n)+z;
    keys.push_back(key);
    for(const auto &act:actions){
        array<int,7> c{};
        for(int k=0;k<7;k++)c[act.rename[k]]=counts[k];
        int id=0,e=0;
        for(int mask=6;mask>=0;mask--){
            id=n*id+c[mask]%n;
            if(mask>0)e=e*4+c[mask]/n;
        }
        int selection=act.rename[f]*cube+e;
        rows.push_back({id,selection,lo,hi});
    }
 }
 demand(in.eof(),"read error");
 sort(cuts.begin(),cuts.end());
 sort(keys.begin(),keys.end());
 auto uniqueKeys=unique(keys.begin(),keys.end())-keys.begin();
 sort(rows.begin(),rows.end(),[](const Row& a,const Row& b){return a.residue<b.residue;});
 int grid=1;
 for(int k=0;k<7;k++)grid*=n;
 size_t head=0;
 int64_t small=0,uncovered=0;
 vector<State> check(cuts.size()-1);
 for(int id=0;id<grid;id++){
    int sum=0;
    for(int k=id;k;k/=n)sum+=k%n;
    State trivial;
    if(sum<n){trivial.set(0);small++;}
    fill(check.begin(),check.end(),trivial);
    while(head<rows.size() && rows[head].residue==id){
        auto &r=rows[head++];
        for(size_t k=0;k<check.size();k++)
           if(!(cuts[k]<r.a)&&!(r.b<cuts[k+1]))check[k]|=table[r.selection];
    }
    State all;all.set();
    for(auto &cell:check)all&=cell;
    if(!all.all()){
        if(uncovered==0){
            cerr<<"First incomplete residue";
            int x=id;
            for(int i=0;i<7;i++){cerr<<" "<<x%n;x/=n;}
            cerr<<" (level vector as base 4, mask 1 least significant)";
            for(int k=0;k<cube;k++)if(!all.test(k)){cerr<<" first absent level "<<k;break;}
            cerr<<"\n";
        }
        uncovered+=cube-all.count();
    }
 }
 demand(head==rows.size(),"extra residues");
 cout<<"split "<<size[0]<<" "<<size[1]<<" "<<size[2]<<"\nrecords "<<lineNo<<"\nkeys "<<uniqueKeys
     <<"\npermutations "<<actions.size()<<"\nexpanded "<<rows.size()<<"\nmax_base_count "<<largest<<"\ncuts";
 for(auto r:cuts){int g=gcd(r.p,r.q);cout<<" "<<r.p/g<<"/"<<r.q/g;}
 cout<<"\nresidues "<<grid<<"\nlabelled_classes "<<int64_t(grid)*cube<<"\nsmall_classes "<<small<<"\nuncovered "<<uncovered<<"\n";
 return uncovered?1:0;
}catch(const exception& e){cerr<<e.what()<<"\n";return 1;}

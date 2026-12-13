// Standalone certificate check for five labelled agents, C++17.
// No generator dependencies. Run from review/ with the data directory as argv[1].
#include <algorithm>
#include <array>
#include <charconv>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using Words=vector<string>;
using Histogram=array<uint64_t,9>;
void check(bool cond,const char* reason) { if(!cond)throw runtime_error(reason); }
string root,alphabet;
int diffs[32];
void init(){
    for(int mask=0;mask<32;mask++){
        int lev=0;
        for(int i=0;i<5;i++)lev+=bool(mask&(1<<i));
        if(lev<=3)alphabet+=char('A'+mask);
        int e=0;
        for(int i=0;i<5;i++)for(int j=0;j<i;j++,e++)
            if(((mask>>i)^(mask>>j))&1)diffs[mask]|=1<<e;
    }
    check(alphabet.size()==26,"alphabet");
}
Words read_words(const char* file){
    ifstream f(root+file);
    check(f.good(),"cannot open domain file");
    Words a;
    string w;
    set<string> seen;
    while(getline(f,w)){
        check(w.size()<=16 && w.find_first_not_of(alphabet)==string::npos,"invalid mask in domain");
        check(count(w.begin(),w.end(),'A')<=4,"too many empty masks in domain");
        string s=w;
        sort(s.begin(),s.end());
        check(seen.insert(s).second,"duplicate domain");
        a.push_back(w);
    }
    check(f.eof() && !f.bad() && !a.empty(),"empty or damaged domain");
    return a;
}
string renamed(const string& w,const array<int,5>& pi){
    string image;
    for(char ch:w){
        int m=ch-'A',v=0;
        for(int i=0;i<5;i++) if(m&(1<<i)) v|=1<<pi[i];
        image+=char('A'+v);
    }
    sort(image.begin(),image.end());
    return image;
}
using Orbits=map<string,size_t>;
Orbits expand(const Words& representatives){
    Orbits all;
    for(size_t n=0;n<representatives.size();n++){
        array<int,5> pi{0,1,2,3,4};
        do{
            const auto pair=all.emplace(renamed(representatives[n],pi),n);
            check(pair.second || pair.first->second==n,"overlapping orbits");
        }while(next_permutation(pi.begin(),pi.end()));
    }
    return all;
}
uint64_t examined_seeds=0;
Histogram seed_counts{},rem_counts{};
void seeds(string& w,size_t start,int seen,int twice,int thrice,Orbits& needed){
    // Exhaust all multisets of the 25 nonzero masks up to eight copies in total.
    // Each of the ten agent pairs has a bit recording distance >=1, >=2, >=3.
    examined_seeds++;
    if(twice==1023){
        bool minimal=true;
        for(char m:w) if(!(diffs[m-'A'] & (twice&~thrice)))minimal=false;
        if(minimal){
            check(needed.erase(w)==1,"missing minimal seed orbit");
            seed_counts[w.size()]++;
        }
    }
    if(w.size()==8)return;
    for(size_t j=start;j<alphabet.size();j++){
        w+=alphabet[j];
        int t=diffs[w.back()-'A'];
        seeds(w,j,seen|t,twice|(seen&t),thrice|(twice&t),needed);
        w.pop_back();
    }
}
bool peelable(const string& w){
    // Exactly five items. Try every labelling with owners. Each active owner
    // must receive a cheap item. Inactive owners can take what is left.
    int need=0;
    for(char m:w)need|=m-'A';
    array<int,5> pi{0,1,2,3,4};
    do{
        int got=0;
        for(int i=0;i<5;i++)got|=(1<<i)&(w[pi[i]]-'A');
        if(got==need)return true;
    }while(next_permutation(pi.begin(),pi.end()));
    return false;
}
using Index=set<string>;
size_t pentads=0;
void batches(string& w,size_t start,Index& good){
    if(w.size()==5){
        if(w!="AAAAA"){
            pentads++;
            if(peelable(w))good.insert(w);
        }
        return;
    }
    for(size_t j=start;j<alphabet.size();j++){
        w+=alphabet[j];batches(w,j,good);w.pop_back();
    }
}
bool contains_five(const string& w,const Index& good){
    // The prefix was unpeelable. The only new batches contain the last item.
    const int n=(int)w.size()-1;
    for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)
      for(int c=b+1;c<n;c++)for(int d=c+1;d<n;d++)
        if(good.count(string{w[a],w[b],w[c],w[d],w[n]}))return true;
    return false;
}
void remainders(string& w,size_t start,const Index& good,Index& needed){
    if(w.size()>=5 && contains_five(w,good))return;
    check(needed.erase(w)==1,"missing unpeelable remainder");
    rem_counts[w.size()]++;
    if(w.size()==8)return;
    for(size_t j=start;j<alphabet.size();j++){
        if(!j && w.size()>=4)continue;
        w+=alphabet[j];remainders(w,j,good,needed);w.pop_back();
    }
}
Index items(const Words& t){
    Index output;
    for(string w:t){sort(w.begin(),w.end());output.insert(w);}
    return output;
}
void check_domains(const Words& seed,const Words& rem,const Words& b){
    auto orbits=expand(seed);
    const auto n=orbits.size();
    string w;
    seeds(w,1,0,0,0,orbits);
    check(orbits.empty(),"spurious seed");
    cout<<"minimal seeds "<<seed.size()<<" orbits, labelled "<<n<<", examined "<<examined_seeds<<"\nby length";
    for(auto k:seed_counts)cout<<" "<<k;
    cout<<'\n';
    Index good;
    batches(w,0,good);
    check(good==items(b),"wrong peelable batch universe");
    Index remaining=items(rem);
    remainders(w,0,good,remaining);
    check(remaining.empty(),"spurious remainder");
    cout<<"peelable batches "<<good.size()<<" of "<<pentads<<" admissible pentads\n";
    cout<<"unpeelable remainders "<<rem.size()<<"\nby length";
    for(auto k:rem_counts)cout<<" "<<k;
    cout<<'\n'<<flush;
}
const Index special{
    "BBBBBBBGKS","BBBBBBBGLT","BBBBBBBGKT","BBBBBBBHLT"
};
uint64_t realtests=0,unit_tests=0;
using Owners=array<unsigned char,16>;
void arithmetic(const string& w,const Owners& own,int F){
    // At ratio 2 the cost of a pile is size + expensive count.
    // At infinity the coefficient is exactly its expensive count.
    // Every literal deletion and protected constraint is tested against the
    // cheapest of ALL five piles at each endpoint, including the agent's own.
    int n=(int)w.size();
    int sz[5]={},hi[5][5]={};
    for(int j=0;j<n;j++){
        int owner=own[j];
        int mask=w[j]-'A';
        sz[owner]++;
        for(int i=0;i<5;i++)hi[i][owner]+=!(mask&(1<<i));
    }
    int lo2[5],loinf[5];
    for(int i=0;i<5;i++){
        lo2[i]=sz[0]+hi[i][0];
        loinf[i]=hi[i][0];
        for(int q=1;q<5;q++){
            lo2[i]=min(lo2[i],sz[q]+hi[i][q]);
            loinf[i]=min(loinf[i],hi[i][q]);
        }
    }
    for(int j=0;j<n;j++){
        int i=own[j],delta=!((w[j]-'A')&(1<<i));
        check(sz[i]+hi[i][i]-1-delta<=lo2[i],"literal deletion at 2");
        check(hi[i][i]-delta<=loinf[i],"literal deletion at infinity");
    }
    realtests+=2*n;
    for(int i=0;i<5;i++)if(F&(1<<i)){
        check(sz[i]+hi[i][i]-1<=lo2[i],"protected deletion at 2");
        check(hi[i][i]<=loinf[i],"protected deletion at infinity");
        unit_tests+=2;
    }
}
void terminals(const Words& lost,const Words& lost2){
    ifstream file(root+"terminal.txt");
    check(file.good(),"missing terminal table");
    Index needed(lost.begin(),lost.end());
    needed.insert(lost2.begin(),lost2.end());
    check(needed.size()==lost.size()+lost2.size(),"duplicate terminal word");
    for(const string& w:special)check(find(lost2.begin(),lost2.end(),w)!=lost2.end(),"special not in level 2");
    string line;
    size_t count=0;
    while(getline(file,line)){
        istringstream row(line);
        string w,digits,junk;
        int f,p,q,u,v;
        check(bool(row>>w>>f>>p>>q>>u>>v>>digits) && !(row>>junk),"terminal record shape");
        check(needed.erase(w)==1 && digits.size()==w.size(),"terminal word or length");
        check(p==2 && q==1 && u==1 && v==0,"terminal incomplete ratio coverage");
        check(f==int(special.count(w)),"terminal wrong protection");
        Owners own{};
        for(size_t j=0;j<digits.size();j++){
            check(digits[j]>='0' && digits[j]<='4',"bad terminal owner");
            own[j]=digits[j]-'0';
        }
        arithmetic(w,own,f);
        count++;
    }
    check(needed.empty() && file.eof() && !file.bad(),"terminal table incomplete");
    cout<<"ordinary terminal witnesses "<<count<<", protected for pure B extensions "<<special.size()<<'\n'<<flush;
}
uint64_t word64(ifstream& in){
    unsigned char buf[8];
    in.read(reinterpret_cast<char*>(buf),8);
    check(in.gcount()==8 && bool(in),"short binary witness stream");
    uint64_t x=0;
    for(int i=7;i>=0;i--)x=(x<<8)|buf[i];
    return x;
}
void level(int which,const Words& left,const Words& right,const Words& lost){
    Orbits images=expand(lost);
    vector<bool> hit(lost.size());
    string file=root+"level"+to_string(which)+".bin";
    ifstream stream(file,ios::binary);
    check(stream.good(),"missing witness binary");
    size_t records=0,skipped=0,exceptions=0,witnesses=0,maxn=0;
    Index seen_special;
    string joined;
    joined.reserve(32);
    try{
        for(auto& x:left)for(auto& y:right){
            joined=x;
            joined+=y;
            if(count(joined.begin(),joined.end(),'A')>4){
                skipped++;
                continue;
            }
            uint64_t z=word64(stream);
            records++;
            maxn=max(maxn,joined.size());
            check(joined.size()<=16,"too many items");
            const bool flagged=z==UINT64_MAX;
            if(which==2){
                bool expected=special.count(x) && y=="BBBBB";
                check(flagged==expected,"final failure pattern mismatch");
                if(flagged)seen_special.insert(x);
            }
            if(flagged){
                exceptions++;
                if(which<2){
                    sort(joined.begin(),joined.end());
                    auto it=images.find(joined);
                    check(it!=images.end(),"missing exception orbit");
                    hit[it->second]=true;
                }
                continue;
            }
            Owners own{};
            for(size_t j=0;j<joined.size();j++){
                own[j]=z&7;
                check(own[j]<5,"bad owner digit");
                z>>=3;
            }
            check(z==0,"nonzero unused bits");
            arithmetic(joined,own,31);
            witnesses++;
        }
    }catch(const exception& e){
        cerr<<"level "<<which<<", records read "<<records<<", word "<<joined<<'\n';throw;
    }
    check(stream.peek()==char_traits<char>::eof() && stream.eof() && !stream.bad(),"trailing binary data");
    check(records+skipped==left.size()*right.size() && witnesses+exceptions==records,"level record count");
    check(find(hit.begin(),hit.end(),false)==hit.end(),"unused exception orbit");
    if(which==2)check(seen_special==special,"unattested pure B extension");
    cout<<"level "<<which<<" total "<<records<<" skipped "<<skipped<<" protected "<<witnesses
        <<" exceptional "<<exceptions<<" longest "<<maxn<<'\n'<<flush;
}
int main(int argc,char** argv){
    try{
        check(argc==2,"usage: audit DATA_DIRECTORY");
        root=string(argv[1])+"/";init();
        auto seed=read_words("seed"),rem=read_words("remains"),b=read_words("batches.in");
        auto lost=read_words("lost"),lost2=read_words("lost2");
        check_domains(seed,rem,b);
        terminals(lost,lost2);
        level(0,seed,rem,lost);
        level(1,lost,b,lost2);
        level(2,lost2,b,{});
        cout<<"actual deletion endpoint tests "<<realtests<<" protected endpoint tests "<<unit_tests<<'\n';
        cout<<"PASS\n";
        return 0;
    }catch(const exception& e){
        cerr<<"FAIL: "<<e.what()<<'\n';
        return 1;
    }
}

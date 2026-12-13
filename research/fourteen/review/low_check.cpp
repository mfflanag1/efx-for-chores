// Independent lower-test domain and assignment verifier.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;
using U=uint64_t;
using K=array<unsigned char,14>;
using V=vector<int>;
void require(bool b){ if(!b)throw runtime_error("rejected"); }
int sizeOf(int x){return __builtin_popcount(unsigned(x));}
int first(int x){return __builtin_ctz(unsigned(x));}
vector<K> answers,domain;
U comparisons=0,raw=0,contracts=0;
U hist[15]{};
int forbidden[64][4]{};
void initialize(){
    for(int s=1;s<=63;s++){
        int p=0;
        for(int a=0;a<6;a++)for(int b=0;b<a;b++){
            int cost=2*(((s>>a)&1)+((s>>b)&1));
            for(int g=1;g<cost;g++)forbidden[s][g]|=1<<p;
            p++;
        }
    }
}
void test(){
    unsigned char buf[28];
    while(size_t n=fread(buf,1,28,stdin)){
        require(n==28);
        K k{};
        for(int j=0;j<14;j++){
            require(buf[j]<64&&sizeOf(buf[j])<=4&&buf[14+j]<6);
            k[j]=buf[j];
        }
        for(int i=0;i<6;i++)for(int high:{1,2}){
            int pay[6]{},price[14];
            for(int j=0;j<14;j++){
                price[j]=high-((k[j]>>i)&1);
                pay[buf[j+14]]+=price[j];
            }
            bool occupied=false;
            for(int j=0;j<14;j++)if(buf[j+14]==i){
                occupied=true;
                for(int x:pay){
                    require(pay[i]-price[j]<=x); comparisons++;
                }
            }
            require(occupied);
        }
        answers.push_back(k);
    }
    require(feof(stdin)&&!ferror(stdin));
}
// Eliminate prospective pairs directly from their extra Hall slot demands.
void consider(const K& a,int n){
    raw++;
    U labels=0;
    for(int j=0;j<n;j++) labels|=U(1)<<a[j];
    if(__builtin_popcountll(labels)<8)return;
    int r[6]{};
    for(int j=0;j<n;j++)for(int t=a[j];t;t&=t-1)r[first(t)]|=1<<j;
    int distinct=6;
    for(int i=0;i<6;i++){
        if(sizeOf(r[i])<2)return;
        for(int j=0;j<i;j++)if(r[j]==r[i]){distinct--;break;}
    }
    if(distinct<5)return;
    for(int x:r){
        int mult=int(count(r,r+6,x));
        for(int y:r)if(x!=y&&!(y&~x)&&sizeOf(x^y)<=mult)return;
    }
    int good=32767;
    int united[64]{};
    for(int i=0;i<6;i++){
        int q=1<<i;
        for(int x=0;x<q;x++){
            int s=x+q;
            united[s]=united[x]|r[i];
            int delta=sizeOf(united[s])-sizeOf(s);
            if(delta<=0)return;
            if(delta<4)good&=~forbidden[s][delta];
        }
    }
    if(good)return;
    K key=a;fill(key.begin()+n,key.end(),0);
    domain.push_back(key);hist[n]++;
}

// All nonincreasing compositions via cuts in chains of unit parts.
vector<V> shapes(int n){
    if(!n)return {V{}};
    vector<V> out;
    for(int c=0;c<(1<<(n-1));c++){
        V v(1,1);
        for(int i=0;i<n-1;i++)if(c>>i&1)v.push_back(1);else v.back()++;
        if(is_sorted(v.rbegin(),v.rend()))out.push_back(v);
    }
    return out;
}
struct Segment{int start,agents,len;};
template<class Done>
void lists(K& a,int i,const vector<Segment>& seg,int f,int j,int start,Done& finish){
    if(f==int(seg.size())){finish(a,i);return;}
    const auto& s=seg[f];
    if(j==s.len){lists(a,i,seg,f+1,0,1,finish);return;}
    for(int z=start;z<(1<<s.agents);z++)if(sizeOf(z)<=4){
        a[i]=z<<s.start;
        lists(a,i+1,seg,f,j+1,z,finish);
    }
}
template<class Done>
void supplies(const V& b,int extra,Done finish){
    vector<Segment> seg;
    int begin=0;
    for(int v:b){seg.push_back({begin,v,v+1});begin+=v;}
    if(extra)seg.push_back({begin,6-begin,extra});
    K a{};
    lists(a,0,seg,0,0,1,finish);
}
void separate(){
    for(int k=1;k<=6;k++)for(auto b:shapes(k)){
        for(int total=10;total<=14;total++){
            int extra=total-k-int(b.size());
            if(k==6?extra!=0:(extra<7-k||extra>9-k))continue;
            supplies(b,extra,consider);
        }
    }
}
void single(){
    for(const auto& b:shapes(5))if(b.size()>1){
        supplies(b,0,[](const K& a,int n){
            int possible=0;
            for(int i=0;i<n;i++)if(sizeOf(a[i])<=3)possible|=1<<i;
            for(int mask=possible;;mask=(mask-1)&possible){
                K k=a;
                for(int j=0;j<n;j++)if(mask>>j&1)k[j]+=32;
                fill(k.begin()+n,k.end(),32);
                for(int m=max(10,n);m<=14;m++)consider(k,m);
                if(!mask)break;
            }
        });
    }
}
void compressed();
int main(int argc,char**argv)try{
    require(argc==2);
    int kind=stoi(argv[1]);
    initialize();test();
    switch(kind){
        case 0:separate();break;
        case 1:single();break;
        case 2:compressed();break;
        default:require(false);
    }
    sort(answers.begin(),answers.end());sort(domain.begin(),domain.end());
    cout<<"mode "<<kind<<" contracted "<<contracts<<" raw "<<raw<<" eligible "<<domain.size()<<" supplied "<<answers.size()<<" hist";
    for(int i=10;i<=14;i++)cout<<" "<<hist[i];
    cout<<" tests "<<comparisons<<endl;
    require(answers==domain);
    cout<<"PASS\n";
}catch(const exception& e){cerr<<e.what()<<"\n";return 1;}

// Independent reconstruction of branch 2. First choose shared columns
// as an unordered packing of edge-disjoint cliques on group vertices.
// Remaining incidences are private columns of individual vertices.
// Assign the block columns from this multiset or leave them untouched.
struct Network{
    int k,h,b,t;
    V parts,groups;
    int left[6]{},counts[64]{},edges[64]{};
    K adj{},col{};
    int n=0;
    void run(int x,V a,V c){
        k=x;h=6-x;parts=a;groups=c;b=int(a.size());t=int(c.size());
        for(int i=0;i<t;i++)left[i]=c[i]+2;
        for(int s=1;s<(1<<t);s++){
            int q=0;
            for(int i=0;i<t;i++)for(int j=0;j<i;j++,q++)
                if((s>>i&1)&&(s>>j&1))edges[s]|=1<<q;
        }
        pack(1,0,h+2*t);
    }
    void pack(int next,int used,int touched){
        if(touched<h+4)return;
        if(touched<=h+t+1){
            for(int i=0;i<t;i++)counts[1<<i]=left[i];
            virtuals(0,touched);
            for(int i=0;i<t;i++)counts[1<<i]=0;
        }
        for(int s=next;s<(1<<t);s++)if(edges[s]&&!(edges[s]&used)){
            bool ok=true;
            for(int i=0;i<t;i++)if(s>>i&1)if(!left[i])ok=false;
            if(!ok)continue;
            counts[s]=1;
            for(int i=0;i<t;i++)left[i]-=s>>i&1;
            pack(s+1,used|edges[s],touched+1-sizeOf(s));
            for(int i=0;i<t;i++)left[i]+=s>>i&1;
            counts[s]=0;
        }
    }
    void virtuals(int slot,int rest){
        if(slot==b){
            n=b+rest;
            if(n+k<10||n+k>14)return;
            arrange(0,b);
            return;
        }
        adj[slot]=0;virtuals(slot+1,rest);
        for(int s=1;s<(1<<t);s++)if(counts[s]){
            counts[s]--;adj[slot]=s;
            virtuals(slot+1,rest-1);
            counts[s]++;
        }
    }
    // Ordinary columns are ordered by their earliest incident group.
    // Within one such class, every ordering of incidence patterns occurs.
    void arrange(int g,int from){
        if(g==t){require(from==n);groupslots(0,k);return;}
        int end=from;
        for(int s=1;s<(1<<t);s++)if(first(s)==g){
            if(counts[s]&&sizeOf(s)>4)return;
            for(int j=0;j<counts[s];j++)adj[end++]=s;
        }
        do{arrange(g+1,end);}while(next_permutation(adj.begin()+from,adj.begin()+end));
    }
    void groupslots(int g,int offset){
        if(g==t){lift();return;}
        int ids[6]{},m=0;
        for(int j=0;j<n;j++)if(adj[j]>>g&1)ids[m++]=j;
        require(m==groups[g]+2);
        int degree[6]{};
        label(g,offset,ids,0,1,degree);
    }
    void label(int g,int offset,const int* ids,int pos,int start,int* degree){
        int size=groups[g];
        if(pos==size+2){
            groupslots(g+1,offset+size);
            return;
        }
        int j=ids[pos];
        for(int m=start;m<(1<<size);m++){
            bool ok=true;
            for(int i=0;i<size;i++){
                degree[i]+=(m>>i)&1;
                if(degree[i]+size+1-pos<3)ok=false;
            }
            if(ok&&(j<b||sizeOf(col[j])+sizeOf(m)<=4)){
                col[j]|=m<<offset;
                label(g,offset,ids,pos+1,j>=b&&first(adj[j])==g?m:1,degree);
                col[j]^=m<<offset;
            }
            for(int i=0;i<size;i++)degree[i]-=(m>>i)&1;
        }
    }

    void lift(){
        supplies(parts,0,[&](K& a,int entries){
            contracts++;
            require(entries==b+k);
            for(int j=b;j<n;j++)a[k+j]=col[j];
            extend(a,0,0,0,0);
        });
    }
    // Give each original column a subset of the incident agents of
    // its virtual column. Require the union to equal the virtual mask.
    void extend(K& a,int slot,int i,int pos,int seen){
        if(slot==b){consider(a,k+n);return;}
        int saved=a[i];
        for(int y=col[slot];;y=(y-1)&col[slot]){
            if(sizeOf(saved|y)<=4){
                a[i]=saved|y;
                if(pos==parts[slot]){
                    if((seen|y)==col[slot])extend(a,slot+1,i+1,0,0);
                }else extend(a,slot,i+1,pos+1,seen|y);
            }
            if(!y)break;
        }
        a[i]=saved;
    }
};
void compressed(){
    for(int k=0;k<=3;k++)for(auto p:shapes(k))for(auto q:shapes(6-k))if(q.size()>=3){
        Network net;
        net.run(k,p,q);
    }
}


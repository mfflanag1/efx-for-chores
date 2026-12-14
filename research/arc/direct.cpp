// Independent check. All owner labels, no symmetry reduction.
// Guess the set of obstructing size-three masks as a bitset.
// Test the actual cheap demands on every subset after adding necessary copies.
#include <algorithm>
#include <array>
#include <iostream>
#include <set>
#include <stdexcept>
#include <vector>
using namespace std;
int pc(int x){return __builtin_popcount((unsigned)x);}
vector<int> atoms,three,rest;
int j,L;
long long prefixes,extra,finished;
int item[16],adj[16];
int cap(int z){
    int k=pc(z);
    if(k==5)return L;
    return min(k+j+2,2*k+1);
}
bool matching(int available,int need){
    if(!need)return true;
    while(pc(available)>=2*need){
        int k=__builtin_ctz((unsigned)available);
        available^=1<<k;
        for(int a=adj[k]&available;a;a&=a-1)
            if(matching(available^(a&-a),need-1))return true;
    }
    return false;
}
void add(int n,int v){
    item[n]=v;
    adj[n]=0;
    for(int i=0;i<n;i++){
        adj[i]&=~(1<<n);
        if(!(item[i]&v)){
            adj[i]|=1<<n;
            adj[n]|=1<<i;
        }
    }
}
int internal(int n,int z){
    int s=0;
    for(int i=0;i<n;i++)s+=!(item[i]&~z);
    return s;
}
void finish(int n){
    prefixes++;
    int test[32]={},d[10],enabled=0;
    for(int z=1;z<32;z++)test[z]=internal(n,z);
    int need=0;
    for(int t:rest){
        bool feasible=true;
        for(int z=1;z<32;z++)if(test[z]>pc(z)+(j==2?4:3)*pc(z&~t))feasible=false;
        if(feasible)need|=1<<(find(rest.begin(),rest.end(),t)-rest.begin());
    }
    for(int i=0;i<10;i++){
        d[i]=(j==2?4:7)-test[three[i]];
        if(d[i]<=0||n+d[i]>L)continue;
        for(int k=0;k<10;k++)if((need>>k&1)&&!(rest[k]&~three[i]))enabled|=1<<i;
    }
    for(int A=enabled;;A=(A-1)&enabled){
        int m=n,miss=need;
        for(int a=A;a;a&=a-1){
            int i=__builtin_ctz((unsigned)a);
            m+=d[i];
            if(m>L)break;
            for(int k=0;k<10;k++)if(!(rest[k]&~three[i]))miss&=~(1<<k);
        }
        if(!miss&&m<=L){
            extra++;
            m=n;
            for(int i=0;i<10;i++)if(A>>i&1)for(int k=0;k<d[i];k++)add(m++,three[i]);
            bool good=!matching((1<<m)-1,j);
            for(int z=1;good&&z<32;z++)if(internal(m,z)>cap(z))good=false;
            if(good){
                for(int t:rest){
                    bool fits=true;
                    for(int z=1;z<32;z++)if(internal(m,z)>pc(z)+(j==2?4:3)*pc(z&~t))fits=false;
                    if(fits)throw runtime_error("not obstructed");
                }
                bool star=false;
                for(int a=1;a<=16;a*=2)if(internal(m,a)==3){
                    bool ok=m==11&&j==3;
                    for(int b=1;b<=16;b*=2)if(a!=b)ok&=internal(m,a|b)==5;
                    star|=ok;
                }
                if(!star)throw runtime_error("unclassified");
                finished++;
            }
        }
        if(!A)break;
    }
}
void visit(int idx,int n){
    if(idx==(int)atoms.size()){finish(n);return;}
    visit(idx+1,n);
    int v=atoms[idx];
    for(int m=n;m<L;){
        add(m++,v);
        if(matching((1<<m)-1,j))return;
        for(int z=v;z<32;z++)if(!(v&~z)&&internal(m,z)>cap(z))return;
        visit(idx+1,m);
    }
}
int main(){
    for(int k:{2,1})for(int m=1;m<32;m++)if(pc(m)==k)atoms.push_back(m);
    for(int m=1;m<32;m++)if(pc(m)==3)three.push_back(m);
    for(j=2;j<=3;j++){
        L=11+j;
        rest.clear();
        for(int m=1;m<32;m++)if(pc(m)==5-j)rest.push_back(m);
        prefixes=extra=finished=0;
        visit(0,0);
        if(prefixes!=(j==2?45411:264804)||extra!=(j==2?0:2995)||finished!=(j==2?0:75))
            throw runtime_error("unexpected census size");
        cout<<j<<" labelled small profiles "<<prefixes<<" candidate extensions "<<extra<<" exceptions "<<finished<<endl;
    }
    cout<<"PASS\n";
}

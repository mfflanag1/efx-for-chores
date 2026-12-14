// Exhaust the two four-owner visible multisets independently of the Python solver.
// Direct pile enumeration and ordinary Hall inequalities, no compression.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
using namespace std;
int pc(int x){return __builtin_popcount((unsigned)x);}
int x[11],view[16];
int choose_mask(int D,int R){
    int best=0;
    for(int i=0;i<4;i++)if((R>>i)&1){
        if(pc(D&view[1<<i])>=pc(D)-1) best|=1<<i;
    }
    return best;
}
bool direct(int n,int size){
    // A distinguished visible pile, then three cheap bases of length 2 or 3.
    const int all=(1<<n)-1;
    for(int D=(1<<size)-1;D<=all;){
        int common=15;
        for(int z=D;z;z&=z-1)common&=x[__builtin_ctz((unsigned)z)];
        if(pc(common)<=1){
            int accept=choose_mask(D,common?common:15);
            for(int p=accept;p;p&=p-1){
                int rest=15^(p&-p);
                bool fits=true;
                for(int a=rest;a;a=(a-1)&rest){
                    int neighbors=pc(view[a]&~D);
                    if(neighbors<2*pc(a)||n-size-neighbors>3*(3-pc(a))){fits=false;break;}
                }
                if(fits)return true;
            }
        }
        int b=D&-D,c=D+b;
        D=c|(((c^D)>>2)/b);
    }
    return false;
}
array<int64_t,5> countcases{};
void evaluate(int n){
    countcases[0]++;
    int intersection=15;
    for(int i=1;i<=8;i*=2)view[i]=0;
    for(int z=0;z<n;z++){
        intersection&=x[z];
        for(int a=x[z];a;a&=a-1)view[a&-a]|=1<<z;
    }
    for(int a=1;a<=15;a++){
        view[a]=view[a&-a]|view[a&(a-1)];
        int k=pc(a),q=pc(view[a]);
        if(q<k+n-7||n-q>3*(4-k))return;
    }
    countcases[1]++;
    if(intersection){
        int root=intersection&-intersection;
        // All possible numbers of ordinary second slots including the shifted case.
        for(int extras=0;extras<=3;extras++){
            int d=15-root,chosen=0;
            for(int k=0;k<extras;k++){chosen|=d&-d;d&=d-1;}
            for(int a=1;a<=15;a++){
                int demand=pc(a)+pc(chosen&a)+((a&root)?n-4-extras:0);
                if(demand>pc(view[a]))throw runtime_error("universal");
            }
        }
        if(n==11)for(int a=1;a<=15;a++){
            int demand=pc(a)+3*!!(a&root);
            int d=15-root;
            demand+=3*!!(a&(d&-d));
            d&=d-1;
            demand+=!!(a&(d&-d));
            if(demand>pc(view[a]))throw runtime_error("shift");
        }
        countcases[2]++;
    }else if(direct(n,3))countcases[3]++;
    else if(direct(n,4))countcases[4]++;
    else throw runtime_error("no visible pile");
}
void generate(int n,int k,int start){
    if(k==n){evaluate(n);return;}
    for(int m=start;m<16;m++){
        x[k]=m;
        generate(n,k+1,m);
    }
}
int main(){
    cout<<"visible total eligible universal triple quadruple\n";
    for(int n:{10,11}){
        countcases.fill(0);
        generate(n,0,1);
        cout<<n;
        for(auto c:countcases)cout<<" "<<c;
        cout<<"\n";
    }
    cout<<"PASS\n";
}

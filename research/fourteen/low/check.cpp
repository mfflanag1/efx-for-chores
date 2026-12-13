#include "domain.hpp"
using Piles=array<int,6>;
constexpr int all=(1<<14)-1;
long long checked=0,misses=0,assignments=0;
struct Solve {
    const Inv& m;
    const int* r;
    int n;
    Piles out{};
    void verify(){
        int seen=0;
        for(int b:out){insist(b>0 && !(b&seen));seen|=b;}
        insist(seen==all);
        for(int i=0;i<6;i++)for(int t=0;t<=1;t++){
            // cost = highs + t * length at (0,1) and (1,2)
            int costs[6],u=out[i];
            for(int j=0;j<6;j++)costs[j]=bits(out[j]&~r[i])+t*bits(out[j]);
            for(int w=u;w;w-=low(w))
                for(int c:costs){
                    insist(costs[i]-t-int(!(low(w)&r[i]))<=c);
                    ++checked;
                }
        }
        ++assignments;
    }
    // Each of these pairs has a high item for every observer.
    bool pairs(int left,int agents,int pure=0){
        if(!left)return true;
        int j=ix(agents),x=low(left);
        for(int rest=left^x;rest;rest-=low(rest)){
            int y=low(rest);
            if(m[ix(x)]&m[ix(y)]&~pure)continue;
            out[j]=x|y;
            if(pairs(left^x^y,agents-low(agents),pure))return true;
            if(!m[ix(y)])break;
        }
        return false;
    }
    bool two(int left,int agents,int need,int pure=0){
        if(!need)return pairs(left,agents,pure);
        for(int owners=agents;owners;owners-=low(owners)){
            int i=ix(owners);
            for(int a=left&r[i];a;a-=low(a))for(int b=a-low(a);b;b-=low(b)){
                int pair=low(a)|low(b);
                for(int spare=left^pair;spare;spare-=low(spare)){
                    int z=low(spare);
                    if((m[ix(a)]&m[ix(b)]&m[ix(z)])&~((1<<i)|pure))continue;
                    out[i]=pair|z;
                    if(two(left^out[i],agents^(1<<i),need-1,pure|((z&r[i])?(1<<i):0)))return true;
                    if(m[ix(z)]==0)break;
                }
            }
        }
        return false;
    }
    bool four(){
        for(int i=0;i<6;i++)if(bits(r[i])>=4)
            for(int w=r[i];w;w=(w-1)&r[i])if(bits(w)==4){
                int lo=63;
                for(int y=w;y;y-=low(y))lo&=m[ix(y)];
                if(lo!=(1<<i))continue;
                out[i]=w;
                if(pairs(all^w,63^(1<<i)))return true;
            }
        return false;
    }
};
void solve(const Inv&m,const int*r,int n){
    Solve s{m,r,n};
    if(s.two(all,63,2)||s.four()){s.verify();return;}
    if(++misses<=20){for(int j:m)cerr<<j<<" ";cerr<<endl;}
}
int main(int argc,char**argv){
    insist(argc==2);int i=atoi(argv[1]);Domain d;d.run(i,solve);
    cout<<"assignments "<<assignments<<" tests "<<checked<<" missed "<<misses<<endl;
    return misses!=0;
}


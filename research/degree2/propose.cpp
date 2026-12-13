// Find candidate partitions.  Adapted from fifteen/eleven/local.cpp.
// The separate verifier needs only the resulting run lengths and owner words.
#include <string>
#include <array>
#include <algorithm>
#include <iostream>
#include <cstdlib>
#include <cstdint>
using namespace std;
inline int lo(int s){return s&-s;}
inline int wt(int s){return __builtin_popcount((unsigned)s);}
inline int id(int s){return __builtin_ctz((unsigned)s);}
void need(bool ok){if(!ok)abort();}
using A=array<int,5>;
int k,m,n,bound;
int x[16]{};
A r{},p{};
uint64_t raw,passed,miss,runs;
bool fill(int agents,int left,int need3,int forced,int pure){
    if(!agents)return !left;
    int bit=lo(agents),i=id(bit);
    if(wt(agents)>need3){
        int first=(forced&bit)?(left&r[i]):left;
        for(int u=first;u;u-=lo(u))for(int v=u-lo(u);v;v-=lo(v)){
            int cheap=x[id(u)]&x[id(v)];
            if(cheap&~(agents|pure))continue;
            p[i]=lo(u)|lo(v);
            if(fill(agents^bit,left^p[i],need3,forced|cheap,pure|(cheap&bit)))return true;
            if(!x[id(v)])break;
        }
    }
    if(need3){
        for(int u=left&r[i];u;u-=lo(u))for(int v=u-lo(u);v;v-=lo(v)){
            int a=lo(u)|lo(v),both=x[id(u)]&x[id(v)];
            int more=left^a;
            if(forced&bit)more&=r[i];
            for(int w=more;w;w-=lo(w)){
                int cheap=both&x[id(w)];
                if(cheap&~(agents|pure))continue;
                p[i]=a|lo(w);
                if(fill(agents^bit,left^p[i],need3-1,forced|cheap,pure|(cheap&bit)))return true;
                if(!x[id(w)])break;
            }
        }
    }
    return false;
}
bool valid(){
    int mask=0;
    for(int i=0;i<k;i++){
        if((p[i]&mask)||wt(p[i])<2||wt(p[i])>3)return false;
        mask|=p[i];
    }
    if(mask!=(1<<n)-1)return false;
    for(int i=0;i<k;i++){
        int h=wt(p[i]&~r[i]);
        if(!h)continue;
        if(wt(p[i])==3&&h>=2)return false;
        for(int j=0;j<k;j++)if(!(p[j]&~r[i]))return false;
    }
    return true;
}
string last;
int countSame;
void flushRun(){
    if(countSame){cout<<countSame<<' '<<last<<'\n';runs++;}
    countSame=0;
}
void profile(){
    raw++;
    for(int i=1;i<k;i++)if(wt(r[i-1])>wt(r[i]))return;
    int kinds=1;
    for(int j=1;j<m;j++)kinds+=x[j]!=x[j-1];
    if(kinds<k+1)return;
    int row[32]={};
    for(int a=1;a<(1<<k);a++){
        row[a]=row[a^lo(a)]|r[id(a)];
        int b=k-wt(a),lim=b<=1?b:b==2?3:2*b+1;
        if(wt(row[a])<=wt(a)||m-wt(row[a])>lim)return;
    }
    passed++;
    bool found=valid()||fill((1<<k)-1,(1<<n)-1,3,0,0);
    if(!found){
        miss++;
        cerr<<"redirect";
        for(int j=0;j<m;j++)cerr<<' '<<x[j];
        cerr<<'\n';
    }
    string next="Q";
    if(found){
        need(valid());
        next.assign(n,'?');
        for(int i=0;i<k;i++)for(int z=p[i];z;z-=lo(z))next[id(z)]='0'+i;
    }
    if(next!=last){flushRun();last=next;}
    countSame++;
}
void generate(int pos,int start){
    if(pos==m){profile();return;}
    for(int v=start;v<=bound;v++){
        x[pos]=v;
        for(int u=v;u;u-=lo(u))r[id(u)]|=1<<pos;
        generate(pos+1,v);
        for(int u=v;u;u-=lo(u))r[id(u)]^=1<<pos;
    }
}
int main(){
    for(k=3;k<=5;k++)for(m=k+4;m<=min(k+5,2*k+1);m++){
        raw=passed=miss=runs=0;
        n=2*k+3;
        bound=(1<<k)-1-(k==5);
        p={};last.clear();fill(x,x+16,0);
        generate(0,1);
        flushRun();
        cerr<<"k "<<k<<" m "<<m<<" raw "<<raw<<" kept "<<passed<<" Q "<<miss<<" runs "<<runs<<endl;
    }
    need(cout.good());
}

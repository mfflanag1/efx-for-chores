#pragma once
#include <algorithm>
#include <array>
#include <vector>
#include <iostream>
#include <cstdlib>
using namespace std;
using Inv=array<int,14>;
using Parts=vector<int>;
inline int bits(int x){return __builtin_popcount((unsigned)x);}
inline int low(int x){return x&-x;}
inline int ix(int x){return __builtin_ctz((unsigned)x);}
inline void insist(bool b){if(!b)abort();}
template<class F> void parts(int k,int bound,Parts& pre,F fn){
    if(!k){fn(pre);return;}
    for(int b=min(k,bound);b;--b){
        pre.push_back(b);parts(k-b,b,pre,fn);pre.pop_back();
    }
}
template<class F> void parts(int k,F fn){Parts p;parts(k,k,p,fn);}

struct Domain {
    long long raws=0,allowed=0,types=0;
    long long hist[15]={};
    Inv m{};
    int a=0,k=0,h=0,n=0,block[6]{},begin[6]{};
    Parts split;
    using Callback=void(*)(const Inv&,const int*,int);
    Callback found=nullptr;
    void candidate(){
        ++raws;
        unsigned long long labels=0;
        for(int j=0;j<n;j++)labels|=1ULL<<m[j];
        if(__builtin_popcountll(labels)<8)return;
        int row[6]={},u[64]={};
        for(int j=0;j<n;j++)
            for(int b=m[j];b;b-=low(b))row[ix(b)]|=1<<j;
        int dup=-1;
        for(int i=0;i<6;i++){
            if(bits(row[i])<2)return;
            for(int j=0;j<i;j++){
                int d=bits(row[i]^row[j]);
                if(d==1)return;
                if(d==0){if(dup!=-1)return;dup=i;}
            }
        }
        if(dup>=0)for(int r:row)if(r!=row[dup] && !(r&~row[dup]) && bits(row[dup]^r)<=2)return;
        int scarce=0,blocked[6]={};
        for(int s=1;s<64;s++){
            u[s]=u[s-low(s)]|row[ix(s)];
            int gap=bits(u[s])-bits(s);
            if(gap<=0)return;
            if(gap==1)scarce|=s;
            if(gap<=3)for(int z=s;z;z-=low(z))blocked[ix(z)]|=s;
        }
        for(int z=63^scarce;z;z-=low(z))if((blocked[ix(z)]|low(z)|scarce)!=63)return;
        ++allowed;++hist[n];
        Inv full=m;fill(full.begin()+n,full.end(),0);
        found(full,row,n);
    }
    template<class F> void fillblock(int first,int size,int count,int start,F &done){
        if(!count){done();return;}
        for(int x=start;x<(1<<size);x++)if(bits(x)<=4){
            m[n++]=x<<first;
            fillblock(first,size,count-1,x,done);
            n--;
        }
    }
    template<class F> void components(int b,int first,F &done){
        if(b==a){done();return;}
        int size=block[b];
        begin[b]=n;
        auto next=[&](){components(b+1,first+size,done);};
        fillblock(first,size,size+1,1,next);
    }
    void separated(){
        for(k=1;k<=6;k++)parts(k,[&](const Parts& p){
            a=int(p.size());copy(p.begin(),p.end(),block);
            int d=6-k;
            if(k+a+(d?d+3:0)<10)return;
            auto other=[&](){
                if(d==0){candidate();return;}
                for(int b=d+1;b<=d+3;b++)if(n+b>=10){
                    auto last=[&](){candidate();};
                    fillblock(k,d,b,1,last);
                }
            };
            components(0,0,other);
        });
    }
    void extra(int j,int bound){
        if(j==bound){candidate();return;}
        extra(j+1,bound);
        if(bits(m[j])<4){m[j]|=32;extra(j+1,bound);m[j]^=32;}
    }
    void one(){
        k=5;
        parts(k,[&](const Parts& p){
            a=int(p.size());if(a<2)return;copy(p.begin(),p.end(),block);
            auto other=[&](){
                int before=n;
                while(n<14)m[n++]=32;
                for(;n>=max(10,before);n--)extra(0,before);
                n=before;
            };
            components(0,0,other);
        });
    }

    // Virtual items occupy 0,...,a-1. Other columns only touch agents outside the blocks.
    int v[14]{},nb[6]{};
    void expand(int b,int mask){
        if(!mask){
            if(b+1<a)expand(b+1,v[b+1]);
            else candidate();
            return;
        }
        int bit=low(mask);
        for(int z=1;z<(1<<(block[b]+1));z++){
            bool ok=true;
            for(int x=z;x;x-=low(x)){
                int &w=m[begin[b]+ix(x)];
                w|=bit;
                if(bits(w)>4)ok=false;
            }
            if(ok)expand(b,mask^bit);
            for(int x=z;x;x-=low(x))m[begin[b]+ix(x)]^=bit;
        }
    }
    void terminal(int cols){
        if(k+cols<10||k+cols>14)return;
        int touched=0;
        for(int j=0;j<cols;j++)touched+=v[j]!=0;
        if(touched<=h+3 || touched>h+int(split.size())+1)return;
        ++types;
        for(int j=a;j<cols;j++)m[n++]=v[j];
        if(a)expand(0,v[0]);else candidate();
        n-=cols-a;
    }
    void place(int i,int first,int cols){
        if(i==int(split.size())){terminal(cols);return;}
        int b=split[i],d=b+2;
        for(int z=0;z<(1<<cols);z++){
            int newcols=cols+d-bits(z);
            if(newcols<cols||newcols+k>14)continue;
            bool ok=true;
            for(int j=0;j<i;j++)if(bits(z&nb[j])>1){ok=false;break;}
            if(!ok)continue;
            nb[i]=z|((1<<newcols)-(1<<cols));
            int ids[6]{},idx=0;
            for(int r=nb[i];r;r-=low(r))ids[idx++]=ix(r);
            insist(idx==d);
            decorate(i,first,cols,newcols,ids,0,1);
        }
    }
    void decorate(int i,int first,int old,int next,const int* ids,int pos,int start){
        int b=split[i];
        if(pos==b+2){
            for(int p=first;p<first+b;p++){
                int cnt=0;
                for(int t=0;t<b+2;t++)cnt+=(v[ids[t]]>>p)&1;
                if(cnt<3)return;
            }
            place(i+1,first+b,next);
            return;
        }
        int j=ids[pos];
        for(int x=start;x<(1<<b);x++){
            v[j]|=(x<<first);
            if(j<a||bits(v[j])<=4)
                decorate(i,first,old,next,ids,pos+1,j<old?1:x);
            v[j]^=(x<<first);
        }
    }
    void compressed(){
        for(k=0;k<=3;k++)parts(k,[&](const Parts& p){
            a=int(p.size());copy(p.begin(),p.end(),block);
            h=6-k;
            parts(h,[&](const Parts& q){
                if(q.size()<3)return;
                split=q;
                auto other=[&](){place(0,k,a);};
                components(0,0,other);
            });
        });
    }
    void run(int mode,Callback f){
        found=f;
        if(mode==0)separated();
        else if(mode==1)one();
        else if(mode==2)compressed();
        else abort();
        cout<<"branch "<<mode<<" compressed "<<types<<" raw "<<raws<<" retained "<<allowed<<" hist";
        for(int j=10;j<=14;j++)cout<<" "<<hist[j];
        cout<<endl;
    }
};


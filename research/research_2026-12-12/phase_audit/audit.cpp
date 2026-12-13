// Independent exhaustive search for EFX and fPO. C++17, no project imports.
// Internally columns are D,H,X,Y, sorted by the encoded counts on each side.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <random>
#include <string>
#include <vector>
using namespace std;
using Vec = array<int,4>;
using Side = array<int,2>;
using Ratio = pair<int,int>;
const int INF=1<<25;
struct Profile {
    int a,b,n;
    Ratio u,v;
    Side w[4];
    Profile(int a,int b,Ratio u, Ratio v):a(a),b(b),n(a+b),u(u),v(v) {
       w[0]={u.second,v.second}; w[1]={u.first,v.first};
       w[2]={u.second,v.first};  w[3]={u.first,v.second};
    }
    Side cost(Vec p) const {
       Side s={0,0}; for (int j=0;j<4;j++) for (int side=0;side<2;side++) s[side]+=w[j][side]*p[j];
       return s;
    }
    bool inversion(int i,int j) const {
       return int64_t(w[i][0])*w[j][1] > int64_t(w[i][1])*w[j][0];
    }
    int trim(Vec p,int side) const {
       int t=0; for(int j=0;j<4;j++) if(p[j]) { --p[j]; t=max(t,cost(p)[side]); ++p[j]; }
       return t;
    }
    bool direct(const vector<Vec>& alloc,Vec target) const {
       assert(int(alloc.size())==n);
       for (int i=0;i<n;i++) {
          Vec p=alloc[i]; int side=(i>=a);
          for (int j=0;j<4;j++) {
             assert(p[j]>=0);
             target[j]-=p[j];
             if(!p[j])continue;
             --p[j]; int t=cost(p)[side]; ++p[j];
             for (const auto& q:alloc) if(t>cost(q)[side])return false;
             if(!side) for (int z=a;z<n;z++)for(int l=0;l<4;l++)if(alloc[z][l]&&inversion(j,l))return false;
          }
       }
       assert((target==Vec{}));return true;
    }
};
struct Oracle : Profile {
    Vec inventory;
    vector<Vec> alloc;
    int64_t nodes=0;
    bool fpo;
    Oracle(Profile p):Profile(p),alloc(n){}
    // Build arbitrary bundles by weak compositions. Prune only after a pairwise
    // EFX or strict inversion conflict. Symmetry orders bundles of identical owners.
    bool complete(int i,Vec rem,Vec lower,Side lo,Side hi) {
       ++nodes;
       bool side=i>=a;
       Vec bound={};
       if(i>0 && i!=a)bound=alloc[i-1];
       int same=side?n-i:a-i;
       // Enforce ordering by D,H,X,Y. The D coordinate can be no more
       // than the average count of available D for remaining same-side agents.
       Vec first= i+1==n?rem:bound;
       for (int d=first[0];d<=rem[0]/same;d++)
       for (int h=i+1==n?rem[1]:0;h<=rem[1];h++)
       for (int x=i+1==n?rem[2]:0;x<=rem[2];x++)
       for (int y=i+1==n?rem[3]:0;y<=rem[3];y++) {
          Vec p={d,h,x,y}; if(p<bound)continue;
          if(fpo&&side) {
             bool inv=false;
             for (int j=0;j<4;j++) if(lower[j]) for(int k=0;k<4;k++)if(p[k]&&inversion(j,k))inv=true;
             if(inv)continue;
          }
          Side c=cost(p),L=lo,H=hi;
          for (int s=0;s<2;s++) L[s]=min(L[s],c[s]);
          H[side]=max(H[side],trim(p,side));
          if(L[0]<H[0]||L[1]<H[1])continue;
          alloc[i]=p; if(i+1==n)return true;
          Vec r=rem,used=lower;
          for (int j=0;j<4;j++) {r[j]-=p[j];if(!side)used[j]+=p[j];}
          if(fpo&&!side) {
             bool inv=false;
             for(int j=0;j<4;j++)if(r[j])for(int k=0;k<4;k++)if(used[k]&&inversion(k,j)){inv=true;break;}
             if(inv&&i+1==a)continue;
          }
          Side remcost=cost(r);
          if(remcost[0]<H[0]*(n-i-1)||remcost[1]<H[1]*(n-i-1))continue;
          if(complete(i+1,r,used,L,H))return true;
       }
       return false;
    }
    bool solve(Vec V,bool checkpo=true) {
       inventory=V;fpo=checkpo;
       bool exists=complete(0,V,Vec{},Side{INF,INF},Side{});
       if(exists&&fpo) assert(direct(alloc,V));
       return exists;
    }
};
void search(int a,int b,Ratio u,Ratio v,int lim) {
   Oracle o(Profile(a,b,u,v));
   int checked=0;
   for(int m=0;m<=lim;m++)
   for(int h=1;h<m;h++)
   for(int y=0;y<m-h;y++){
      Vec V={m-h-y,h,0,y}; ++checked;
      if(!o.solve(V)) {
         cout<<"a="<<a<<" b="<<b<<" u="<<u.first<<"/"<<u.second<<" v="<<v.first<<"/"<<v.second<<" FAIL D="<<V[0]<<" H="<<h<<" Y="<<y<<" checked="<<checked<<" nodes="<<o.nodes<<endl;return;
      }
   }
   cout<<"a="<<a<<" b="<<b<<" u="<<u.first<<"/"<<u.second<<" v="<<v.first<<"/"<<v.second<<" PASS m<="<<lim<<" checked="<<checked<<" nodes="<<o.nodes<<endl;
}
using Group=vector<Vec>;
int minimum(const Profile& p,const Group& g,int side) {
    int m=INF;for(auto q:g)m=min(m,p.cost(q)[side]);return m;
}
int trimmed(const Profile& p,const Group& g,int side) {
    int m=0;for(auto q:g)m=max(m,p.trim(q,side));return m;
}
void add(const Profile& p,Group& g,int side,int j) {
    // Tie resolution different from the source implementation.
    int k=0;
    for(int i=1;i<int(g.size());i++){
        int x=p.cost(g[i])[side],y=p.cost(g[k])[side];
        if(x<y||(x==y&&g[i][1]>=g[k][1]))k=i;
    }
    ++g[k][j];
}
Group greedy(const Profile& p,Vec v,int side) {
    Group g(side?p.b:p.a);
    for(int j:(side?Vec{1,2,3,0}:Vec{1,3,0,2}))for(int i=0;i<v[j];i++)add(p,g,side,j);
    return g;
}
int minimumsize(const Group& g){
    int m=INF;for(auto q:g)m=min(m,accumulate(q.begin(),q.end(),0));return m;
}
map<string,long long> stats;
Group nextH(const Profile& p,Vec old,bool prevHH,bool& nowHH,int atrim=INF) {
    auto B=greedy(p,old,1);
    Vec z=old;++z[1];
    auto G=greedy(p,z,1);nowHH=false;
    int b=p.b,q=old[1]/b,c=old[1]%b,y=old[3],K=minimumsize(B);
    int x=p.v.first,d=p.v.second,t=(x+d-1)/d,g=x/d;
    if(prevHH) {
        ++stats["following_pair"];
        int bound=(c==0?q+1:q+2);
        assert(trimmed(p,G,1)<=x*bound);return G;
    }
    if(trimmed(p,G,1)<=x*K)return G;
    assert(c>0&&K==q+1&&y<=c-1+(b-c)*(g+1)&&y>=c+2+(b-c-1)*(g+1));
    if(y>=c-1+(b-c)*t || (y>=(b-c)*t && atrim<=K*p.u.first)) {
        nowHH=true;++stats["pair"];
        int seedunits=min(c-1,y-(b-c)*t);
        int spare=y-seedunits-(b-c)*t;
        if(seedunits<c-1)++stats["partial_pair"];
        Group R(b,Vec{0,q,0,t});
        R[0]={0,q+2,0,0};
        for(int i=1;i<c;i++)R[i]={0,q+1,0,int(i<=seedunits)};
        for(int i=0;i<spare;i++)++R[c+i][3];
        assert(trimmed(p,R,1)<=x*K&&minimum(p,R,1)>=x*K&&minimumsize(R)>=K+int(seedunits==c-1));
        return R;
    }
    if(y<(b-c)*t){
        ++stats["lookback"];
        assert(y>=2*b+1&&c+1<=p.a);
    }
    assert(trimmed(p,G,1)<=x*K+d);
    return G;
}
void scan(Profile p,Vec V,bool enhanced) {
    ++stats[enhanced?"extension_profiles":"base_profiles"];
    Vec A=V,B={};
    Group gb(p.b);bool hh=false;
    auto test=[&](){
        auto ga=greedy(p,A,0);
        if(trimmed(p,ga,0)>minimum(p,gb,0))return false;
        ga.insert(ga.end(),gb.begin(),gb.end());
        if(!p.direct(ga,V)){
            cerr<<"failure "<<p.a<<" "<<p.b<<" "<<p.u.first<<"/"<<p.u.second<<" "<<p.v.first<<"/"<<p.v.second<<" inventory DHXY";for(auto x:V)cerr<<" "<<x;cerr<<endl;
            abort();
        }
        return true;
    };
    if(test())return;
    for(int j:Vec{3,1,0,2})for(int i=0;i<V[j];i++) {
        if(j==1&&enhanced){bool prior=hh; Vec na=A;--na[1];gb=nextH(p,B,prior,hh,trimmed(p,greedy(p,na,0),0));}
        ++B[j];--A[j];
        if(j==0)add(p,gb,1,0);
        else if(j!=1||!enhanced)gb=greedy(p,B,1);
        if(test())return;
    }
    abort();
}
void run() {
    vector<pair<Ratio,Ratio>> base={{{2,1},{11,6}},{{11,6},{3,2}},{{4,3},{9,7}},{{12,11},{1,1}},{{8,1},{2,1}},{{4,1},{1,1}},{{1000002,1000000},{1000001,1000000}}};
    for(auto [u,v]:base)for(int a=1;a<=4;a++)for(int b=1;b<=4;b++)
    for(int d=0;d<=12;d++)for(int h=0;h+d<=12;h++)for(int x=0;x+h+d<=12;x++)for(int y=0;y+x+h+d<=12;y++)
        scan(Profile(a,b,u,v),{d,h,x,y},false);
    for(int k=1;k<=6;k++)for(int a=1;a<=3;a++)for(int b=1;b<=3;b++){
        Ratio v={6*k*(k+1)+6*(k+1)+1,6*k*(k+1)},u={v.first+1,v.second};
        Oracle o(Profile(a,b,u,v));
        Vec V={a*(k+2)-1,b*k+1,0,0};
        if(k==1)V={3*a-1,b+1,0,0};
        assert(!o.solve(V));++stats["band_fails"];
    }
    for(int t=3;t<=7;t++)for(int a=1;a<=4;a++)for(int b=1;b<=4;b++) {
        Ratio v={10*t-9,10};
        Oracle o(Profile(a,b,{10*t-1,10},v));
        assert(!o.solve({a*t-1,b+1,0,0}));++stats["samefloor_fails"];
        Oracle h(Profile(a,b,{max(a+2,t+1),1},v));
        if(a<t-1){
            assert(!h.solve({a+1,a+b-1,0,1}));++stats["shortA_fails"];
        }
        if(b>=2&&b<t-1){
            assert(!h.solve({a+1,a+b-1,0,b+1}));++stats["shortB_fails"];
        }
    }
    for(int t=3;t<=8;t++)for(int a:{t-1,t,t+1})for(int b:{1,t-1,t,t+1})
    for(auto [u,v]:vector<pair<Ratio,Ratio>>{{{t,1},{10*t-9,10}},{{t,1},{10*t-1,10}},{{10*t+1,10},{t,1}},{{2*t,1},{t,1}}}){
        Profile p(a,b,u,v);
        for(int d=0;d<=10;d++)for(int h=0;h+d<=10;h++)for(int x=0;x+h+d<=10;x++)for(int y=0;y+x+h+d<=10;y++)
            scan(p,{d,h,x,y},true);
        for(int c=1;c<b;c++)for(int q=0;q<3;q++){
            int height=q+1;
            for(int y=max(0,c-1+(b-c)*t-t);y<=c-1+(b-c)*(t+1);y++){
                int H=q*b+c;
                bool hh=false;nextH(p,{0,H,0,y},false,hh);
                if(hh){bool z=false;nextH(p,{0,H+1,0,y},true,z);}
                ++stats["transitions"];
                if(q==0)for(int extra:{0,1,2})
                    scan(p,{a+extra,H+a*height,0,y},true);
            }
        }
    }
    mt19937 rng(12122026);
    for(int repetition=0;repetition<12000;repetition++){
        int t=3+rng()%6, a=t-1+rng()%6, b=rng()%6?t-1+rng()%6:1;
        Ratio u={t*1000+int(rng()%3001),1000},v={t*1000-int(rng()%1000),1000};
        if(u==v)++u.first;
        Profile p(a,b,u,v);
        int q=rng()%3, c=rng()%b;
        int y=max(0,(b-c)*t+c+int(rng()%7)-3);
        int h=q*b+c+(q+1)*a+int(rng()%(a+1))-a;
        int d=rng()%(a*t+1),x=rng()%(a+1);
        scan(p,{d,h,x,y},true);++stats["random_profiles"];
    }
    for(auto &kv:stats)cout<<kv.first<<" "<<kv.second<<endl;
}
int main(int argc,char**argv) {
   if(argc>1&&string(argv[1])=="search") {
     int a=stoi(argv[2]),b=stoi(argv[3]);
     search(a,b,{stoi(argv[4]),stoi(argv[5])},{stoi(argv[6]),stoi(argv[7])},stoi(argv[8]));
   } else run();
   return 0;
}

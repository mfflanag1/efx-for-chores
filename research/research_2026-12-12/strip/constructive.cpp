// Replay the proof on critical H steps. Vector order D,H,X,Y. Use exact
// integer rows. The independent audit supplies ordinary schedules and the
// literal verifier, with no reliance on our branch bounds for acceptance.
#define main original_audit_main
#include "../phase_audit/audit.cpp"
#undef main
#include <random>
map<string,long long> hits;
void test(int a,int b,int u,int z,int den,int K,int N,int y,int w,int X,int c){
 int t=(z+den-1)/den, P=(den-1)/(den*u-z);
 if(b+2>t||u<t||a+1<u||b<P+1||a<(P+1)*u-b-2||w<X||X<0||N<1)return;
 assert(z<den*u);
 hits["inputs"]++;
 Profile p(a,b,{u,1},{z,den});
 int qb=b*(K-1);
 Vec initial={w-X,N+qb+c,X,y};
 Group old=greedy(p,{0,qb+c,0,y},1);
 if(minimumsize(old)!=K)return;
 auto g=greedy(p,{w-X,N,X,0},0);
 if(trimmed(p,g,0)<=u*K)return;
 if(y>=2*b){
    auto earlier=greedy(p,{w-X,N+c,X,0},0);
    if(trimmed(p,earlier,0)<=u*(K-1+y/b))return;
 }
 auto A=greedy(p,{w-X,N-1,X,0},0);
 auto B=greedy(p,{0,qb+c+1,0,y},1);
 if(trimmed(p,A,0)>minimum(p,B,0))return;
 auto check=[&](string tag){
    Group both=A; both.insert(both.end(),B.begin(),B.end());
    if(!p.direct(both,initial)){
      cerr<<"failure "<<tag<<" "<<a<<" "<<b<<" "<<u<<" "<<z<<"/"<<den<<" "<<K<<" "<<N<<" "<<y<<" "<<w<<" "<<X<<" "<<c<<endl;abort();
    }
    hits[tag]++;
 };
 if(trimmed(p,B,1)<=z*K){check("ordinary");return;}
 assert(c>0&&y>=c+2+(b-c-1)*t&&y<=c-1+(b-c)*t);
 // Fresh A piles are initially filled with D. Restore X, optionally
 // placing one X in every load missing the extra unit.
 auto mark=[&](bool cover=false){
    int r=X;
    if(cover)for(auto &v:A)if(p.cost(v)[0]==u*K){
      assert(v[0]>0&&r>0);v[0]--;v[2]++;r--;
    }
    for(auto&v:A){int q=min(v[0],r);v[0]-=q;v[2]+=q;r-=q;}
    assert(!r);
 };
 if(y>=2*b){
    if(minimum(p,A,0)>=u*K+2 || c<b-1 || y>=3*b){check("many_greedy");return;}
    int s=a*(K+1)-(N-1),x=t+b-2-y;
    assert(s>=1&&s<=b&&w<2*s&&a<2*b&&x>=0&&x<=b-2&&s+x<=a);
    A.assign(a,Vec{0,K+1,0,0});
    for(int j=0;j<s+x;j++)A[j]={ (w+j)/(s+x),K,0,0 };
    B.assign(b,Vec{0,K,0,1});B[0]={0,K-1,0,t};
    for(int j=1;j<=x+1;j++)B[j]={0,K+1,0,0};
    mark();check("many_move_more");return;
 }
 assert(c==b-1 && y>=b+1 && trimmed(p,B,1)==K*z+den);
 int L=u*N+w-a*u*K;
 if(N>a*K||L>=a+u){check("few_greedy");return;}
 assert(L>=a+1);
 int e=L-u;
 if(N>=K+1){
   B=old;A.assign(a,Vec{});A[0]={0,K+1,0,0};
   int h=N-K-1;
   for(int i=1;i<a;i++){
     int j=min(h,K); h-=j;A[i]={(K-j)*u+(i<=e),j,0,0};
   }
   assert(!h);mark();check("few_back");return;
 }
 A.assign(a,Vec{u*K,0,0,0});A[0]={(K-N+1)*u,N-1,0,0};
 for(int i=0;i<e;i++)A[i][0]++;
 if(K>P){mark();check("few_concentrate");return;}
 assert(b>N&&a>=(N+1)*u-b-2);
 if(X>=a-e){mark(true);check("few_mark");return;}
 if(y>=u){
   B.assign(b,Vec{0,K,0,0});B[0]={0,K+1,0,0};B[1]={0,K-1,0,u};
   for(int i=0;i<y-u;i++)B[2+i][3]++;
   mark();check("few_rebalance");return;
 }
 B.assign(b,Vec{0,K,0,0});
 for(int i=0;i<N;i++)B[i]={0,K+1,0,0};
 B[N]={u-y,K-1,0,y};A.assign(a,Vec{});
 for(int i=0;i<a;i++)A[i][0]=(w-u+y+i)/a;
 mark();check("few_cross_D");
}
int main(){
   // Multiples of 1/6, including equality K(u-v)=1.
   for(int b=2;b<=7;b++)for(int u=b+2;u<=11;u++)
    for(int z=6*(b+1)+1;z<6*u;z++){
      int P=5/(6*u-z);
      int amin=max(u-1,(P+1)*u-b-2);
      if(b<=P)continue;
      for(int a:{amin,amin+1})for(int K=1;K<=4;K++)
        for(int N:{1,K,K+1,a*K,a*K+1})for(int y:{b+1,2*b-1,2*b,2*b+1}){
           int w=u*(a*K-N)+a+1;
           for(int x:{0,min(w,a)})test(a,b,u,z,6,K,N,y,w,x,b-1);
        }
    }
   mt19937 engine(12122026);
   auto draw=[&](int bound){return (int)(engine()%bound);};
   for(int i=0;i<25000;i++){
      int b=2+draw(10),u=b+2+draw(6),z=10*(b+1)+1+draw(10*(u-b-1)-1);
      int P=9/(10*u-z),a=max(u-1,(P+1)*u-b-2)+draw(4),K=1+draw(3);
      int c=1+draw(b-1),s=1+draw(b);
      int N=a*(K+1)-s+1,w=a+s-c+draw(4);
      int y=i%2?2*b+draw(b):c+2+(b-c-1)*((z+9)/10)+draw(4);
      test(a,b,u,z,10,K,N,y,w,draw(w+1),c);
   }
   test(13,9,14,25,2,1,20,19,12,0,8);
   for(auto h:hits)cout<<h.first<<" "<<h.second<<endl;
   for(string branch:{"few_mark","few_back","few_concentrate","few_cross_D","few_rebalance","many_move_more","many_greedy","few_greedy"})assert(hits[branch]);
}

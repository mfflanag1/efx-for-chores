// Exercise just the terminal-domain generator. Each line identifies r, m,
// then the six numbers of representatives by empty count z=0,...,5.
#include "../one/domain.hpp"
uint64_t histogram[6];
void take(int n,int z){
    if(n<5||n>14||z<0||z>5||cnt[0]!=z)throw runtime_error("terminal parameters");
    histogram[z]++;
}
int main(){
    for(int r:{0,2,3,4,5})for(int m=r?11:5;m<=(r?9+r:10);m++){
        fill(begin(histogram),end(histogram),0);
        run(r,m);
        cout<<r<<" "<<m;for(auto n:histogram)cout<<" "<<n;cout<<endl;
    }
}

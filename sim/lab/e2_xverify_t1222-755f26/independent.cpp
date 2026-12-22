#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <iomanip>
#include <utility>
using namespace std;
struct Stream {
    uint64_t state;
    double draw(){
        auto z=(state+=0x9e3779b97f4a7c15ULL);
        z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;
        z=(z^(z>>27))*0x94d049bb133111ebULL;
        return ((z^(z>>31))>>11)*0x1p-53;
    }
};
constexpr double e=.08;
double field(int k,double a,double b){
    if(k==0) return a*b;
    if(k==1) return cos(.2*sqrt(2.)*b);
    return cos(.12/sqrt(2.)*(k==2?a+b:a/3+3*b));
}
double kernel(int m,double p,int middle=-2){
    double q=1-e*p, y=e*p/q;
    return pow(q,m)*(1+middle*m*y+.5*m*(m-1)*y*y);
}
void quad(int n,int middle){
    double sum[4]={};
    auto weight=[n](int i){return i==0||i==n?1:2+2*(i%2);};
    for(int i=0;i<=n;i++){
        double row[4]={};
        for(int j=0;j<=n;j++){
            double h=weight(j)*kernel(575,double(i)*j/n/n,middle);
            for(int k=0;k<4;k++) row[k]+=h*field(k,24.*i/n,24.*j/n);
        }
        for(int k=0;k<4;k++) sum[k]+=weight(i)*row[k];
    }
    cout<<n<<','<<middle;
    for(int k=0;k<4;k++){
        sum[k]=4*e*(576*e*sum[k]/(9.*n*n)-.5*(k!=0));
        cout<<','<<sum[k];
    }
    cout<<','<<sum[2]-sum[3]<<'\n';
}
int main(int argc,char **argv){
    cout<<setprecision(16);
    if(argc==1){
        cout<<"panels,middle,quad,light,rest,boost,rest_minus_boost\n";
        for(int n:{256,512,1024,2048}) quad(n,-2);
        quad(2048,-1);
        return 0;
    }
    double table[576];
    for(int i=0;i<576;i++) table[i]=kernel(i,1);
    for(int seed=1;seed<=atoi(argv[1]);seed++){
        Stream rng{uint64_t(seed)};
        cout<<seed;
        for(int k=0;k<4;k++){
            double total=0;
            for(int t=0;t<100;t++){
                pair<double,double> points[576];
                for(auto &p:points) p={24*rng.draw(),24*rng.draw()};
                sort(points,points+576);
                double acc=0;
                for(int i=0;i<576;i++){
                    auto [a,b]=points[i];
                    int count=0;
                    for(int j=0;j<i;j++)
                        count+=(points[j].first<a)&(points[j].second<b);
                    acc+=table[count]*field(k,a,b);
                }
                total+=4*e*(e*acc-.5*(k!=0));
            }
            cout<<','<<total/100;
        }
        cout<<'\n';
    }
}

#include <cmath>
#include <iostream>
#include <vector>
#include <iomanip>
#include <algorithm>
using namespace std;
struct V {
 double x=0,y=0;
 V operator+(V b)const{return {x+b.x,y+b.y};}
 V operator-(V b)const{return {x-b.x,y-b.y};}
 V operator*(double k)const{return {x*k,y*k};}
};
struct M {
 double a=0,b=0,c=0,d=0;
 V operator*(V z)const{return {a*z.x+b*z.y,c*z.x+d*z.y};}
 M operator*(M q)const{
   V x=(*this)*V{q.a,q.c},y=(*this)*V{q.b,q.d};
   return {x.x,y.x,x.y,y.y};
 }
 M operator-(M q)const{return {a-q.a,b-q.b,c-q.c,d-q.d};}
 M inv()const{double t=a*d-b*c;return {d/t,-b/t,-c/t,a/t};}
};
int main(int argc,char **argv){
 const int limit=(argc==2 && std::string(argv[1])=="--loose")?2:40;
 double w,step,extra;
 cout<<setprecision(16);
 while(cin>>w>>step>>extra){
  double k=sqrt(1-w*w),L=M_PI/(w*k);
  int n=2*ceil((L+extra/k)/(2*step));
  double h=step,R=n*h,t=h*h/12;
  vector<V> z(n+1),rhs(n+1),p(n+1);
  vector<M> A(n+1),B(n+1),U(n+1);
  M I{1,0,0,1},D{-2,0,0,-2};
  for(int i=1;i<=n;i++){
   double r=h*i;
   double f=w<.55?.7*k*max(0.,sin(M_PI*min(1.,r/L))/(M_PI*r/L)):
                    .55*k*k/pow(cosh(.45*k*r),2);
   z[i]={r*f,w<.55?max(0.,r-L+1/k):r*(1-k*k/sqrt(1+pow(.42*k*r,2)))};
  }
  if(w<.55){
   z[1].y=h;
   for(int i=1;i<n;i++){
    double f=z[i].x/(i*h);
    z[i+1].y=(2+2*h*h*f*f)*z[i].y-z[i-1].y;
   }
   double scale=h/(z[n].y-z[n-1].y);
   for(auto &a:z)a.y*=scale;
  }
  double change=0;
  int it=0;
  for(;it<limit;it++){
   for(int i=1;i<=n;i++){
    double f=z[i].x/(i*h),s=z[i].y/(i*h);
    M J{(s*s-w*w)*t,2*f*s*t,4*f*s*t,2*f*f*t};
    A[i]=I-J; B[i]=D-J*M{10,0,0,10};
    rhs[i]=V{s*s*z[i].x,2*f*f*z[i].y}*(-2*t);
   }
   // Eliminate the lower block and store z_i = p_i - U_i z_(i+1).
   for(int i=1;i<n;i++){
    M inv=(B[i]-A[i-1]*U[i-1]).inv();
    U[i]=inv*A[i+1];
    p[i]=inv*(rhs[i-1]+rhs[i]*10+rhs[i+1]-A[i-1]*p[i-1]);
   }
   p[n]={0,(h+p[n-1].y)/(1+U[n-1].d)};
   change=0;
   for(int i=n;i>0;i--){
    if(i<n)p[i]=p[i]-U[i]*p[i+1];
    V e=p[i]-z[i];
    change=max(change,(abs(e.x)+abs(e.y))/(i*h));
    z[i]=p[i];
   }
   if(change<1e-10)break;
  }
  double F=0,G=0,S=0,H=0,C=R-z[n].y;
  bool positive=true;
  for(int i=1;i<=n;i++){
   V a=z[i]*(1/(h*i));
   if(i<n && !(a.x>0 && a.y>0))positive=false;
   auto at=[&](int j){return j<0?z[-j]*(-1):j>n?V{-z[2*n-j].x,z[n].y+(j-n)*h}:z[j];};
   V g=((at(i+1)-at(i-1))*8-(at(i+2)-at(i-2)))*(1/(12*h))-a;
   double m=h/3*(i==n?1:i%2?4:2);
   F+=m*z[i].x*z[i].x;
   H+=m*z[i].x*z[i].x*a.y*a.y;
   G+=m*g.x*g.x; S+=m*g.y*g.y/2;
  }
  S+=C*C/(2*R);
  V center=(z[1]*8-z[2])*(1/(6*h));
  double Q=8*M_PI*w*F,E=4*M_PI*(w*w*F+G+S+H);
  double v=4*M_PI*C/E-1,b=S/(2*G)-1;
  cout<<w<<" "<<Q<<" "<<E<<" "<<E/Q<<" "<<center.y<<" "<<center.x<<" "<<v<<" "<<b<<" "<<change<<" "<<R<<" "<<(positive&&it<limit&&abs(v)<1e-5&&abs(b)<1e-5&&center.x>0&&center.y>0)<<"\n";
 }
}

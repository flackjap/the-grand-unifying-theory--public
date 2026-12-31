#include <random>
#include <cstdio>
#include <cmath>
int main(){ std::mt19937_64 r(2026112201ULL),r1(2026112201ULL),r2(2026112201ULL),r3(2026112201ULL),r4(2026112201ULL);
 std::uniform_real_distribution<double> a(-1,1),b(0,1); std::normal_distribution<double> n(0,1); std::poisson_distribution<int> p(100.0);
 for(int i=0;i<4;++i){ double nn=n(r3); int pp=p(r4); std::printf("raw=%llu u(-1,1)=%.17g u01=%.17g normal=%.17g poisson=%d\n",(unsigned long long)r(),a(r1),b(r2),nn,pp);}
 // checksums over 1e6 draws and libm
 std::mt19937_64 q(2026112208ULL); unsigned long long h=1469598103934665603ULL,hc=h,hl=h,hy=h,hs=h; auto mix=[](unsigned long long&h,double d){union{double d;unsigned long long u;}x{d};h=(h^x.u)*1099511628211ULL;h^=h>>29;};
 for(int i=0;i<1000000;++i){double x=b(q);mix(h,x);mix(hc,std::cos(x));mix(hl,std::log(x+0.5));mix(hy,std::hypot(x,0.3));mix(hs,std::sqrt(x));}
 std::printf("u01=%016llx cos=%016llx log=%016llx hypot=%016llx sqrt=%016llx\n",h,hc,hl,hy,hs);
 std::printf("acos(exp(-0.5625))=%.17g acos(exp(-0.253125))=%.17g\n",std::acos(std::exp(-0.5625)),std::acos(std::exp(-0.253125))); }

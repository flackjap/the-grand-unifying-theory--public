# makes a SCRATCH copy that additionally logs per-realization values and geometry hashes to stderr
s=open('src/sim/replay_f1_h1_i1_fixed_tqli.cpp').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
rep('namespace fs = std::filesystem;\n','''namespace fs = std::filesystem;
#include <cstring>
static unsigned long long hv(const std::vector<double>& x){unsigned long long h=1469598103934665603ULL;for(double d:x){unsigned long long b;std::memcpy(&b,&d,8);for(int i=0;i<8;++i){h^=(b>>(8*i))&255;h*=1099511628211ULL;}}return h;}
''')
D='std::fprintf(stderr,'
rep('                ro.f1_max_per_real_diff =', '                '+D+'"R F1 %zu %d g=%016llx,%016llx D=%016llx m=%d raw=%.17g sy=%.17g fraw=%.17g fsy=%.17g nk=%d,%d\\n",ri,ens,hv(u),hv(v),hv(Delta.a),m,sro,sco,srf,scf,nkr_o,nkc_o);\n                ro.f1_max_per_real_diff =')
rep('                ro.h1_max_per_real_diff =', '                '+D+'"R H1 %zu %d g=%016llx,%016llx D=%016llx m=%d raw=%.17g sy=%.17g fraw=%.17g fsy=%.17g nk=%d,%d\\n",ci,ens,hv(u),hv(v),hv(Delta.a),m,sro,sco,srf,scf,n1,n2);\n                ro.h1_max_per_real_diff =')
rep('                    ro.i1_1_max_per_real_diff =', '                    '+D+'"R I11 %d %d g=%016llx,%016llx D=%016llx m=%zu raw=%.17g sy=%.17g fraw=%.17g fsy=%.17g\\n",mi_idx*10+ci,e,hv(u),hv(v),hv(Delta.a),sub.size(),vsr_o,vsy_o,vsr_f,vsy_f);\n                    ro.i1_1_max_per_real_diff =')
rep('                aA += vA; aB += vB;', '                '+D+'"R I12A %d %d g=%016llx,%016llx D=%016llx m=%zu,%zu raw=%.17g sy=%.17g fraw=%.17g fsy=%.17g c1=%.17g c2=%.17g skips=%lld\\n",gidx,e,hv(u),hv(v),hv(Delta.a),idxA.size(),idxB.size(),v_ro,vA,v_rf,vB,vC1,vC2,st_i1_old.r_zero_false_skips);\n                aA += vA; aB += vB;')
rep('                ro.i1_2b_max_per_real_diff =', '                '+D+'"R I12B %d %d g=%016llx,%016llx D=%016llx m=%zu,%zu raw=%.17g sy=%.17g fraw=%.17g fsy=%.17g\\n",ci,e,hv(u),hv(v),hv(D0.a),idxA.size(),idxB.size(),vm0_o,vm3_o,vm0_f,vm3_f);\n                ro.i1_2b_max_per_real_diff =')
open('inst.cpp','w').write(s)

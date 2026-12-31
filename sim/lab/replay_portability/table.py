import csv,sys,math,re
sys.argv=[sys.argv[0]]+sys.argv[1:]; tags=sys.argv[1:]; A=tags; sys.argv=[sys.argv[0]]
import io,contextlib
src=open('per.py').read().split("print('ref realizations'")[0]; exec(src)
d='data/antigravity/replay_f1_h1_i1'
def rows(d):
    R=lambda f:list(csv.DictReader(open(f'{d}/{f}.csv'))); o={}
    S=lambda ph,r,k:st(ref,ph,r,k)[1]
    f1,h1,a,b,c=[R(f) for f in['f1_before_vs_after','h1_before_vs_after','i1_1_before_vs_after','i1_2a_isolation','i1_2b_before_vs_after']]
    for i,r in enumerate(f1):
        n='F1 r/L=%.2f '%float(r['r_frac']); o[n+'S_raw']=(float(r['S_raw_old']),float(r['S_raw_fixed']),S('F1',i,'raw'),'%.4f'); o[n+'S_SY']=(float(r['S_SY_old']),float(r['S_SY_fixed']),S('F1',i,'sy'),'%.4f')
    def slope(w,ys): 
        n=len(w);sx=sum(w);D=n*sum(x*x for x in w)-sx*sx; cs=[(n*x-sx)/D for x in w]; return sum(q*y for q,y in zip(cs,ys)),cs
    lx=[math.log(math.sin(math.pi*float(r['r_frac']))) for r in f1]
    co,cs=slope(lx,[float(r['S_SY_old']) for r in f1]); cf,_=slope(lx,[float(r['S_SY_fixed']) for r in f1])
    o['F1 c_eff']=(3*co,3*cf,3*math.sqrt(sum((q*S('F1',i,'sy'))**2 for i,q in enumerate(cs))),'%.3f')
    for i,r in enumerate(h1):
        n='H1 '+r['spacetime']+' '; o[n+'S_raw']=(float(r['S_raw_old']),float(r['S_raw_fixed']),S('H1',i,'raw'),'%.4f'); o[n+'S_SY']=(float(r['S_SY_old']),float(r['S_SY_fixed']),S('H1',i,'sy'),'%.4f')
    w=[float(r['R_Vsub']) for r in h1]
    for k in('SY','raw'):
        so,cs=slope(w,[float(r[f'S_{k}_old']) for r in h1]); sf,_=slope(w,[float(r[f'S_{k}_fixed']) for r in h1]); o['H1 slope '+k]=(so,sf,math.sqrt(sum((q*S('H1',i,k.lower()))**2 for i,q in enumerate(cs))),'%+.4f')
    for i,r in enumerate(a):
        n=f"I1-1 m={float(r['mass']):.1f} "
        for j,g in enumerate(['AdS','Flat','dS']): o[n+g+' S_SY']=(float(r[g+'_SY_old']),float(r[g+'_SY_fix']),S('I11',10*i+j,'sy'),'%.4f')
        for k,kk in(('SY','sy'),('raw','raw')): o[n+f'dS_{k}(dS-AdS)']=(float(r[f'dS_minus_AdS_{k}_old']),float(r[f'dS_minus_AdS_{k}_fix']),math.hypot(S('I11',10*i,kk),S('I11',10*i+2,kk)),'%+.4f')
    for i,r in enumerate(b):
        n=f"I1-2A gap={float(r['gap']):.2f} "; o[n+'I_raw']=(float(r['I_raw_old']),float(r['I_raw_fix']),S('I12A',i,'raw'),'%.4f'); o[n+'ArmA I_SY']=(float(r['armA_old_tqli_mismatched']),float(r['armB_fix_tqli_mismatched']),S('I12A',i,'fsy'),'%.4f')
    for i,r in enumerate(c):
        n='I1-2B '+r['spacetime']+' '; o[n+'I_raw m=0']=(float(r['I_raw_m0_old']),float(r['I_raw_m0_fix']),S('I12B',i,'raw'),'%.4f'); o[n+'I_raw m=3']=(float(r['I_raw_m3_old']),float(r['I_raw_m3_fix']),S('I12B',i,'sy'),'%.4f')
    return o
R0=rows(d)
for t in A:
    R=rows('out/csv_'+t); nf=0; print('\n###',t); print('| Row | Reference | This build (old arm) | Difference | Row SE | Diff/SE | This build, fixed arm |\n|---|---:|---:|---:|---:|---:|---:|')
    for k in R0:
        f=R0[k][3]
        if f%R0[k][0]!=f%R[k][0]:
            nf+=1; dd=R[k][0]-R0[k][0]; print(f'| {k} | {f%R0[k][0]} | {f%R[k][0]} | {dd:+.2e} | {R0[k][2]:.4f} | {abs(dd)/R0[k][2]:.3f} | {f%R[k][1]} |')
    print('rows failing',nf,'of',len(R0))

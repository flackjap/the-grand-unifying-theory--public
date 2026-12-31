# would the pinned strings hold if the FIXED arm were formatted instead of the defective one?
import csv,sys
d=sys.argv[1]; R=lambda f:list(csv.DictReader(open(f'{d}/{f}.csv')))
f1=R('f1_before_vs_after');h1=R('h1_before_vs_after');a=R('i1_1_before_vs_after');b=R('i1_2a_isolation');c=R('i1_2b_before_vs_after')
E=[]
for r,x,y in zip(f1,"3.2926 7.4099 14.2041 23.2817 34.9363 46.3051 40.9049".split(),"2.0475 2.9189 3.0415 3.2947 3.1084 2.4574 1.7472".split()): E+=[(r['S_raw_fixed'],x,'%.4f'),(r['S_SY_fixed'],y,'%.4f')]
for r,x,y in zip(h1,"32.8048 32.7258 32.4063 32.7804 32.2163 32.7166 32.2266".split(),"2.2055 2.2441 2.2360 2.2560 2.2632 2.2483 2.2909".split()): E+=[(r['S_raw_fixed'],x,'%.4f'),(r['S_SY_fixed'],y,'%.4f')]
for r,x in zip(a,["2.0069 2.0771 2.1146 +0.1077 +0.8139","2.0370 2.0987 2.0960 +0.0590 +0.4405","1.9264 1.9956 1.9911 +0.0646 +0.1243"]):
    for k,v in zip(['AdS_SY_fix','Flat_SY_fix','dS_SY_fix','dS_minus_AdS_SY_fix','dS_minus_AdS_raw_fix'],x.split()): E.append((r[k],v,'%+.4f' if v[0]=='+' else '%.4f'))
for r,x,y in zip(b,"0.2688 0.1936 0.1278 0.0951".split(),"0.1795 -0.0055 0.0514 0.0841".split()): E+=[(r['I_raw_fix'],x,'%.4f'),(r['armB_fix_tqli_mismatched'],y,'%.4f')]
for r,x,y in zip(c,"0.1783 0.1822 0.2039".split(),"0.1583 0.1547 0.1691".split()): E+=[(r['I_raw_m0_fix'],x,'%.4f'),(r['I_raw_m3_fix'],y,'%.4f')]
bad=[(v,x) for v,x,f in E if f%float(v)!=x]
near=min(abs(abs(float(v))*1e4%1-.5)/1e4 for v,x,f in E)
print(d,'table strings',len(E),'match',len(E)-len(bad),'mismatch',bad,'closest distance to a rounding boundary %.1e'%near)
print('   neg counts A',[r['armA_neg_count'] for r in b],'B',[r['armB_neg_count'] for r in b],'C1',[r['armC1_neg_count'] for r in b],'C2',[r['armC2_neg_count'] for r in b],'rawpos',[r['raw_pos_fix'] for r in b],[r['raw_pos_old'] for r in b])

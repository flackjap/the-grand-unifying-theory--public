import csv,sys
ref='data/antigravity/replay_f1_h1_i1/'
for f in ['f1_before_vs_after','h1_before_vs_after','i1_1_before_vs_after','i1_2a_isolation','i1_2b_before_vs_after']:
    A=list(csv.reader(open(ref+f+'.csv')));B=list(csv.reader(open(sys.argv[1]+'/'+f+'.csv')))
    h=A[0]; res={}
    for ra,rb in zip(A[1:],B[1:]):
        for n,a,b in zip(h,ra,rb):
            try:d=abs(float(a)-float(b))
            except ValueError: continue
            if d>res.get(n,(0,))[0]: res[n]=(d,ra[0],a,b)
    print('#',f); 
    for n in h:
        if n in res: print(f'   {n:32s} max|d|={res[n][0]:.3e} @ {res[n][1]}  ref={res[n][2]} got={res[n][3]}')

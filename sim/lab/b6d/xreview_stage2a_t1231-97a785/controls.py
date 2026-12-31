from recompute import rows, calculate, caps, peaks, binding, maxima, pi, limits, X

def flip(data,threshold=2):
    return tuple('PASS' if abs(calculate('G_r52',36,c,data)[0])<=threshold else 'FAIL' for c in caps)

def check(label,old,new,expected):
    assert new!=old and new==expected
    print(label,old,'=>',new)

original=flip(rows)
assert original==('PASS','FAIL')
copy=rows.copy()
key=('G_r52',36,caps[1])
E=float(rows['G_r52',0,caps[1]]['E_tot'])
copy[key]=dict(rows[key],F_ext=str(-E**2/(4*pi*36**2)))
check('replace force',original,flip(copy),('PASS','PASS'))
margin=abs(calculate(*key)[0])-2
check('threshold + '+str(margin),original,flip(rows,2+margin),('PASS','PASS'))
copy=rows.copy()
for j in (0,35,36,37):
    for c in caps:
        copy['G_r52',j,c]=rows['G_r52',j,sum(caps)-c]
check('swap checkpoints',original,flip(copy),('FAIL','PASS'))
def decide(domain, values=X):
    m=maxima(domain, values)
    if m=='INCOMPLETE':
        return 'NOT-DETERMINED'
    return 'BOUND-HOLDS' if all(v<=limit for (v,_),limit in zip(m,limits)) else 'BOUND-EXCEEDED'
check('drop '+str(peaks[0][1]),decide(binding),decide(set(binding)-{peaks[0][1]}),'NOT-DETERMINED')

# Supplemental after review, 2026-12-31. Retain the full domain.
copy=rows.copy()
neighbor=('G_h32',35,caps[1])
copy[neighbor]=dict(rows[neighbor],E_tot=str(float(rows[neighbor]['E_tot'])+1e-5))
changed={(*k,caps[1]):calculate(*k,caps[1],copy) for k in binding}
peak, location=maxima(binding,changed)[2]
assert location==('G_h32',36) and peak>limits[2]
assert sum(abs(v[2])>limits[2] for v in changed.values())==1
check(f'supplemental E_tot +1e-5 at {neighbor}, X3 max {peak:.8f}% at {location}',
      decide(binding),decide(binding,changed),'BOUND-EXCEEDED')

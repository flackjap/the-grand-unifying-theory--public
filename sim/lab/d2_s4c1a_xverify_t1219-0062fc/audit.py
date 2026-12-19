import csv, hashlib, os, random, re, sys
from pathlib import Path
D = Path('data/lab/d2_s4c1a_xverify_t1219-0062fc')
R = Path('research/track-d/D2-s4c1a-xverify-t1219-0062fc')
S = Path(os.environ['LAB_SCRATCH'])
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def check(p, seal):
    assert digest(p) == seal.read_text().split()[0]
def write(p, fields, rows):
    with p.open('w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(fields.split())
        w.writerows(rows)
check(R/'PREREG.md', R/'PREREG.sha256.txt')
for line in (R/'PREREG.md').read_text().splitlines()[-3:]:
    h, path = line.split()
    assert digest(Path(path)) == h
t = Path('publication/2026-12/TECHNICAL_REPORT.md')
lines = dict(enumerate(t.read_text().splitlines(),1))
units = {i:x for i,x in lines.items() if (486<=i<582 or 707<=i<736)
         and x.startswith(('- ','|')) and '**[' in x}
changes = {
501:('number','4.937','4.397'),
507:('sign','−0.2231','+0.2231'),
551:('kind','**[OPEN_QUESTION]','**[DERIVATION]'),
719:('status','UNREVIEWED','REVIEWED-CROSS-PROVIDER'),
518:('scope','one frequency','all frequencies'),
488:('premise',r'P3 ($m_\sigma=0$), ',''),
529:('locator','(9)–(10)','(19)–(20)'),
564:('mass','imposed rather than derived','derived from the identity alone')}
batch = [(i,'original',x) for i,x in units.items()]
for i,(name,a,b) in changes.items():
    assert units[i].count(a)==1
    batch.append((i,name,units[i].replace(a,b)))
random.Random(12190062).shuffle(batch)
key = [(f'Q{j:03}',i,k) for j,(i,k,x) in enumerate(batch,1)]
blind = [(q, x) for (q,i,k),(_,_,x) in zip(key,batch)]
p = D/'controls_key.csv'
seal = D/'controls_key.sha256.txt'
if sys.argv[1]=='prepare':
    assert not seal.exists()
    write(p,'id line variant',key)
    seal.write_text(digest(p)+'  '+p.name+'\n')
check(p,seal)
write(S/'batch.csv','id text',blind)
write(S/'key.csv','id line variant',key)
assert p.read_bytes()==(S/'key.csv').read_bytes()
print(len(units),len(batch),digest(p))
if sys.argv[1]=='prepare':
    sys.exit()
assert sys.argv[1]=='replay'
base = Path(__file__).parent
check(base/'grades.txt',base/'grades.sha256.txt')
prefix = 'research/track-b/'
b6 = prefix+'B6-derived-vs-assumed/'
paths = dict(A='research/track-c/C1-virial-identity/AUDIT.md',
    N='research/track-c/C1-novelty-matrix/NOVELTY_MATRIX.md',
    V=b6+'xverify/VERIFICATION.md',Y=b6+'raw_outputs/e7_two_body.out.txt',
    B=prefix+'B1-e7-reproduction/REPORT.md',D=prefix+'B2_MFLS_BRANCH_CRITERIA.md',
    S=prefix+'B4s-linear-spectral/REPORT.md',T=str(t),
    G=str(t.with_name('CLAIMS_REGISTER.md')),L=str(t.with_name('REFERENCES.md')),
    E='sim/e7_radial.cpp',H='docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md',
    J='docs/research/review-records/t1129-f80d09/r2-antigravity-inv62.json')
for letter,stem in zip('fcumap','family convergence nonsolution_controls msigma_control alpha_b_control psi_tail'.split()):
    paths[letter]='data/lab/c1_virial/'+stem+'.csv'
sources={k:Path(v).read_text().splitlines() for k,v in paths.items()}
labels=dict(F='FAITHFUL',Q='NEEDS-QUALIFICATION',O='OVERCLAIM',K='KIND-MISMATCH',
            T='STATUS-MISMATCH',S='SOURCE-MISMATCH',P='MISSING-PREMISE',U='UNVERIFIABLE')
grades={}
originals=(base/'grades.txt').read_text().splitlines()
updates=(base/'revisions.txt').read_text().splitlines()
revised={row.split()[0]:row for row in updates}
assert len(revised)==len(updates) and set(revised)=={'002','036','079'}
assert all(k=='original' for q,i,k in key if q[1:] in revised)
for initial in originals:
    row=revised.get(initial.split()[0],initial)
    num,code,*words=row.split()
    refs=[]
    while words and (len(words[0]) >= 3 or words[0][0] in "fcumap") and re.fullmatch(r'[A-Za-z]\d+(-\d+)?',words[0]):
        ref=words.pop(0)
        assert int(ref[1:].split('-')[-1])<=len(sources[ref[0]])
        refs.append(paths[ref[0]]+':'+ref[1:])
    assert refs and words and 'Q'+num not in grades
    grades['Q'+num]=(labels[code],' '.join(words),' | '.join(refs))
assert grades['Q055'][2].endswith(paths['p']+':2 | '+paths['H']+':139')
assert grades['Q042'][1].startswith('V1 ')
assert sorted(grades)==[q for q,_,_ in key]
orig=sorted((i,q) for q,i,k in key if k=='original')
tables={}
tables['statements.csv']=('line id kind text',[(i,q,re.search(r'\*\*\[(\w+)\]',units[i])[1],units[i]) for i,q in orig])
tables['verdicts.csv']=('line id verdict rationale',[(i,q,*grades[q][:2]) for i,q in orig])
traces=[]
for i,q in orig:
    citations=[]
    for name,kind,status in re.findall(r'\[reg: ([\w-]+); (\w+); ([^\]]+)\]',units[i]):
        j,x=next((j,x) for j,x in enumerate(sources['G'],1) if x.startswith('| '+name+' |'))
        assert '| '+kind+' |' in x and '| '+status+' |' in x,(i,name)
        citations.append(name+'@'+str(j))
    traces.append((i,q,','.join(citations),grades[q][2]))
tables['primary_trace.csv']=('line id register_lines primary_and_notes',traces)
# Independent heading-based pass, without numeric boundaries or bullet filter.
expected=[]
from collections import Counter
counts=Counter()
for i,x in lines.items():
    if x.startswith('#'):
        heading=re.match(r'^### (4\.1\d|4\.20|7\.[567]) ',x)
    if heading and re.search(r'\*\*\[[A-Z_]+\]\*\*',x):
        counts[heading[1]]+=1
        expected.append(i)
assert len(counts)==14
logs=['report '+digest(t),str(dict(counts))]
for filename,(header,rows) in tables.items():
    write(S/filename,header,rows)
    ids=[int(x['line']) for x in csv.DictReader((S/filename).open())]
    assert ids==expected and len(ids)==len(set(ids))
    logs.append(f'{filename} {len(ids)} missing=0 extra=0 duplicates=0')
logs.append(str(dict(Counter(grades[q][0] for i,q in orig))))
controls=[(q,i,k,*grades[q][:2]) for q,i,k in key if k!='original']
miss=sum(v=='FAITHFUL' for _,_,_,v,_ in controls)
write(S/'controls.log','id line mutation verdict reason',controls)
with (S/'controls.log').open('a') as out:
    print(f'# detected={len(controls)-miss}/{len(controls)} missed={miss}',file=out)
(S/'coverage.log').write_text('\n'.join(logs)+'\n')
for filename in [*tables,'controls.log','coverage.log']:
    target=D/filename
    content=(S/filename).read_bytes()
    if target.exists():
        assert target.read_bytes()==content,filename
    else:
        target.write_bytes(content)
print(*logs,sep='\n')
print((D/'controls.log').read_text())
assert not miss

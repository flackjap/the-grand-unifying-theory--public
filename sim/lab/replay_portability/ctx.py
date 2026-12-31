import re,sys
pats=[r'replay-check|replay_f1|replay suite|82/82|65/82|82 assert',r'Erratum 002|002-f1|[Tt]qli|TQLI|eigensolver',r'Phase[s]? (F1|H1|I1|F|H|I)\b|Faza|phase[s]? (F1|H1|I1)',r'I1-[12]|H1-[123]|f1_sorkin|h1_curved|i1_curved',r'Sorkin|Sorkin.Johnston|entangle|mutual.information|causal.set',r'1\.849|4\.201\b|0\.0159|0\.1057|-0\.0055|0\.0527',r'[Cc]lang|GCC|gcc|g\+\+|Linux|x86|arm64|toolchain|bit-for-bit|reference machine']
for f in ['TECHNICAL_REPORT.md','CLAIMS_REGISTER.md','POPULAR_SCIENCE_ARTICLE.md']:
    L=open(f).read().split('\n')
    for p in pats:
        hits=[(i+1,m) for i,l in enumerate(L) for m in re.finditer(p,l)]
        print(f'## {f} /{p}/ hits={len(hits)} lines={len(set(h[0] for h in hits))}')
        for i,m in hits[:int(sys.argv[1])]:
            l=L[i-1]; print(f'  {i}: ...{l[max(0,m.start()-110):m.end()+130]}...')

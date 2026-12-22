import hashlib, sys
reg = open('publication/2026-12/CLAIMS_REGISTER.md').read().split('\n')
i = [k for k, l in enumerate(reg) if l.startswith('## D1 r17 revision note')][0]
j = [k for k, l in enumerate(reg) if l.startswith('## D1 r16 revision note')][0]
p = [k for k, l in enumerate(reg) if l.startswith('### Per-entry notes, r17')][0]
for dp in (0, 1, 2):
    L = reg[:p - dp] + ['']
    L = L[:i] + L[j:]
    for t in ('\n'.join(L), '\n'.join(L).rstrip('\n') + '\n', '\n'.join(L).rstrip('\n')):
        if hashlib.sha256(t.encode()).hexdigest().startswith('c2b53792'):
            open(sys.argv[1], 'w').write(t)
            print('register base exact, dp=%d' % dp)
            raise SystemExit
print('no match')

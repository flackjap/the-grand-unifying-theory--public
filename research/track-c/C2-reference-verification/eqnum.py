# Infer LaTeX equation numbers from a TeX file (global arabic numbering; subequations -> Na,Nb).
# Heuristic: equation/align/alignat/eqnarray/gather numbered per row unless starred or \nonumber.
import re, sys
src = open(sys.argv[1], encoding='latin-1').read().split('\n')
stop = int(sys.argv[2]) if len(sys.argv) > 2 else len(src)
n = 0; sub = None; subk = 0; env = None; cur = False; lab = None; out = []
numbered = {'equation', 'align', 'alignat', 'eqnarray', 'gather', 'multline'}
def bump():
    global n, subk
    if sub:
        subk += 1; return f"{sub}{chr(96+subk)}"
    n += 1; return str(n)
for i, l in enumerate(src[:stop], 1):
    s = re.sub(r'(?<!\\)%.*', '', l)
    for m in re.finditer(r'\\begin\{(\w+\*?)\}|\\end\{(\w+\*?)\}|\\\\|\\label\{([^}]*)\}|\\nonumber|\\notag', s):
        t = m.group(0)
        if m.group(1):
            e = m.group(1)
            if e == 'subequations':
                n += 1; sub = n; subk = 0
            elif e in numbered:
                env = e; cur = True; lab = None
            elif e.rstrip('*') in numbered:
                env = e; cur = False
        elif m.group(2):
            e = m.group(2)
            if e == 'subequations':
                sub = None
            elif env and e == env:
                if cur:
                    out.append((i, bump(), lab))
                env = None
        elif t == '\\\\' and env and env in numbered and env not in ('equation', 'multline'):
            if cur:
                out.append((i, bump(), lab))
            cur = True; lab = None
        elif m.group(3) and env:
            lab = m.group(3)
        elif t in ('\\nonumber', '\\notag') and env:
            cur = False
for o in out:
    print(*o)

#!/usr/bin/env python3
"""D3 r1 article checker (task D3 r1, 2026-12-11; author: Claude, research-author role).

Checks publication/2026-12/POPULAR_SCIENCE_ARTICLE.md against
publication/2026-12/CLAIMS_REGISTER.md (as it stands, read live), the eligibility
rules of publication/2026-12/README.md, REFERENCES.md and the preregistered
forbidden-phrase list sim/lab/d3_article/forbidden_phrases.txt.

Run:  python3 -I sim/lab/d3_article/check_article.py [--article P] [--log P]
Exit 0 = all checks pass; 1 = at least one check failed; 2 = usage/IO error.

Article tag syntax (all tags are visible text):
  [reg: ID, ID]        support; every ID must be REVIEWED-SAME-PROVIDER or
                       REVIEWED-CROSS-PROVIDER (no CONTESTED suffix); in a headline
                       zone every ID must be REVIEWED-CROSS-PROVIDER.
  [reg-unrev: ID, ...] [UNREVIEWED – not eligible for release text]
                       an UNREVIEWED entry; the marker must follow immediately;
                       forbidden in headline zones.
  [withdrawn: ID]      mentions a RETRACTED entry as withdrawn (never support);
                       the sentence must contain "withdrawn" or "retracted";
                       forbidden in headline zones.
  [HYPOTHESIS] [OPEN_QUESTION]
  [ESTABLISHED: KEY]   KEY is a key of the REFERENCES.md table at the "Content
                       checked" level (revision 2, review R5), or the literal
                       "ref needed" (a visible placeholder).
  [PROVENANCE: path]   owner intuition or project-process statement; path must
                       exist in the repository; provenance, never evidence (N6).
  [PLACEHOLDER: text]  visible placeholder for unsupported arc content.
Headline zones: fixed by structure (title + standfirst before the first "## "
heading; the whole "## Conclusions" section); the HEADLINE-BEGIN/END markers
must sit on their own lines and cover both (revision 1, review F3).
Revision 1 also adds sentence-level caveat, qualifier, no-novelty and
withdrawal-statement checks (review F1/F4); see README.md.
Revision 2 (review R1-R6) adds: one-line tags, case-blind sentence splitting,
tags ending their sentence, the untagged-sentence allowlist
(untagged_allowlist.txt), a negation-free withdrawal form, content-checked
references only, and further caveat patterns; see README.md.
Revision 3 (review D3-R2-01..05) adds: the exact approved title, an approved
list of non-substantive section headings (approved_headings.txt) with coverage
and headline checks on every other heading, an fp-ok exemption token that cannot
be typed in visible prose, and further caveat patterns; see README.md.
Editorial lines start with "*Editorial:*"; they and HTML comments are excluded
from the word count, the forbidden-phrase scan and the claim-tag heuristic, but
any tag inside them is still validated.
"""
import argparse
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
PUB = os.path.join(ROOT, 'publication', '2026-12')

# SHA-256 of forbidden_phrases.txt as written before drafting (recorded in the report).
PHRASES_SHA256 = '58fa02b13d46be2f0cc83f08176bb0aae3133d8f33c308f12cab4679412a90d0'

WORD_MIN, WORD_MAX = 3000, 5000
ELIGIBLE = {'REVIEWED-SAME-PROVIDER', 'REVIEWED-CROSS-PROVIDER'}
HEADLINE_OK = {'REVIEWED-CROSS-PROVIDER'}
UNREV_MARKER = '[UNREVIEWED – not eligible for release text]'
ID_RE = r'[A-Z][A-Z0-9]*-\d+'

# Content that the task requires the article to state (success criterion 5).
REQUIRED_CITATIONS = {
    'B4K-22': 'Theorem T not new as a theorem',
    'B4K-25': 'continuum l=0 count conditional',
    'B4K-26': 'premises (A1)-(A4) of the conditional count',
    'B6C-12': 'B6C-12 conditional construction',
    'B6D-16': 'two-centre bound failure',
    'B6D-17': 'boundary sensitivity',
    'C1A-02': 'no novelty claimed for the virial identity',
    'B6-03': 'prescribed optical metrics (relativistic gravity not obtained)',
    'B6-01': 'imposed spin-two sector',
}
N3_RE = re.compile(r'neither\s+confirm\w*\s+nor\s+exclude', re.I)

# r1 revision (review F4).  Not preregistered: added after drafting, in response
# to review.  Pattern checks on the sentence that cites the ID; they catch removal
# or simple reversal of a caveat, not every paraphrase.  A reader is still needed.
# (ID, regex the plain sentence must match, description).  For each ID at least one
# sentence citing it (reg or reg-unrev) must match.
REQUIRED_CAVEATS = [
    ('B4K-22', r'\bnot new as a theorem\b', 'Theorem T not new as a theorem'),
    ('B4K-25', r'\bconditional, not (established|proven)\b', 'continuum count conditional, not established'),
    ('B4K-26', r'\bconditional, not (established|proven)\b', 'continuum count conditional (premises)'),
    ('B4K-25', r'\bradial\b', 'continuum count concerns radial (l = 0) disturbances'),
    ('B6D-16', r'\bfails?\b', 'two-centre D1/F_corr bound fails'),
    ('B6D-17', r'\bchange\b|\bsensitiv', 'boundary sensitivity of all three quantities'),
    ('C1A-02', r'\b(does not claim novelty|no novelty is claimed)\b', 'no novelty claimed for the virial identity'),
    ('B6-03', r'\bdoes not produce relativistic gravity\b', 'relativistic gravity not obtained'),
    ('B6-02', r'\bdoes not produce a spin-2\b', 'spin-2 not obtained'),
    ('B6-01', r'\bimposed\b', 'spin-two sector imposed'),
    # r2 revision (review R4/R6); not preregistered
    ('B4K-25', r'\bsymmetry zero mode\b', 'the phase-symmetry zero mode survives the count'),
    ('B4K-25', r'\bnonzero purely imaginary\b', 'only nonzero purely imaginary eigenvalues are excluded'),
    ('B4K-26', r'\bin plain words\b', 'plain-language summary of (A1)-(A3)'),
    ('B6C-12', r'\b24, 30 and 36\b', 'the three sampled separations named'),
    ('B6C-12', r'\bin-phase\b', 'constrained in-phase ansatz named'),
    ('C1A-01', r'\bgradient\b', 'fall-off premise covers the remainder and its gradient'),
    ('C1A-01', r'\bmassless\b', 'undeformed massless model premise'),
    # r3 revision (review D3-R2-03/04/05); not preregistered
    ('B4K-26', r'\bmaps to zero\b', 'A2 stated as the kernel of the energy operator'),
    ('B4K-26', r'\bfar-field value of σ\b', 'A3 charge slope taken at fixed far-field σ'),
    ('B6C-12', r'\bat least 64 units\b', 'B6C-12 radial box extent L_rho >= 64'),
    ('B6C-12', r'\b80 units\b', 'B6C-12 axial box length L_z = 80'),
    ('B6C-12', r'\btwo exterior conditions tested\b', 'B6C-12 boundary dependence scoped to the two tested conditions'),
    ('B4K-12', r'\bradial\b', 'B4K-12 verdicts concern the discrete l = 0 (radial) linearization'),
]
# Every sentence that cites B6C-12 must carry the register's mandatory qualifier
# (register r4 per-entry note on B6C-12; review F1).
QUALIFIED = {'B6C-12': r'origin-centred robin'}
# Sentences citing these IDs must not assert novelty (caveat reversal, review F4).
NO_NOVELTY_IDS = {'B4K-01', 'B4K-22', 'C1A-02', 'C1N-01', 'C1N-02', 'C1A-21'}
NOVELTY_ASSERT_RE = re.compile(
    r'\b(unprecedented|first[- ]ever|for the first time|is new|are new|is novel|are novel|'
    r'new (?:result|theorem|identity)|original (?:result|theorem|contribution))\b', re.I)
# A withdrawn tag needs an explicit withdrawal statement in the same sentence (outside the tag).
# r2 revision (review R2): only the unambiguous forms "was/were/has been/have been
# withdrawn/retracted" count, with no intervening word, and the sentence must carry
# no negation or reinstatement token anywhere.
WITHDRAWAL_RE = re.compile(r'\b(was|were|has been|have been)\s+(withdrawn|retracted)\b', re.I)
NEGATION_RE = re.compile(
    r"\b(not|never|no|nor|neither|none|cannot|without|remains?|still|valid|reinstated|"
    r"unretracted|restored|stands?)\b|n't\b", re.I)

# r2 revision (review R4/R6); not preregistered.  Sentence-level phrase rules:
# (regex that triggers the rule, regex the same sentence must then contain, why).
CONDITIONAL_PHRASES = [
    (r'purely imaginary', r'\bnonzero\b', 'purely imaginary eigenvalues must be qualified as nonzero (symmetry zero mode survives)'),
]
# Permissive tag-like opener: catches tags with odd spacing and tags split across lines.
LOOSE_TAG_RE = re.compile(
    r'\[\s*(reg[\w-]*|withdrawn|HYPOTHESIS|OPEN_QUESTION|ESTABLISHED|PROVENANCE|PLACEHOLDER)\b[^\]]*\]')
LOOSE_OPEN_RE = re.compile(
    r'\[\s*(reg[\w-]*|withdrawn|HYPOTHESIS|OPEN_QUESTION|ESTABLISHED|PROVENANCE|PLACEHOLDER)\b[^\]]*$')
ABBREVIATIONS = ('e.g.', 'i.e.', 'et al.', 'cf.', 'vs.', 'Eq.', 'Eqs.', 'Fig.', 'No.', 'approx.')
ALLOWLIST = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'untagged_allowlist.txt')
# r3 revision (review D3-R2-01): the owner's fixed title (task D3 r1) is the only
# exempt level-1 heading; other headings are exempt only if listed verbatim in
# approved_headings.txt (non-substantive section labels); any other heading must
# carry a tag and goes through the sentence checks and headline eligibility.
APPROVED_TITLE = 'What If Matter Is a Motion of Space Itself?'
HEADINGS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'approved_headings.txt')
# r3 revision (review D3-R2-02): fp-ok comments are replaced by a private-use
# character that the raw article may not contain, so visible text cannot
# impersonate an annotation.  The literal of the old sentinel is also rejected.
FPOK = '\ue000'
# r3 revision (review D3-R2-03); not preregistered.  Paraphrases that misstate a
# register premise: (regex, why).  Any sentence matching fails.
BANNED_PARAPHRASES = [
    (r'zero-energy direction', 'A2 concerns the kernel of the energy operator (directions it maps to zero), not zeros of the quadratic energy (B4K-26)'),
]

TAG_RE = re.compile(
    r'\[(reg|reg-unrev|withdrawn):\s*([^\]]*)\]'
    r'|\[(HYPOTHESIS|OPEN_QUESTION)\]'
    r'|\[ESTABLISHED:\s*([^\]]+)\]'
    r'|\[PROVENANCE:\s*([^\]]+)\]'
    r'|\[PLACEHOLDER:\s*([^\]]+)\]')
ANY_TAGLIKE_RE = re.compile(r'\[(reg[\w-]*|withdrawn|HYPOTHESIS|OPEN_QUESTION|ESTABLISHED|PROVENANCE|PLACEHOLDER)\b[^\]]*\]')
CLAIM_TRIGGER_RE = re.compile(
    r'\d|\b(found|finds|shows?|showed|shown|holds?|held|fails?|failed|passe[sd]|'
    r'theorem|verdict|measured|computed|derived|proof|result[s]?|bound[s]?|'
    r'established|reproduce[sd]?|identity|count)\b', re.I)


def sha256(path):
    with open(path, 'rb') as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def load_register(path):
    reg = {}
    sources = []
    for ln in open(path, encoding='utf-8'):
        if not ln.startswith('| '):
            continue
        cells = [c.strip() for c in ln.strip().strip('|').split(' | ')]
        if len(cells) >= 7 and re.fullmatch(ID_RE, cells[0]):
            if cells[0] in reg:
                raise SystemExit('register: duplicate ID %s' % cells[0])
            reg[cells[0]] = cells[5]
            sources.append(cells[4])  # Source cell only
    return reg, ' '.join(sources)


def load_reference_keys(path):
    """Return {key: content_checked} for the REFERENCES.md table.

    r2 revision (review R5): REFERENCES.md says no reference is used in the article
    until verified, and only the 'Content checked' level counts as verified.  A key
    is usable in [ESTABLISHED: KEY] only if its Verified cell starts with
    '**Content checked'."""
    keys = {}
    for ln in open(path, encoding='utf-8'):
        m = re.match(r'\|\s*([A-Za-z][A-Za-z0-9]+)\s*\|', ln)
        if m and m.group(1) not in ('Key',):
            cells = [c.strip() for c in ln.strip().strip('|').split(' | ')]
            keys[m.group(1)] = len(cells) >= 5 and cells[4].startswith('**Content checked')
    return keys


def load_allowlist(path):
    allowed = set()
    if os.path.isfile(path):
        for ln in open(path, encoding='utf-8'):
            s = ln.rstrip('\n')
            if s.strip() and not s.startswith('#'):
                allowed.add(norm_sentence(s))
    return allowed


def norm_sentence(s):
    return re.sub(r'\s+', ' ', s).strip()


def load_phrases(path):
    plain, od = [], []
    for ln in open(path, encoding='utf-8'):
        s = ln.rstrip('\n')
        if not s.strip() or s.lstrip().startswith('#'):
            continue
        if s.endswith('@od005'):
            od.append(s[:-len('@od005')].strip().lower())
        else:
            plain.append(s.strip().lower())
    return plain, od


def split_sentences(text):
    # r2 revision (review R3): split after . ! ? (optionally followed by closing
    # quotes/brackets/emphasis) and whitespace, whatever character follows, so that a
    # lower-case sentence appended after a tagged one is checked on its own.
    # Known abbreviations are protected; periods inside $...$ are untouched because
    # they are not followed by whitespace in this article.
    prot = text
    for i, ab in enumerate(ABBREVIATIONS):
        prot = prot.replace(ab + ' ', ab.replace('.', '\x00') + ' ')
    parts = re.split(r'(?<=[.!?][*"”’)\]])\s+|(?<=[.!?])\s+', prot)
    return [p.replace('\x00', '.').strip() for p in parts if p.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--article', default=os.path.join(PUB, 'POPULAR_SCIENCE_ARTICLE.md'))
    ap.add_argument('--register', default=os.path.join(PUB, 'CLAIMS_REGISTER.md'))
    ap.add_argument('--references', default=os.path.join(PUB, 'REFERENCES.md'))
    ap.add_argument('--phrases', default=os.path.join(HERE, 'forbidden_phrases.txt'))
    ap.add_argument('--log', default=None)
    ap.add_argument('--allowlist', default=ALLOWLIST)
    ap.add_argument('--headings', default=HEADINGS)
    ap.add_argument('--list-untagged', action='store_true',
                    help='print every body sentence without a tag to stderr (audit aid)')
    a = ap.parse_args()

    errors, info = [], []

    def err(msg):
        errors.append(msg)

    try:
        approved_headings = load_allowlist(a.headings)
        reg, regtext = load_register(a.register)
        refkeys = load_reference_keys(a.references)
        plain, od = load_phrases(a.phrases)
        raw = open(a.article, encoding='utf-8').read()
    except (OSError, UnicodeDecodeError) as e:
        print('IO error: %s' % e)
        return 2

    # r3 (review D3-R2-02): the exemption token must not occur in the raw article,
    # and the retired literal sentinel may not appear anywhere.
    if FPOK in raw:
        err('article contains the reserved private-use character U+E000 (fp-ok token)')
    if 'FPOKSENTINEL' in raw:
        err('article contains the literal FPOKSENTINEL (annotation impersonation)')
    ph = sha256(a.phrases)
    if ph != PHRASES_SHA256:
        err('forbidden_phrases.txt hash %s differs from the preregistered %s' % (ph, PHRASES_SHA256))
    info.append('register %s sha256 %s (%d entries)' % (os.path.relpath(a.register, ROOT), sha256(a.register), len(reg)))
    info.append('phrases sha256 %s (%d plain, %d @od005)' % (ph, len(plain), len(od)))
    info.append('article sha256 %s' % sha256(a.article))

    # ---- headline zones -------------------------------------------------
    # r1 revision (review F3): zones are fixed by document STRUCTURE, not by
    # marker placement.  Structural zone 1 = everything before the first "## "
    # heading (title + standfirst); structural zone 2 = the whole "## Conclusions"
    # section up to the next level-1/2 heading.  Markers must sit on their own
    # lines and must cover every non-editorial, non-blank line of both structural
    # zones.  Eligibility uses the union of marked and structural zones, and
    # marker lines themselves are treated as headline lines.
    lines = raw.split('\n')
    marked = [False] * len(lines)
    inside, nzones = False, 0
    for i, ln in enumerate(lines):
        has_b = '<!-- HEADLINE-BEGIN -->' in ln
        has_e = '<!-- HEADLINE-END -->' in ln
        if (has_b or has_e) and ln.strip() not in ('<!-- HEADLINE-BEGIN -->', '<!-- HEADLINE-END -->'):
            err('line %d: headline marker must occupy its own line' % (i + 1))
        if has_b:
            if inside:
                err('line %d: nested HEADLINE-BEGIN' % (i + 1))
            inside = True
            nzones += 1
            marked[i] = True
            continue
        if has_e:
            if not inside:
                err('line %d: HEADLINE-END without BEGIN' % (i + 1))
            inside = False
            marked[i] = True
            continue
        marked[i] = inside
    if inside:
        err('unterminated headline zone')
    if nzones < 2:
        err('expected at least 2 headline zones (title/standfirst and conclusions), found %d' % nzones)
    struct = [False] * len(lines)
    first_h2 = next((i for i, l in enumerate(lines) if l.startswith('## ')), len(lines))
    for i in range(first_h2):
        struct[i] = True
    conc = [i for i, l in enumerate(lines) if re.match(r'^#{1,2}\s+(\d+\.\s*)?conclusions?\b', l, re.I)]
    if len(conc) != 1:
        err('expected exactly one Conclusions heading, found %d' % len(conc))
    else:
        j = conc[0]
        struct[j] = True
        k = j + 1
        while k < len(lines) and not re.match(r'^#{1,2}\s', lines[k]):
            struct[k] = True
            k += 1
    title_idx = next((i for i, l in enumerate(lines) if l.startswith('# ')), None)
    if title_idx is None or title_idx >= first_h2:
        err('title line is missing or not before the first section heading')
    for i, ln in enumerate(lines):
        s = ln.strip()
        if struct[i] and not marked[i] and s and not s.startswith('*Editorial:*') \
                and not re.fullmatch(r'<!--.*-->', s):
            err('line %d: headline-zone line (title/standfirst or Conclusions) outside HEADLINE markers' % (i + 1))
    zone = [m or (st and not lines[i].lstrip().startswith('*Editorial:*'))
            for i, (m, st) in enumerate(zip(marked, struct))]

    # ---- tag validation (whole file, including editorial and comments) --------
    # r2 revision (review R1): a tag must sit on one physical line.  Any tag-like
    # opener left unclosed at the end of a line, or any tag that is only found when
    # line breaks are folded, is rejected outright.
    per_line = sum(len(LOOSE_TAG_RE.findall(ln)) for ln in lines)
    folded = len(LOOSE_TAG_RE.findall(re.sub(r'\s+', ' ', raw)))
    if folded != per_line:
        err('tag split across lines (%d tags with line breaks folded, %d on single lines)' % (folded, per_line))
    for i, ln in enumerate(lines):
        if LOOSE_OPEN_RE.search(ln):
            err('line %d: tag opened but not closed on the same line (tag split across lines)' % (i + 1))
        if re.search(r'\[\s*$', ln) and i + 1 < len(lines) and LOOSE_TAG_RE.match('[' + lines[i + 1].lstrip()):
            err('line %d: tag split across lines' % (i + 1))
        for m in LOOSE_TAG_RE.finditer(ln):
            if not TAG_RE.fullmatch(m.group(0)):
                err('line %d: malformed tag %r' % (i + 1, m.group(0)))
    counts = {}
    cited = set()
    withdrawn_ids = set()
    for i, ln in enumerate(lines):
        if ln.lstrip().startswith('*Editorial:*') and re.search(r'\[(reg|reg-unrev|withdrawn):', ln):
            err('line %d: editorial line carries a register tag (not sentence-checked)' % (i + 1))
        for m in ANY_TAGLIKE_RE.finditer(ln):
            if not TAG_RE.fullmatch(m.group(0)):
                err('line %d: malformed tag %r' % (i + 1, m.group(0)))
        for m in TAG_RE.finditer(ln):
            kind = m.group(1)
            loc = 'line %d' % (i + 1)
            if kind:
                ids = [x.strip() for x in m.group(2).split(',') if x.strip()]
                if not ids:
                    err('%s: empty %s tag' % (loc, kind))
                for rid in ids:
                    if not re.fullmatch(ID_RE, rid):
                        err('%s: malformed ID %r' % (loc, rid))
                        continue
                    if rid not in reg:
                        err('%s: cited ID %s does not exist in the register' % (loc, rid))
                        continue
                    st = reg[rid]
                    if kind == 'withdrawn':
                        withdrawn_ids.add(rid)
                    if kind in ('reg', 'reg-unrev'):
                        cited.add(rid)  # withdrawn tags never satisfy required content (review F4)
                    counts[(kind, st)] = counts.get((kind, st), 0) + 1
                    if 'CONTESTED' in st:
                        err('%s: %s is CONTESTED (%s) and may not be cited' % (loc, rid, st))
                        continue
                    if kind == 'reg':
                        if st == 'RETRACTED':
                            err('%s: %s is RETRACTED and cited as support' % (loc, rid))
                        elif st not in ELIGIBLE:
                            err('%s: %s is %s but cited without the UNREVIEWED marker (use reg-unrev)' % (loc, rid, st))
                        elif zone[i] and st not in HEADLINE_OK:
                            err('%s: headline zone cites %s with status %s (needs REVIEWED-CROSS-PROVIDER)' % (loc, rid, st))
                    elif kind == 'reg-unrev':
                        if st != 'UNREVIEWED':
                            err('%s: reg-unrev tag on %s whose status is %s' % (loc, rid, st))
                        if zone[i]:
                            err('%s: UNREVIEWED citation %s in a headline zone' % (loc, rid))
                    elif kind == 'withdrawn':
                        if st != 'RETRACTED':
                            err('%s: withdrawn tag on %s whose status is %s' % (loc, rid, st))
                        if zone[i]:
                            err('%s: withdrawn tag in a headline zone' % loc)
                if kind == 'reg-unrev':
                    rest = ln[m.end():].lstrip(' ')
                    if not rest.startswith(UNREV_MARKER):
                        err('%s: reg-unrev tag not followed by the visible marker %s' % (loc, UNREV_MARKER))
            elif m.group(4):
                key = m.group(4).strip()
                if key == 'ref needed':
                    pass
                elif key.startswith('arXiv:') and key[6:] in regtext:
                    # r2 (review R5): a bare arXiv id from a register Source cell has
                    # no content-checked ledger row, so it is not usable in the article.
                    err('%s: ESTABLISHED arXiv id %r: register-Source-only references are not content-checked; use a REFERENCES.md key at "Content checked" or "ref needed"' % (loc, key))
                elif key not in refkeys:
                    err('%s: ESTABLISHED reference %r is in neither REFERENCES.md nor a register cell' % (loc, key))
                elif not refkeys[key]:
                    err('%s: ESTABLISHED reference %r is in REFERENCES.md but not at the "Content checked" level required for article use' % (loc, key))
                counts[('ESTABLISHED', key)] = counts.get(('ESTABLISHED', key), 0) + 1
                if zone[i]:
                    err('%s: ESTABLISHED label in a headline zone' % loc)
            elif m.group(5):
                p = m.group(5).strip()
                if not os.path.isfile(os.path.join(ROOT, p.split('#')[0].split(' ')[0])):
                    err('%s: PROVENANCE path %r does not exist' % (loc, p))
                counts[('PROVENANCE', '')] = counts.get(('PROVENANCE', ''), 0) + 1
            elif m.group(6):
                counts[('PLACEHOLDER', '')] = counts.get(('PLACEHOLDER', ''), 0) + 1
                if zone[i]:
                    err('%s: placeholder in a headline zone' % loc)
            else:
                counts[(m.group(3), '')] = counts.get((m.group(3), ''), 0) + 1
    for rid, why in REQUIRED_CITATIONS.items():
        if rid not in cited:
            err('required content missing: no citation of %s (%s)' % (rid, why))

    # ---- body text: strip editorial lines and comments ---------------------
    body_lines = [l for l in lines if not l.lstrip().startswith('*Editorial:*')]
    body = '\n'.join(body_lines)
    body = re.sub(r'<!--\s*fp-ok:.*?-->', ' ' + FPOK + ' ', body)
    body = re.sub(r'<!--.*?-->', ' ', body, flags=re.S)
    if '<!--' in body or '-->' in body:
        err('unbalanced HTML comment')

    # word count: drop tags and markdown punctuation
    wtext = TAG_RE.sub(' ', body).replace(UNREV_MARKER, ' ').replace(FPOK, ' ')
    wtext = re.sub(r'\$[^$]*\$', ' x ', wtext)
    words = re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-]*", wtext)
    nwords = len(words)
    if not (WORD_MIN <= nwords <= WORD_MAX):
        err('word count %d outside [%d, %d]' % (nwords, WORD_MIN, WORD_MAX))

    # sentences: paragraphs = blocks separated by blank lines; headings separate
    paras, cur = [], []
    for l in body.split('\n'):
        if not l.strip() or l.startswith('#'):
            if cur:
                paras.append(' '.join(cur))
                cur = []
            if l.startswith('#'):
                paras.append(l)
            continue
        cur.append(l.strip())
    if cur:
        paras.append(' '.join(cur))
    allowed = load_allowlist(a.allowlist)
    n_untagged_total = [0]
    title_seen = [0]
    n3 = False
    untagged = 0
    caveat_ok = set()
    for p in paras:
        for s in ([p] if p.startswith('#') else split_sentences(p)):
            ok = FPOK in s
            exempt_heading = False
            if s.startswith('#'):
                # r3 (review D3-R2-01): headings are checked, not skipped.
                level = len(s) - len(s.lstrip('#'))
                htext = norm_sentence(s.lstrip('#').replace(FPOK, ' '))
                if level == 1 and htext == APPROVED_TITLE and title_seen[0] == 0:
                    title_seen[0] += 1
                    exempt_heading = True
                    ok = True  # the owner's fixed question; exempt by exact match only
                elif level == 1:
                    err('level-1 heading other than the single approved title %r: %s' % (APPROVED_TITLE, s[:160]))
                elif htext in approved_headings:
                    exempt_heading = True
                elif not TAG_RE.search(s):
                    err('heading is not on the approved-heading list and carries no tag: %s' % s[:160])
            plain_s = TAG_RE.sub(' ', s).replace(UNREV_MARKER, ' ').replace(FPOK, ' ')
            low = ' ' + re.sub(r'\s+', ' ', plain_s.lower()) + ' '
            for phr in plain:
                if re.search(r'(?<![a-z0-9])' + re.escape(phr) + r'(?![a-z0-9])', low) and not ok:
                    err('forbidden phrase %r without fp-ok annotation in: %s' % (phr, s[:160]))
            for phr in od:
                if re.search(r'(?<![a-z0-9])' + re.escape(phr) + r'(?![a-z0-9])', low):
                    if not ('OD-005' in s and 'prospective' in low and 'step-1' in low):
                        err('%r without OD-005 and both tolerance readings in: %s' % (phr, s[:160]))
            if N3_RE.search(plain_s) and 'foundational' in low:
                n3 = True
            for rx, why in BANNED_PARAPHRASES:
                if re.search(rx, low):
                    err('%s: %s' % (why, s[:160]))
            if exempt_heading:
                continue
            if s.startswith('#') and not TAG_RE.search(s):
                continue  # already failed above (unapproved, untagged heading)
            if CLAIM_TRIGGER_RE.search(plain_s) and not TAG_RE.search(s):
                untagged += 1
                err('claim-like sentence without a citation or label: %s' % s[:160])
            if a.list_untagged and not TAG_RE.search(s):
                sys.stderr.write('%s\n' % norm_sentence(s))
            # r2 (review R3): every untagged sentence must be on the hand-audited
            # allowlist of non-substantive sentences (exact text).
            if not TAG_RE.search(s):
                n_untagged_total[0] += 1
                if norm_sentence(s) not in allowed:
                    err('untagged sentence not on the audited allowlist: %s' % s[:160])
            else:
                # r2 (review R3): a tagged sentence must end with its tag(s); text
                # after the last tag would be an untagged claim riding on the tag.
                last = list(TAG_RE.finditer(s))[-1]
                tail = s[last.end():].replace(UNREV_MARKER, ' ').replace(FPOK, ' ')
                tail = TAG_RE.sub(' ', tail)
                if re.search(r'[A-Za-z0-9]', tail):
                    err('text after the last tag of a sentence: %s' % s[:160])
            for trig, need, why in CONDITIONAL_PHRASES:
                if re.search(trig, low) and not re.search(need, low):
                    err('%s: %s' % (why, s[:160]))
            # sentence-level caveat checks (r1 revision, review F1/F4)
            sup, wd = set(), set()
            for m in TAG_RE.finditer(s):
                if m.group(1) in ('reg', 'reg-unrev'):
                    sup.update(x.strip() for x in m.group(2).split(','))
                elif m.group(1) == 'withdrawn':
                    wd.update(x.strip() for x in m.group(2).split(','))
            if wd and not WITHDRAWAL_RE.search(plain_s):
                err('withdrawn tag %s without an explicit withdrawal statement in: %s' % (sorted(wd), s[:160]))
            elif wd and NEGATION_RE.search(plain_s):
                err('withdrawn tag %s in a sentence with a negation or reinstatement word: %s' % (sorted(wd), s[:160]))
            for rid, rx in QUALIFIED.items():
                if rid in sup and not re.search(rx, low):
                    err('sentence cites %s without the mandatory qualifier %r: %s' % (rid, rx, s[:160]))
            if sup & NO_NOVELTY_IDS and NOVELTY_ASSERT_RE.search(plain_s):
                err('novelty assertion in a sentence citing %s: %s' % (sorted(sup & NO_NOVELTY_IDS), s[:160]))
            for rid, rx, why in REQUIRED_CAVEATS:
                if rid in sup and re.search(rx, low):
                    caveat_ok.add((rid, rx))
    for rid, rx, why in REQUIRED_CAVEATS:
        if (rid, rx) not in caveat_ok:
            err('required caveat missing: no sentence citing %s states %r (%s)' % (rid, rx, why))
    if not n3:
        err('no N3 scope sentence ("neither confirm ... nor exclude ... foundational hypothesis")')

    # ---- report -------------------------------------------------------------
    out = []
    out.append('D3 article check: %s' % os.path.relpath(a.article, ROOT) if a.article.startswith(ROOT) else 'D3 article check: %s' % a.article)
    out.extend(info)
    out.append('headline zones: %d' % nzones)
    out.append('body word count: %d (range %d-%d)' % (nwords, WORD_MIN, WORD_MAX))
    for k in sorted(counts, key=str):
        out.append('citations %-10s %-28s %d' % (k[0], k[1], counts[k]))
    out.append('distinct register IDs cited in reg/reg-unrev tags (withdrawn mentions excluded): %d' % len(cited))
    out.append('distinct register IDs mentioned in withdrawn tags: %d' % len(withdrawn_ids))
    out.append('approved headings: %s, %d entries, sha256 %s' % (
        os.path.relpath(a.headings, ROOT), len(approved_headings),
        sha256(a.headings) if os.path.isfile(a.headings) else 'missing'))
    out.append('untagged body sentences: %d (allowlist %s, %d entries, sha256 %s)' % (
        n_untagged_total[0], os.path.relpath(a.allowlist, ROOT), len(allowed),
        sha256(a.allowlist) if os.path.isfile(a.allowlist) else 'missing'))
    for e in errors:
        out.append('FAIL: ' + e)
    out.append('RESULT: %s (%d failures)' % ('PASS' if not errors else 'FAIL', len(errors)))
    text = '\n'.join(out) + '\n'
    sys.stdout.write(text)
    if a.log:
        with open(a.log, 'w', encoding='utf-8') as fh:
            fh.write(text)
    return 0 if not errors else 1


if __name__ == '__main__':
    sys.exit(main())

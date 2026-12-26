#!/usr/bin/env python3
"""D2 r31 + D1 r22 (t1226-cf809a) task checker, PREREG §§5, 7. Stdlib only; read-only.

    python3 -I sim/lab/d2_r31_b6dalg-t1226-cf809a/check_r31.py [--root R] [--pretask] [--log P]

Default: rules C1-C8 on the after-text under ROOT; exit 0 with 'RESULT: PASS' only if every rule holds.
--pretask: rebuild the pre-edit report from the after-text and pretask_lines.json (the register pre-edit text is
its first 1484 lines) and report, per target, whether the rules flag it (REPRODUCED). Exit 0 if 24/24.
Required tokens are matched case-insensitively; forbidden phrases case-insensitively (PREREG §5).
"""
import argparse, csv, hashlib, io, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRE = HERE.parents[2] / "data/lab/d2_r31_b6dalg-t1226-cf809a/pretask_lines.json"
TR, REG = "publication/2026-12/TECHNICAL_REPORT.md", "publication/2026-12/CLAIMS_REGISTER.md"
TR_LINES = [378, 440, 445, 477, 682, 683, 793, 814, 843, 1107, 1115, 1117, 1118]
# revision 1 (PREREG_R1_ADDENDUM): only 378 is applied; the rest conflict with the passing frozen r30 line_diff.py
APPLIED_TR = {378}
DEFERRED_TR = [n for n in TR_LINES if n not in APPLIED_TR]
REG_LINES = {323: "B6D-09", 669: "B6D-09", 671: "B6D-11", 699: "B6D-16", 703: "B6D-20", 711: "B6D-28", 985: "B6C-15",
             986: "B6C-16", 1088: "B6D-28", 1123: "B6D-16", 1125: "B6D-20"}
FROZEN = {"publication/2026-12/POPULAR_SCIENCE_ARTICLE.md": "13eb381e710cce1925d745a73c73c1cd02bbb6ae8a1d2257d68ca6303fe3f210",
          "publication/2026-12/README.md": "7ada9fc260f69723753e130e0a978236a30c1550fe11b03cae87f6ba92ee5d05",
          "publication/2026-12/REFERENCES.md": "09ad8f24df67c175520e7e443f7b7fe676502b0a0e4e81e2d6ec3f93fd88deb8",
          "research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md": "629303e28fd42aa820bc0539d5fab7afb4dd640de273f3b94dde419be3ec9bfa",
          "research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md": "d799f099813076e713e3f85285f748defd2e99e5709322df4cfd4e196ac7fd5b",
          "research/track-d/D2-section9-t1218-fb2b1d/SECTION9_DRAFT.md": "90c61e5674d7b64f1d0cede0ee8d3edc0ba4a1b7901361c7bafa6f332709c6d3"}
HEADING = "### Per-entry notes, r22: B6d algebraic-error certificates (qualifications of existing entries)"
REQ = ["finite-grid", "P1", "S1", "S2", "S3", "S4", "G_ref", "G_h16", "G_h32", "G_r52", "A3–A6", "stage-4b", "premises 1–4",
       "stage-1", "not bounded", "MODERATE", "G_r80", "R0=36", "X2", "UNDECIDED", "B6D-31",
       "no bound on discretisation, box, continuum or joint-limit error"]
TAG = re.compile(r"\[(?:reg|unreg): [^\]]*\]")
LABEL = re.compile(r"\*\*\[([A-Z_]+)\]\*\*")
KINDS = {"ESTABLISHED", "MODEL_ASSUMPTION", "DERIVATION", "CONDITIONAL_CONSTRUCTION", "NUMERICAL_OBSERVATION", "HYPOTHESIS",
         "OPEN_QUESTION", "RETRACTED"}
FORBID = [re.compile(x, re.I) for x in (r"does not affect any of the cited B6d verdicts", r"peer[ -]review")]
POSCERT = re.compile(r"(?<![a-z])certified\b|\bcertifies\b|\bis covered\b", re.I)
CERTSTMT = re.compile(r"\b(is|are) (also )?certified\b|\bcertifies\b", re.I)
BADID = re.compile(r"\b(P[2-9]|S[5-9])\b")
DISC = re.compile(r"(?<!no )\bbound(s|ed)? (on )?(the )?(discreti[sz]ation|box|continuum|joint-limit)", re.I)
ANS = re.compile(r"(?<!partly )\banswered\b", re.I)
ANS_OK = "is answered on the tested grids by b6d-22"
OD = re.compile(r"\bOD-0\d\d\b")


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode("utf-8")).hexdigest()


def prose(s):
    return TAG.sub(" ", s)


def clauses(s):
    return re.split(r"(?<=[.;])\s+", s)


def content_checks(text, before=None, where=""):
    """PREREG §5 on one edited line or note row; returns list of messages."""
    bad = []
    p = prose(text)
    low = p.lower()
    for t in REQ:
        if t.lower() not in low:
            bad.append("%s: required token missing: %r" % (where, t))
    for rx in FORBID:
        if rx.search(p):
            bad.append("%s: forbidden phrase %r" % (where, rx.pattern))
    if ANS.search(low.replace(ANS_OK, "")):
        bad.append("%s: 'answered' without 'partly'" % where)
    for c in clauses(p):
        if POSCERT.search(c) and ("G_r80" in c or ("G_h32" in c and "R0=24" in c) or
                                  (re.search(r"G_h16|G_ref", c) and "R0=36" in c and "MODERATE" not in c)):
            bad.append("%s: uncertified cell presented as certified: %r" % (where, c[:120]))
        if "G_h32" in c and POSCERT.search(c) and "R0=36" not in c:
            bad.append("%s: G_h32 clause with 'certified' (sealed rule): %r" % (where, c[:120]))
        if re.search(r"test \(a\)|rescore", c, re.I) and CERTSTMT.search(c):
            bad.append("%s: test (a)/rescore row presented as certified: %r" % (where, c[:120]))
    if BADID.search(p):
        bad.append("%s: certificate-like ID other than P1, S1-S4: %s" % (where, BADID.search(p).group(0)))
    if DISC.search(p):
        bad.append("%s: certificates said to bound discretisation/box/continuum/joint-limit error" % where)
    if before is not None and not set(OD.findall(text)) <= set(OD.findall(before)):
        bad.append("%s: new owner-decision ID" % where)
    return bad


def reg_rows(lines):
    rows = {}
    for i, l in enumerate(lines):
        m = re.match(r"^\| ([A-Z0-9]+-[A-Z0-9-]+) \|", l)
        if m:
            c = [x.strip() for x in l.strip().strip("|").split(" | ")]
            if len(c) == 7 and c[2] in KINDS:
                rows.setdefault(m.group(1), (i + 1, c[2], c[5], c[6]))
    return rows


def check(root, pre=None):
    """Return (fails, per-target flags). pre = (tr_pre_lines, reg_pre_text) for --pretask mode."""
    rec = json.loads(PRE.read_text(encoding="utf-8"))
    tr = (root / TR).read_text(encoding="utf-8")
    reg = (root / REG).read_text(encoding="utf-8")
    F, flags = [], {}
    L = tr.split("\n")[:-1]
    # C1 report line diff
    P = list(L)
    for k, v in rec["TECHNICAL_REPORT.md"].items():
        if k.isdigit() and int(k) - 1 < len(P):
            P[int(k) - 1] = v
    if len(L) != rec["pre_line_count"]["TECHNICAL_REPORT.md"]:
        F.append("C1: report has %d lines, pre-edit %d" % (len(L), rec["pre_line_count"]["TECHNICAL_REPORT.md"]))
    elif sha("\n".join(P) + "\n") != rec["pre_sha256"]["TECHNICAL_REPORT.md"]:
        F.append("C1: report differs from the pre-edit text outside the declared lines")
    elif pre is None:
        # revision 1 (PREREG_R1_ADDENDUM): header line 20 and the deferred lines must be byte-identical (C8');
        # the applied lines must be changed
        if L[19] != rec["TECHNICAL_REPORT.md"]["20"]:
            F.append("C8': header line 20 changed although the r31 header note is DEFERRED-CHECKER-CONFLICT")
        for n in TR_LINES:
            same = L[n - 1] == rec["TECHNICAL_REPORT.md"][str(n)]
            if n in APPLIED_TR and same:
                F.append("C1: applied line %d unchanged" % n)
            if n in DEFERRED_TR and not same:
                F.append("C1: deferred line %d changed (DEFERRED-CHECKER-CONFLICT lines must stay byte-identical)" % n)
    # C2 register prefix and appended block
    pre_len = rec["pre_line_count"]["CLAIMS_REGISTER.md"]
    RL = reg.split("\n")
    prefix = "\n".join(RL[:pre_len]) + "\n"
    if sha(prefix) != rec["pre_sha256"]["CLAIMS_REGISTER.md"]:
        F.append("C2: register first %d lines are not byte-identical to the pre-edit register" % pre_len)
    tail = RL[pre_len:]
    if pre is None:
        if not tail or tail[0] != "" or len(tail) < 2 or tail[1] != HEADING:
            F.append("C2: appended block does not start with the r22 heading")
        if not any(x.startswith("## D1 r22 revision note") for x in tail):
            F.append("C2: no D1 r22 revision note")
    # C3 status cells
    before_rows = reg_rows(prefix.split("\n"))
    after_rows = reg_rows(RL)
    if len(before_rows) != 297 or {k: v[1:] for k, v in after_rows.items()} != {k: v[1:] for k, v in before_rows.items()}:
        F.append("C3: entry rows / Kind / Status / Reviews cells differ (%d before, %d after)" % (len(before_rows), len(after_rows)))
    # C4 frozen files
    for p, h in FROZEN.items():
        if sha((root / p).read_bytes()) != h:
            F.append("C4: %s changed" % p)
    # C5/C6 report lines
    for n in TR_LINES:
        if pre is None and n in DEFERRED_TR:
            continue  # byte-identity enforced in C1; the deferred pre-edit text is not a correction
        b, a = rec["TECHNICAL_REPORT.md"][str(n)], L[n - 1]
        msgs = content_checks(a, b, "TR:%d" % n)
        if LABEL.findall(a) != LABEL.findall(b) or TAG.findall(a) != TAG.findall(b):
            msgs.append("TR:%d: bold labels or [reg]/[unreg] tags changed" % n)
        if b.startswith("|") and a.count(" | ") != b.count(" | "):
            msgs.append("TR:%d: table cell count changed" % n)
        if n == 814:
            for t in ("UNCERTIFIED", "capped", "L7"):
                if t not in a:
                    msgs.append("TR:814: missing %r" % t)
        F += ["C5/C6 " + m for m in msgs]
        flags["TECHNICAL_REPORT.md:%d" % n] = bool(msgs)
    # C7 r22 rows
    rows = [x for x in tail if x.startswith("| r22/")]
    blk = "\n".join(tail)
    for rx in FORBID:
        if rx.search(blk):
            F.append("C6: forbidden phrase %r in the r22 block" % rx.pattern)
    if OD.search(blk):
        F.append("C6: owner-decision ID in the r22 block")
    if ANS.search(blk.lower()):
        F.append("C6: 'answered' without 'partly' in the r22 block")
    for n, eid in REG_LINES.items():
        hit = [r for r in rows if "CLAIMS_REGISTER.md:%d`" % n in r]
        msgs = []
        if len(hit) != 1:
            msgs.append("REG:%d: %d r22 rows name this line (need 1)" % (n, len(hit)))
        else:
            r = hit[0]
            c = [x.strip() for x in r.strip().strip("|").split(" | ")]
            if len(c) != 4 or eid not in c[1]:
                msgs.append("REG:%d: row malformed or entry %s not named" % (n, eid))
            msgs += content_checks(c[3] if len(c) == 4 else r, None, "REG:%d" % n)
            if eid in ("B6D-11", "B6D-20", "B6D-28") and "partly answered" not in r:
                msgs.append("REG:%d: %s note lacks 'partly answered'" % (n, eid))
            if "B6D-05" in c[1] and not all(t in r for t in ("UNCERTIFIED", "capped", "L7")):
                msgs.append("REG:%d: B6D-05 note lacks UNCERTIFIED/capped/L7" % n)
        F += ["C7 " + m for m in msgs]
        flags["CLAIMS_REGISTER.md:%d" % n] = bool(msgs)
    if pre is None and len(rows) != len(REG_LINES):
        F.append("C7: %d r22 rows, expected %d" % (len(rows), len(REG_LINES)))
    # C8 (round 0: header note present) is replaced by C8' in C1 above (revision 1). C9 (revision 1): the D1 r22
    # revision note must disclose the deferral and name every deferred line.
    if pre is None:
        rn = [x for x in tail if "DEFERRED-CHECKER-CONFLICT" in x]
        if not rn:
            F.append("C9: register r22 block does not disclose the DEFERRED-CHECKER-CONFLICT report lines")
        else:
            for n in DEFERRED_TR:
                if not re.search(r"\b%d\b" % n, rn[-1]):
                    F.append("C9: deferred report line %d not named in the r22 disclosure" % n)
    return F, flags


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--pretask", action="store_true")
    ap.add_argument("--log", default=None)
    a = ap.parse_args()
    root = Path(a.root).resolve()
    out = []
    if a.pretask:
        import tempfile, shutil
        rec = json.loads(PRE.read_text(encoding="utf-8"))
        tmp = Path(tempfile.mkdtemp(dir=str(Path(__import__("os").environ.get("LAB_SCRATCH", "data/lab/scratch")).resolve())))
        for p in list(FROZEN) + [TR, REG]:
            (tmp / p).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(root / p, tmp / p)
        L = (root / TR).read_text(encoding="utf-8").split("\n")
        for k, v in rec["TECHNICAL_REPORT.md"].items():
            L[int(k) - 1] = v
        (tmp / TR).write_text("\n".join(L), encoding="utf-8")
        RL = (root / REG).read_text(encoding="utf-8").split("\n")
        (tmp / REG).write_text("\n".join(RL[:rec["pre_line_count"]["CLAIMS_REGISTER.md"]]) + "\n", encoding="utf-8")
        out.append("pretask report sha256 %s" % sha((tmp / TR).read_bytes()))
        out.append("pretask register sha256 %s" % sha((tmp / REG).read_bytes()))
        F, flags = check(tmp, pre=True)
        for k, v in flags.items():
            out.append("target %s: %s" % (k, "REPRODUCED" if v else "NOT-REPRODUCED"))
        n = sum(flags.values())
        out.append("PRETASK_REPRODUCTION: %s (%d/%d targets)" % ("PASS" if n == 24 and len(flags) == 24 else "FAIL", n, len(flags)))
        shutil.rmtree(tmp)
        ok = n == 24
    else:
        F, flags = check(root)
        out += ["FAIL " + f for f in F]
        out.append("targets checked: %d; RESULT: %s" % (len(flags), "PASS" if not F else "FAIL (%d)" % len(F)))
        ok = not F
    text = "\n".join(out) + "\n"
    sys.stdout.write(text)
    if a.log:
        Path(a.log).write_text(text, encoding="utf-8")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

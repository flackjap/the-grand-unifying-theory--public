#!/usr/bin/env python3
"""Negative controls for quote_check.py (task t1230-65a0a1).

Usage: python3 -I controls.py <repo_root> <built_out_dir> <scratch_dir>
Copies the built outputs into <scratch_dir>/<control>/, applies one mutation each,
and requires quote_check.py to exit non-zero and to report the intended check code. The unmutated copy must pass.
Prints a deterministic log; exits 1 if any control is accepted or the baseline fails.
"""
import csv, io, json, os, shutil, subprocess, sys

root, built, scr = sys.argv[1], sys.argv[2], sys.argv[3]
HERE = os.path.dirname(os.path.abspath(__file__))
QC = os.path.join(HERE, "quote_check.py")


def edit(path, fn):
    rows = list(csv.reader(open(path, encoding="utf-8")))
    fn(rows)
    with open(path, "w", encoding="utf-8", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows(rows)


def col(rows, name):
    return rows[0].index(name)


def mut_quote(rows):          # (a) mutate one character of a cited quote
    c = col(rows, "quotes_json")
    q = json.loads(rows[1][c])
    q[1][2] = q[1][2].replace("REVIEWED", "REVIEWEd", 1)
    rows[1][c] = json.dumps(q, ensure_ascii=False)


def wrong_line(rows):         # (b) shift the line number of a quote
    c = col(rows, "quotes_json")
    q = json.loads(rows[1][c])
    q[1][1] = q[1][1] + 1
    rows[1][c] = json.dumps(q, ensure_ascii=False)


def missing_quote_locator(rows):  # (c1) drop the path of a quote
    c = col(rows, "quotes_json")
    q = json.loads(rows[1][c])
    q[1][0] = ""
    rows[1][c] = json.dumps(q, ensure_ascii=False)


def missing_wording_locator(rows):  # (c2) blank the proposed-wording locator
    rows[1][col(rows, "proposed_wording_locator")] = ""


def foreign_correction(rows):  # (d) a correction text that no record contains
    rows[1][col(rows, "proposed_wording")] = rows[1][col(rows, "proposed_wording")] + " (as clarified here)"


def bad_category(rows):       # (e) verdict outside the pre-registered categories
    rows[1][col(rows, "reradj_verdict")] = "PROBABLY-FINE"


def changed_source_verdict(rows):  # (f) silently changing a source audit's recorded verdict
    rows[1][col(rows, "recorded_verdict")] = "CONSISTENT"


def bad_absence(rows):        # (g) false absence claim
    c = col(rows, "absence_json")
    a = json.loads(rows[1][c])
    a[0][1] = "REVIEWED"
    rows[1][c] = json.dumps(a, ensure_ascii=False)


def bad_class(rows):          # (h) class not in the matrix vocabulary
    rows[1][col(rows, "proposed_class")] = "READY-ISH"


def uncited_relabelled(rows):  # (i) Addendum 2 B3 / review F2: an uncited file's quote relabelled 'cited',
    c = col(rows, "quotes_json")  # the genuinely cited quotes relabelled 'context' (TR:40)
    q = json.loads(rows[1][c])
    for x in q:
        if x[3] == "cited":
            x[3] = "context"
        elif x[3] == "context" and x[0].endswith("CLAIMS_REGISTER.md"):
            x[3] = "cited"
    rows[1][c] = json.dumps(q, ensure_ascii=False)


def absence_dropped(rows):    # (j) Addendum 2 B3 / review F2: ERROR-FOUND (TR:40) with its absence checks removed
    rows[1][col(rows, "absence_json")] = "[]"


def annex_hand_edit(path):    # (k) Addendum 2 B3 / review F5: hand edit of the installed annex (verdict flipped)
    s = open(path, encoding="utf-8").read()
    old = "- **Re-adjudication (this task):** **ERROR-FOUND**"
    assert old in s
    open(path, "w", encoding="utf-8").write(s.replace(old, "- **Re-adjudication (this task):** **CONSISTENT**", 1))


CONTROLS = [
    ("baseline_unmutated", None, None, 0, None),
    ("a_mutated_quote", "verdicts.csv", mut_quote, 1, 'V2'),
    ("b_wrong_line_number", "verdicts.csv", wrong_line, 1, 'V2'),
    ("c1_missing_quote_locator", "verdicts.csv", missing_quote_locator, 1, 'V3'),
    ("c2_missing_wording_locator", "items.csv", missing_wording_locator, 1, 'I1'),
    ("d_correction_from_no_record", "items.csv", foreign_correction, 1, 'I2'),
    ("e_uncategorized_verdict", "verdicts.csv", bad_category, 1, 'V1'),
    ("f_changed_source_verdict", "items.csv", changed_source_verdict, 1, 'I2'),
    ("g_false_absence_claim", "verdicts.csv", bad_absence, 1, 'V4'),
    ("h_class_outside_vocabulary", "class_changes.csv", bad_class, 1, 'C1'),
    ("i_uncited_quote_as_cited", "verdicts.csv", uncited_relabelled, 1, 'V3b'),
    ("j_error_found_no_absence", "verdicts.csv", absence_dropped, 1, 'V4b'),
    ("k_annex_hand_edit", "ANNEX_R2.md", annex_hand_edit, 1, 'V6'),
]

bad = 0
print("controls for quote_check.py (expect: baseline exit 0, every mutation exit non-zero with its intended check code)")
for name, fn_file, fn, expect, code in CONTROLS:
    d = os.path.join(scr, name)
    if os.path.isdir(d):
        shutil.rmtree(d)
    shutil.copytree(built, d)
    if fn and fn_file.endswith(".md"):
        fn(os.path.join(d, fn_file))
    elif fn:
        edit(os.path.join(d, fn_file), fn)
    p = subprocess.run([sys.executable, "-I", QC, root, d], capture_output=True, text=True)
    got = sorted({l.split()[1] for l in p.stdout.splitlines() if l.startswith("FAIL ")})
    # a mutation counts as rejected only if quote_check fails AND reports the intended check code
    ok = (p.returncode == 0 and not got) if expect == 0 else (p.returncode != 0 and code in got)
    first = [l for l in p.stdout.splitlines() if l.startswith("FAIL " + (code or "") + " ")][:1]
    print("%-30s exit=%d expect=%s codes=%s %s %s" % (name, p.returncode, code or "-", ",".join(got) or "-",
                                                   "OK" if ok else "UNEXPECTED", ("| " + first[0]) if first else ""))
    bad += 0 if ok else 1
print("controls: %s (%d unexpected)" % ("ALL AS EXPECTED" if not bad else "FAILED", bad))
sys.exit(1 if bad else 0)

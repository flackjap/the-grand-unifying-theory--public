#!/usr/bin/env python3
"""Generate the reader-facing ANNEX.md from items.csv and primary_checks.csv (PREREG_ADDENDUM_1 A6).
Every quoted or correction text is copied verbatim from items.csv; no wording is written here except labels.
Usage: annex.py ITEMS_CSV PRIMARY_CSV OUT_MD
"""
import csv, sys
from collections import Counter

csv.field_size_limit(10**8)
CMD = "sh sim/lab/known_defects_annex-t1230-774401/run_all.sh"
NAMES = {"publication/2026-12/TECHNICAL_REPORT.md": "Technical report",
         "publication/2026-12/CLAIMS_REGISTER.md": "Claims register",
         "publication/2026-12/POPULAR_SCIENCE_ARTICLE.md": "Popular-science article"}


def fence(t):
    return "~~~~text\n" + t + "\n~~~~"


def main(items, primary, out):
    R = list(csv.DictReader(open(items, newline="", encoding="utf-8")))
    P = {r["item"]: r for r in csv.DictReader(open(primary, newline="", encoding="utf-8"))}
    pc = Counter(r["persistence"] for r in R)
    nc = sum(1 for r in R if r["correction_kind"] == "RECORDED-CORRECTION")
    o = []
    o.append("# Known defects and corrections: annex to the provisional drafts (t1230-774401)\n")
    o.append("**What this is** [MODEL_ASSUMPTION: the snapshot files are authentic; they are pinned by SHA-256 in "
             "`data/lab/known_defects_annex-t1230-774401/inputs_sha256_start.txt`]. A reader's list of %d known, "
             "still-live defects in the provisional technical report, article, claims register and the Section 1, 2 and "
             "9 drafts. **This annex changes no draft, register cell, status, checker or owner decision, and grants no "
             "clearance.** Every correction below is copied from a committed record field; none was written by this "
             "task. Scope (N3): the text and provenance of the drafts only, with no claim about physics, any model class "
             "or the foundational hypothesis. Classes are carried as recorded, not re-adjudicated.\n" % len(R))
    o.append("**Summary** [NUMERICAL_OBSERVATION; command: `%s`]. Persistence: %s. Items with a recorded correction: "
             "%d of %d. ERROR-FOUND primary-evidence verdicts: %s.\n" % (
                 CMD, ", ".join("%d %s" % (v, k) for k, v in sorted(pc.items())), nc, len(R),
                 ", ".join("%d %s" % (v, k) for k, v in sorted(Counter(x["verdict"] for x in P.values()).items()))))
    o.append("**How to read an entry** [NUMERICAL_OBSERVATION; same command]. *Defective text* is the exact string "
             "searched for; its SHA-256 is of its UTF-8 bytes. *Persistence* is PRESENT (once, at the recorded line), "
             "MOVED, ABSENT or AMBIGUOUS (more than one occurrence). *Replaces* is the text the recorded correction "
             "replaces, when the record gives it; it can differ in span from the defective text. *Gating* is copied "
             "verbatim from the record; \"(source field ends here)\" marks a record field that ends without terminal "
             "punctuation. A *caveat* is a verbatim line from a committed record that qualifies the correction.\n")
    for r in R:
        it = r["item"]
        where = NAMES.get(r["target_file"], "`%s`" % r["target_file"])
        o.append("## %s: %s line %s\n" % (it, where, r["recorded_line"]))
        o.append("[NUMERICAL_OBSERVATION; command: `%s`; row `%s` of `items.csv`]\n" % (CMD, it))
        o.append("- **Class (as recorded):** %s" % r["defect_class"])
        loc = "`%s:%s`" % (r["target_file"], r["recorded_line"])
        if r["persistence"] != "PRESENT":
            loc += "; found on lines %s" % r["found_lines"]
        o.append("- **Location:** %s" % loc)
        o.append("- **Persistence:** %s (quoted-text source: %s)" % (r["persistence"], r["needle_source"]))
        o.append("- **Source record line:** `%s`" % r["source_record_line"])
        o.append("- **Defective text** (SHA-256 `%s`):\n\n%s\n" % (r["quoted_text_sha256"], fence(r["quoted_text"])))
        if r["correction_kind"] == "RECORDED-CORRECTION":
            if r["correction_old"]:
                o.append("- **Replaces** (SHA-256 `%s`):\n\n%s\n" % (r["correction_old_sha256"], fence(r["correction_old"])))
            o.append("- **Recorded correction** (from `%s`, type %s, SHA-256 `%s`):\n\n%s\n" % (
                r["correction_locator"], r["correction_source_type"], r["correction_sha256"], fence(r["correction_text"])))
            if r["extra_correction_text"]:
                o.append("- **Second recorded edit on the same line** (from `%s`, `TR_EDITS_EXTRA`): replaces\n\n%s\n\n  with\n\n%s\n" % (
                    r["correction_locator"].split("#")[0], fence(r["extra_correction_old"]), fence(r["extra_correction_text"])))
        else:
            o.append("- **Recorded correction:** no recorded correction. Recorded reason (verbatim, from `%s`):\n\n%s\n" % (
                r["reason_locator"], fence(r["reason_text"])))
        if r["correction_caveat"]:
            o.append("- **Caveat** (verbatim, `%s`):\n\n%s\n" % (r["correction_caveat_locator"], fence(r["correction_caveat"])))
        g = r["gating_as_recorded"] + (" (source field ends here)" if r["gating_ends_without_terminal_punctuation"] == "True" else "")
        o.append("- **Gating owner decision or checker (verbatim):** %s" % g)
        o.append("- **OD reference reading (as recorded):** %s (%s)" % (r["od_reference_reading"], r["od_ids"]))
        if it in P:
            p = P[it]
            o.append("- **Independent primary-evidence verdict:** **%s**. Evidence: %s. Command: `%s`. Values: see "
                     "`primary_checks.csv`, row `%s`." % (p["verdict"], p["primary_locator"], p["command"], it))
        o.append("")
    o.append("## Limitations\n")
    o.append("[OPEN_QUESTION] Whether R24-L1424 is PRESENT (as `blockers.csv` records) or AMBIGUOUS (as its source ledger "
             "and this annex find) depends on whether line-specific matching is accepted; this annex does not decide it.\n")
    o.append("[OPEN_QUESTION] The OD016 corrections are five-cell texts that the caveat says must be restated before they "
             "are applied; this annex quotes them as recorded and does not use any restatement.\n")
    open(out, "w", encoding="utf-8").write("\n".join(o))
    print("annex: %d entries" % len(R))


if __name__ == "__main__":
    main(*sys.argv[1:4])

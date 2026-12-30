# PREREG Addendum 2 (post-review, revision 1, task t1230-65a0a1)

**Written:** 2026-12-30, about 12:11Z. This is after the seal of `PREREG.md` (`cb4a8d1a…b767d9`), after Addendum 1 (`874233…711425`), after all outputs of revision 0 were built, and after the same-provider review of revision 0 (`.lab/REVIEW.json`, findings F1–F5). It is written **before** the revision-1 outputs are regenerated. Its SHA-256 is in `PREREG_ADDENDUM_2.sha256.txt`.

It changes **no verdict, no category, no borderline flag, no adjacent reading and no threshold**, whether of `PREREG.md`, of Addendum 1 or of any earlier task. It also changes no source audit's recorded verdict. It corrects one role label, rewords one rationale, makes the class-name semantics more modest, adds checks to this task's own checker, and adds disclosure.

## B1. ART:9 — role label and rationale (review F1)

- **Role label.** The quote `docs/lab/D3_R4_REPORT.md:110` (the post-r4 article SHA-256 `13eb381e…f210`) is in a file the banner cites under Addendum 1 A1 (`D3 r4` → `docs/lab/D3_R4_REPORT.md`). In revision 0 it was labelled `context`, which the `adjudication.json` note defines as "an uncited file". That was inconsistent. It is relabelled `cited`. The D3 r5 and D3 r6 quotes stay `context`, because the banner does not name those labels.
- **Rationale.** The revision-0 wording "the sealed rule judges only against cited targets, so it cannot see staleness" (ANNEX E2), and "the contradicting evidence is necessarily uncited" (REPORT §3.2), were **false**. The cited D3 r4 record itself pins an article hash that the live article does not match. The accurate statement is this. The ART:9 verdict CONSISTENT depends on reading the banner as naming the task under which the draft was last labelled, and not as asserting that the live text is the r4 text. The ERROR-FOUND reading, which is the spot audit's ART-05 verdict, has support **inside a cited target**.
- **Verdict.** The verdict stays CONSISTENT (borderline, adjacent ERROR-FOUND), because PREREG §6 froze it. The revision-0 framing "not evidence that the spot audit erred / a limitation of the rule" is withdrawn. The disagreement with the spot audit remains reported and unresolved. Under the evidence now stated, the spot audit's reading is at least as well supported by the cited targets as this task's frozen verdict.

## B2. Class name `BLOCKED-BY-LIVE-ERROR` (review F3; qualifies PREREG §8)

PREREG §8 said that `BLOCKED-BY-LIVE-ERROR` "is the existing 12-30 matrix class name for rows carrying live ERROR-FOUND/MISSING-PREMISE defects". The pinned inputs do not establish that definition. The matrix's class rules are inherited from a task that is not among this task's inputs. The rules were neither inspected nor re-run. In `matrix.csv` all 23 rows of that class carry a non-empty `blocker` (OD and/or checker tokens). Several of them have `worst_live_verdict` equal to `none`, `FAITHFUL` or `CONFIRMED` (for example `TR:123:3.6`, `TR:164:3.8`, `ART:73:6`). The four rows proposed here have blocker `none`. From now on the class name is used **by analogy** with the matrix vocabulary only, and the matrix's own rule might assign a different class to these rows. The arithmetic of PREREG §8 (conservative, lenient and per-reading classes) is unchanged.

## B3. Checker additions (review F2, F5)

These checks are added to this task's own `quote_check.py`. They only add rejections and remove none. They are a strengthening of this task's verification code, not a change to any acceptance criterion.

- **V3b.** Every `cited` quote's path must be a cited target of the defective text itself, derived mechanically from that text: a repository path it names (in backticks or a `[PROVENANCE: …]` tag); a label `D<n> r<k>` → `docs/lab/D<n>_R<k>_REPORT.md` (A1); or an audit id → a file under `research/track-d/*-<id>/` (PREREG §5). A `sentence` quote must be on the location's draft.
- **V4b.** An ERROR-FOUND verdict needs at least one absence check, and every absence check must be on a cited target.
- **V6.** `ANNEX_R2.md` must contain every location's defective text, verdict line and quote lines, and every unit's proposed wording.
- **New negative controls:**
  - (i) an uncited file's quote relabelled `cited`, with the genuinely cited quotes relabelled `context` (the reviewer's mutation);
  - (j) an ERROR-FOUND location with its absence checks removed;
  - (k) a hand edit flipping a verdict in `ANNEX_R2.md`.
- **Hand edits.** `run_all.sh` also records, in `run_compare.log`, whether each installed output was byte-identical to the fresh build before installation.

## B4. Disclosure: what the committed artefacts cannot show (review F4)

The ordering seal (11:54:36Z) → own verdicts recorded (11:56:40Z) → source rationale read rests on the author's self-report. The same holds for the 20-file scratch pin at 11:53:04Z. The scratch files (`blind_verdicts.txt`, the initial pin) are not evidence, and they are no longer present in the workspace, so their hashes cannot be committed now. The workspace is not a git repository, so no commit timestamps exist. **None of these orderings can be verified from committed artefacts.** What can be verified is that the committed verdicts equal the verdicts in `adjudication.json` and that the outputs regenerate from it.

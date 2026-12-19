# Replaying the audit

Run at the snapshot root with LAB_SCRATCH set to the sanctioned scratch directory. Python assertions must be enabled.

```sh
s=sim/lab/d2_s4c1a_xverify_t1219-0062fc
d=data/lab/d2_s4c1a_xverify_t1219-0062fc
r=research/track-d/D2-s4c1a-xverify-t1219-0062fc
(cd "$r" && shasum -a 256 -c PREREG.sha256.txt)
(cd "$d" && shasum -a 256 -c controls_key.sha256.txt)
python3 -I "$s/audit.py" replay
python3 -I "$s/numbers.py"
python3 -I sim/lab/d2_report/audit_strongest_section4_c1a.py
shasum -a 256 -c "$r/results.sha256.txt"
```

The initial command after sealing the protocol was `python3 -I sim/lab/d2_s4c1a_xverify_t1219-0062fc/audit.py prepare`. It refuses to replace a key seal. Replay reconstructs the same scratch batch and compares the key byte for byte. No preparation is needed on a delivered tree.

grades.txt contains human decisions keyed to shuffled IDs, one verdict letter followed by source references and a reason. Source codes and verdict letters expand through paths and labels in audit.py. A reference is a letter plus a range or at least two digits for a single line in a document. Lowercase CSV codes also accept single digits so p2 is a reference while V1 remains prose. The grade seal predates the join. Replay verifies the seals, cited register tokens, line coverage by an independent heading scan, and exact table contents. It replays recorded judgments without automating scientific interpretation. All verdict rationales are editorial DERIVATION from the primary_trace rows and the corresponding draft context. controls.log records comparison with the sealed mutations. The two numerical commands read committed evidence only. No artifacts in scratch are required for replay.

The post-review decisions in revisions.txt supersede only original IDs Q002, Q036 and Q079 after the initial grade seal is checked. The results manifest covers this separate revision layer. The original key, protocol, controls and grades remain sealed. To regenerate the tables in a scratch copy, omit verdicts.csv, primary_trace.csv and coverage.log there before replay. Existing outputs must match byte for byte.

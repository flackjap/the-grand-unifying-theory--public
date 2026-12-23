# Preserved scratch exports, 22 December 2026

The committed checksum lists under `data/lab/` name 252 files that the lab never committed: scratch exports, eigensolver inputs and outputs, synthetic controls and intermediate tables from the B4k, B4s, B6d and report-check tasks. The re-execution audit `research/track-b/xaudit-reexec-t1221-9da2ce/AUDIT.md` could not rehash them because the only copies lived in the runner's local task workspaces, which are not under version control.

Every listed file was found byte for byte in those workspaces. This folder preserves one copy of each distinct file (205 distinct digests), so the checksum lists can now be checked against real bytes.

- `b4k/` holds the 56 distinct B4k files, including the finite-matrix exports behind the B4K-07, B4K-10 and B4K-11 root counts.
- `other/` holds the 149 distinct B4s, B6d and report-check files.
- Each `SHA256SUMS.txt` verifies its `files/` tree (`shasum -a 256 -c SHA256SUMS.txt`).
- Each `PROVENANCE.json` maps every digest to the committed checksum list that names it and to the workspace copies it was found in.

Hash equality shows that these are the bytes the lists describe. It cannot show when the bytes were produced. Nothing here changes a verdict, a register status or a preregistration. The files were copied into this archive folder, not restored to their listed paths, so every existing directory keeps its original contents.

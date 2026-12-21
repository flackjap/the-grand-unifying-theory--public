#!/bin/sh
set -eu
cd "$(dirname "$0")/../../.."
(cd research/track-b/xaudit-reexec-t1221-9da2ce && shasum -a 256 -c PROTOCOL.sha256.txt)
python3 -I sim/lab/xaudit_reexec_t1221-9da2ce/audit.py
(cd data/lab/xaudit_reexec_t1221-9da2ce && shasum -a 256 -c SHA256SUMS.txt)

# Reproduce the finite E2 verification

Run at repository root in a disposable snapshot with LAB_SCRATCH set. The commands regenerate evidence in the three task directories. Save the original runs.json first (the snippet loads it before writing). The driver checks both preregistration hashes and caps individual subprocess times. Use the task wall limit of 1200 seconds for the session. No network or external packages.

```sh
export TMPDIR="$LAB_SCRATCH"
S=sim/lab/e2_xverify_t1222-755f26
D=data/lab/e2_xverify_t1222-755f26
R=research/track-c/E2-section6-xverify-t1222-755f26
shasum -a 256 -c "$R/PREREG.sha256.txt"
sed 's|  .*/sim/lab/|  sim/lab/|' "$D/seal.txt" | shasum -a 256 -c -
python3 -c '
import json,sys,subprocess,pathlib
log=pathlib.Path(sys.argv[1])/"runs.json"
runs=json.loads(log.read_text())
log.write_text("[]")
for item in runs:
    subprocess.run([sys.executable,sys.argv[2]+"/run.py",item["command"]],check=True)
' "$D" "$S"
```

The command strings in runs.json are the exact shell recipes. The first builds and pilots, the second runs Simpson and all 200 seeds and seals results. The third redirects the original README block into scratch. The remaining commands check repository targets using copies and independently apply the decision rules. For a science-only rerun omit the entry containing make verify. The raw MC file has seed followed by four means in source order. mc.sha256 hashes it. The initial seal uses absolute source paths from Python, hence the path normalization above. Timestamp, toolchain and local paths can vary. findings.csv and the report are author assessments.

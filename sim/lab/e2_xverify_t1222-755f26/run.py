import datetime, hashlib, json, os, subprocess, sys, time
from pathlib import Path
s=Path(__file__).parent
r=Path('research/track-c/E2-section6-xverify-t1222-755f26')
d=Path('data/lab')/s.name
w=Path(os.environ['LAB_SCRATCH'])
os.environ.update(S=str(s),R=str(r),D=str(d),W=str(w),TMPDIR=str(w),
                  B='data/lab/d2_report/section6', P='sim/lab/d2_section6',
                  PYTHONDONTWRITEBYTECODE='1',CLANG_MODULE_CACHE_PATH=str(w/'modules'))
log=d/'runs.json'
runs=json.loads(log.read_text()) if log.exists() else []
digest=hashlib.sha256((r/'PREREG.md').read_bytes()).hexdigest()
assert digest==(r/'PREREG.sha256.txt').read_text().split()[0]
a=Path('research/track-c/E2-section6-audit')
assert hashlib.sha256((a/'PREREG.md').read_bytes()).hexdigest()==(a/'PREREG.sha256.txt').read_text().split()[0]
start=time.time()
limit=min(540,1200-sum(x['seconds'] for x in runs))
try:
    rc=subprocess.run(['bash','-ec','set -o pipefail\n'+sys.argv[1]],timeout=limit).returncode
except subprocess.TimeoutExpired:
    rc=124
runs.append(dict(utc=datetime.datetime.utcfromtimestamp(start).isoformat(),seconds=time.time()-start,
                 command=sys.argv[1],exit=rc,hash_ok=digest,audit_hash_ok=True))
log.write_text(json.dumps(runs,indent=2)+'\n')
sys.exit(rc)

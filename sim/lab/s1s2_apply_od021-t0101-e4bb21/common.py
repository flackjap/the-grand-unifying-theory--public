"""Shared helpers for task t0101-e4bb21. Stdlib only."""
import hashlib, json, re
from pathlib import Path

DATA = Path("data/lab/s1s2_apply_od021-t0101-e4bb21")
RES = Path("research/track-d/s1s2-apply-od021-t0101-e4bb21")
MANIFEST = DATA / "pre_lines_manifest.json"
TAGS = re.compile(r"\[(?:reg|unreg|scope):[^\]]*\]")
LABELS = re.compile(r"\*\*\[[A-Z_]+\]\*\*")
REGTAG = re.compile(r"\[reg: ([A-Z0-9]+-[0-9]+); ([A-Z_]+); ([A-Z-]+)\]")


def h(s):
    return hashlib.sha256(s.encode("utf-8") if isinstance(s, str) else s).hexdigest()


def fsha(p):
    return h(Path(p).read_bytes())


def lines_of(p):
    L = Path(p).read_text(encoding="utf-8").split("\n")
    if L[-1] != "":
        raise SystemExit("%s must end with a newline" % p)
    return L[:-1]


def source_line(src, n, pre30="data/lab/d2_report/foundfix-t1224-90a972/pretask_lines.json", over=None):
    over = over or {}
    if src == pre30:
        d = json.loads(Path(src).read_text(encoding="utf-8"))
        return d["pre_lines"].get(str(n))
    L = Path(over.get(src, src)).read_text(encoding="utf-8").split("\n")
    return L[n - 1] if 1 <= n <= len(L) else None


def register_status(reg_path):
    """ID -> set of (kind, status) over main-table rows (same parse as check_s1s2_current.py rule R)."""
    KINDS = {"ESTABLISHED", "MODEL_ASSUMPTION", "DERIVATION", "CONDITIONAL_CONSTRUCTION", "NUMERICAL_OBSERVATION",
             "HYPOTHESIS", "OPEN_QUESTION"}
    ST = {"UNREVIEWED", "REVIEWED-SAME-PROVIDER", "REVIEWED-CROSS-PROVIDER", "CONTESTED", "RETRACTED"}
    rows = {}
    for line in Path(reg_path).read_text(encoding="utf-8").split("\n"):
        if not line.startswith("| "):
            continue
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if not c or not re.fullmatch(r"[A-Z0-9]+-[0-9]+", c[0]):
            continue
        k = next((i for i in range(2, len(c)) if c[i] in KINDS), None)
        if k is None:
            continue
        s = next((i for i in range(k + 1, len(c)) if c[i] in ST), None)
        if s is None:
            continue
        rows.setdefault(c[0], set()).add((c[k], c[s]))
    return rows

"""D2 r21 workspace manifest. Reuses the read-only functions of sim/lab/d2_report/r20_c1a_s4/manifest_r20.py (not
edited) with the D2 r21 scope_paths. Modes as there: snap ROOT OUT | diff A B | newer ROOT REF.
Exclusions: .git/, .lab/, data/lab/scratch/ (the sanctioned scratch area, OD-002).
Usage: python3 -I -B sim/lab/d2_report/r21_s8/manifest_r21.py MODE ARGS...
"""
import importlib.util, os, sys

sys.dont_write_bytecode = True
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "r20_c1a_s4", "manifest_r20.py")
_s = importlib.util.spec_from_file_location("manifest_r20", _p)
M = importlib.util.module_from_spec(_s)
_s.loader.exec_module(M)
M.SCOPE = ["publication/2026-12/TECHNICAL_REPORT.md", "publication/2026-12/CLAIMS_REGISTER.md",
           "docs/lab/D2_R21_REPORT.md", "data/lab/d2_report/r21_s8/*", "sim/lab/d2_report/r21_s8/*"]

if __name__ == "__main__":
    mode, args = sys.argv[1], sys.argv[2:]
    sys.exit({"snap": M.snap, "diff": M.diff, "newer": M.newer}[mode](*args))

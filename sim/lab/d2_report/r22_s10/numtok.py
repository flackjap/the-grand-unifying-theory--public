"""Number tokens of an r22 line for check_r22.py rule (j): code spans, [reg:]/[unreg:] tags, identifiers
(B4K-06, U10-14, OD-013, t1219-d21a87, G_r52, r16, D10, C3/C4, R0 ...), dates and section references are removed first."""
import re

STRIP = [r"`[^`]*`", r"\[(?:un)?reg:[^\]]*\]", r"\d{4}-\d{2}-\d{2}", r"§+\s*[\d.]+(?:\s*[–,-]\s*[\d.]+)*",
         r"\b[A-Za-z][A-Za-z0-9]*(?:_[A-Za-z0-9]+)*(?:-[A-Za-z0-9]+)*-\d+[A-Za-z0-9]*\b", r"\b[A-Za-z]+_?\{?[A-Za-z]*\}?\d+[A-Za-z0-9]*\b",
         r"\$R_0=", r"\$L_\\rho=", r"\$L_z=", r"\$h="]

def numbers(line):
    s = line
    for p in STRIP:
        s = re.sub(p, " ", s)
    return re.findall(r"(?<![\w.])\d+(?:\.\d+)?(?![\w])", s)

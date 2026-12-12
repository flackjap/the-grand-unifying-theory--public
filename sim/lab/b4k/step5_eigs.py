#!/usr/bin/env python3
# B4k step 5: floating symmetric eigenvalues (lowest six, with residuals and channel weights) of the EXPORTED K_0 at
# omega=0.474, h=0.2, r_max in {40,60,80}, and evaluation of the predictions frozen in
# research/track-b/B4k-krein-index/PREREG_STEP5.md (section P).  Python stdlib only; LAPACK dsyev via ctypes.
# Usage (called by sim/lab/b4k/run_step5.sh):  python3 -I step5_eigs.py OUTDIR PREREG_LINE export40 export60 export80
import ctypes, ctypes.util, math, os, sys


def load_lapack():
    cands = ["/System/Library/Frameworks/Accelerate.framework/Accelerate"]
    for nm in ("lapack", "openblas"):
        p = ctypes.util.find_library(nm)
        if p: cands.append(p)
    for c in cands:
        try:
            lib = ctypes.CDLL(c)
            lib.dsyev_
            return lib, c
        except (OSError, AttributeError):
            continue
    raise SystemExit("no LAPACK with dsyev_ found (operational failure)")


def read_export(path):
    hdr, ent = {}, []
    n = None
    with open(path) as fh:
        for line in fh:
            if line.startswith("#"):
                p = line[1:].split()
                if len(p) == 2: hdr[p[0]] = p[1]
                continue
            p = line.split()
            if p[0] == "K":
                ent.append((int(p[1]), int(p[2]), float.fromhex(p[3])))
    n = int(hdr["n"])
    return hdr, n, ent


def dsyev(lib, n, ent):
    A = (ctypes.c_double * (n * n))()
    for i, j, v in ent:              # upper triangle given; fill both (column-major)
        A[j * n + i] = v
        A[i * n + j] = v
    w = (ctypes.c_double * n)()
    nn, lw, info = ctypes.c_int(n), ctypes.c_int(-1), ctypes.c_int(0)
    q = (ctypes.c_double * 1)()
    lib.dsyev_(b"V", b"U", ctypes.byref(nn), A, ctypes.byref(nn), w, q, ctypes.byref(lw), ctypes.byref(info))
    lw = ctypes.c_int(int(q[0]))
    work = (ctypes.c_double * lw.value)()
    lib.dsyev_(b"V", b"U", ctypes.byref(nn), A, ctypes.byref(nn), w, work, ctypes.byref(lw), ctypes.byref(info))
    if info.value != 0: raise SystemExit("dsyev info %d" % info.value)
    return list(w), A


def matvec(n, ent, x):
    y = [0.0] * n
    for i, j, v in ent:
        y[i] += v * x[j]
        if i != j: y[j] += v * x[i]
    return y


def ldl_inertia_neg(n, ent, s, N):
    # nonbinding cross-check: float LDL^T (no pivoting) of K - sI after interleaving (U_i,V_i,W_i) -> banded, count negatives
    perm = lambda k: 3 * (k % N) + k // N
    rows = {}
    for i, j, v in ent:
        a, b = perm(i), perm(j)
        if a > b: a, b = b, a
        rows[(a, b)] = rows.get((a, b), 0.0) + v
    bw = max(b - a for (a, b) in rows)
    M = [dict() for _ in range(n)]
    for (a, b), v in rows.items(): M[a][b] = v
    for k in range(n): M[k][k] = M[k].get(k, 0.0) - s
    neg = 0
    for k in range(n):
        d = M[k].get(k, 0.0)
        if d < 0: neg += 1
        if d == 0.0: d = 1e-300
        for j in range(k + 1, min(n, k + bw + 1)):
            lkj = M[k].get(j, 0.0)
            if lkj == 0.0: continue
            f = lkj / d
            for m in range(j, min(n, k + bw + 1)):
                ukm = M[k].get(m, 0.0)
                if ukm != 0.0: M[j][m] = M[j].get(m, 0.0) - f * ukm
    return neg


def main():
    out, prereg_line, paths = sys.argv[1], sys.argv[2], sys.argv[3:6]
    lib, libname = load_lapack()
    Rs = [40, 60, 80]
    res, lines = {}, [prereg_line, "LAPACK: %s (dsyev JOBZ=V)" % libname]
    csv = ["r_max,N,n,k,lambda,residual_2norm,wU,wV,wW,class"]
    for R, p in zip(Rs, paths):
        hdr, n, ent = read_export(p)
        N = int(hdr["N"])
        w, A = dsyev(lib, n, ent)
        rows = []
        for k in range(7):
            x = [A[k * n + i] for i in range(n)]
            nx = math.sqrt(sum(t * t for t in x)); x = [t / nx for t in x]
            Kx = matvec(n, ent, x)
            r = math.sqrt(sum((Kx[i] - w[k] * x[i]) ** 2 for i in range(n)))
            wU = sum(t * t for t in x[:N]); wV = sum(t * t for t in x[N:2 * N]); wW = sum(t * t for t in x[2 * N:])
            cls = "W" if wW >= 0.5 else ("V" if wV >= 0.5 else ("U" if wU >= 0.5 else "mixed"))
            rows.append((w[k], r, wU, wV, wW, cls))
            if k < 6:
                csv.append("%d,%d,%d,%d,%.15e,%.3e,%.6f,%.6f,%.6f,%s" % (R, N, n, k + 1, w[k], r, wU, wV, wW, cls))
        s = 0.5 * (w[5] + w[6])
        nneg = ldl_inertia_neg(n, ent, s, N)
        hd = [float(hdr["dsyev_minK"]), float(hdr["dsyev_minK2"]), float(hdr["dsyev_minK3"])]
        dh = max(abs(hd[i] - w[i]) for i in range(3))
        res[R] = dict(rows=rows[:6], nneg=nneg, dh=dh, N=N, n=n, Q=hdr["bg_Q"], C=hdr["bg_C"], nres=hdr["bg_newton_res"])
        lines.append("R=%d N=%d n=%d bg_Q=%s bg_C=%s bg_newton_res=%s | LDL^T count of K0-sI at s=(l6+l7)/2=%.6e: %d (expected 6) | "
                     "max|dsyev(script)-dsyev(exporter header)| over l1..l3 = %.2e" % (R, N, n, res[R]["Q"], res[R]["C"], res[R]["nres"], s, nneg, dh))
        for k, (lam, r, wU, wV, wW, cls) in enumerate(rows[:6]):
            lines.append("  R=%d k=%d lambda=% .12e resid=%.2e weights U=%.4f V=%.4f W=%.4f class=%s" % (R, k + 1, lam, r, wU, wV, wW, cls))
    # predictions (PREREG_STEP5.md section P)
    ver = []
    def chk(name, ok, detail, binding=True):
        ver.append((name, ok, binding)); lines.append("%s %s: %s  [%s]" % ("PASS" if ok else "FAIL", name, detail, "binding" if binding else "nonbinding"))
    for R in Rs:
        lam = [r[0] for r in res[R]["rows"]]
        neg = sum(1 for l in lam if l < -1e-6); zer = [i for i, l in enumerate(lam) if abs(l) <= 1e-9]; pos = sum(1 for l in lam if l > 1e-6)
        okz = len(zer) == 1 and res[R]["rows"][zer[0]][3] >= 0.99
        chk("P1 R=%d" % R, neg == 1 and okz and pos == 4, "neg=%d zero=%d (Vweight=%s) pos=%d" % (neg, len(zer), ",".join("%.6f" % res[R]["rows"][i][3] for i in zer), pos))
    l1 = {R: res[R]["rows"][0][0] for R in Rs}
    chk("P2", abs(l1[60] - l1[40]) <= 1e-8 and abs(l1[80] - l1[40]) <= 1e-8,
        "l1(40)=%.12e l1(60)=%.12e l1(80)=%.12e |d60|=%.2e |d80|=%.2e" % (l1[40], l1[60], l1[80], abs(l1[60] - l1[40]), abs(l1[80] - l1[40])))
    chk("P2-mono", l1[80] <= l1[60] + 1e-12 and l1[60] <= l1[40] + 1e-12, "monotone nonincreasing up to 1e-12", binding=False)
    W = {}
    for R in Rs:
        ws = [r[0] for r in res[R]["rows"] if r[5] == "W" and r[0] > 1e-6]
        W[R] = ws
        lines.append("R=%d positive W-dominated among lowest six: %s" % (R, ", ".join("%.9e" % v for v in ws)))
    if all(len(W[R]) >= 1 for R in Rs):
        ratio = W[40][0] / W[80][0]
        a = {R: R - math.pi / math.sqrt(W[R][0]) for R in Rs}
        chk("P3", 3.4 <= ratio <= 4.8, "lW1(40)/lW1(80)=%.5f" % ratio)
        chk("P3'", 0.97 * 0.003251 <= W[60][0] <= 1.03 * 0.003251 and 0.97 * 0.001750 <= W[80][0] <= 1.03 * 0.001750
            and 4.43 <= ratio <= 4.73 and all(3.9 <= a[R] <= 5.9 for R in (60, 80)),
            "lW1(60)=%.6e lW1(80)=%.6e a_eff(40,60,80)=%.4f,%.4f,%.4f" % (W[60][0], W[80][0], a[40], a[60], a[80]))
        nv = {R: W[R][0] * R * R / math.pi ** 2 for R in Rs}
        chk("P4", all(1.0 <= nv[R] <= 1.6 for R in Rs), "lW1*R^2/pi^2 = %.4f, %.4f, %.4f" % (nv[40], nv[60], nv[80]))
    else:
        chk("P3", False, "W-dominated positive eigenvalue missing among lowest six"); chk("P3'", False, "missing"); chk("P4", False, "missing")
    if all(len(W[R]) >= 2 for R in (60, 80)):
        q = {R: W[R][1] / W[R][0] for R in (60, 80)}
        chk("P5", all(3.0 <= q[R] <= 4.6 for R in q), "lW2/lW1 at 60,80 = %.4f, %.4f" % (q[60], q[80]))
    else:
        chk("P5", False, "second W-dominated mode not among lowest six at R=60 or 80")
    mr = max(r[1] for R in Rs for r in res[R]["rows"])
    chk("P6", mr <= 1e-9, "max residual over 18 eigenpairs = %.2e" % mr)
    # nonbinding: psi-channel bound states stable 60 -> 80
    for k in range(6):
        r60, r80 = res[60]["rows"][k], res[80]["rows"][k]
        if r60[5] in ("U", "V") and r60[0] > 1e-6:
            lines.append("INFO psi-dominated k=%d at R=60: %.9e (class %s); R=80 k=%d: %.9e (class %s)" % (k + 1, r60[0], r60[5], k + 1, r80[0], r80[5]))
    ok_b = all(o for (_, o, b) in ver if b)
    lines.append("Q4 overall (binding predictions): %s" % ("CONFIRMED" if ok_b else "PARTIAL"))
    with open(os.path.join(out, "results.csv"), "w") as fh: fh.write("\n".join(csv) + "\n")
    with open(os.path.join(out, "summary.txt"), "w") as fh: fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()

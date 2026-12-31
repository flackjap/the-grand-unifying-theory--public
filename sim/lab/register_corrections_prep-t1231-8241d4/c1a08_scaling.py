#!/usr/bin/env python3
"""Task t1231-8241d4: independent check of the C1A-08 bare-mass scalings (PREREG §4 + PREREG_ADDENDUM_2).

    python3 -I sim/lab/register_corrections_prep-t1231-8241d4/c1a08_scaling.py --root . > c1a08_check.txt

Model premise only: AUDIT.md §1 functional E = I_Q + I_grad_f + I_grad_sigma + I_int, deformed (AUDIT.md §3.1, sim/e7_radial.cpp:457)
to U = [(1-a)sigma^2 + a]|psi|^2, i.e. E = w^2 I_f2 + I_grad_f + I_grad_sigma + (1-a) I_int + a I_f2, radial equations
f'' + 2f'/r = ((1-a) sigma^2 + a - w^2) f,  sigma'' + 2 sigma'/r = 2 (1-a) f^2 sigma.
Pure standard library (sympy/numpy unavailable, addendum 2). Exit 0 iff every check passes.
"""
import argparse, csv, math, os, random, sys
from fractions import Fraction as Fr

ok_all = True


def report(name, ok, detail):
    global ok_all
    ok_all &= ok
    print("%-4s %s: %s" % ("PASS" if ok else "FAIL", name, detail))


# 1. exact map (polynomial identity testing in exact rational arithmetic)
def map_residuals(s, u, F0, F1, G0, G1, wh):
    a = 1 - s * s
    w2 = a + s * s * wh * wh
    r = u / s
    F2 = -2 * F1 / u + (G0 * G0 - wh * wh) * F0          # alpha_b = 0 equations at u = s r
    G2 = -2 * G1 / u + 2 * F0 * F0 * G0
    f, f1, f2 = F0, s * F1, s * s * F2                    # f(r) = F(s r)
    g, g1, g2 = G0, s * G1, s * s * G2
    res_f = (f2 + 2 * f1 / r) - (((1 - a) * g * g + a - w2) * f)
    res_g = (g2 + 2 * g1 / r) - (2 * (1 - a) * f * f * g)
    return res_f, res_g


rng = random.Random(20261231)
nz = 0
for _ in range(200):
    q = lambda: Fr(rng.randint(1, 997), rng.randint(1, 991))
    s = Fr(rng.randint(1, 999), 1000)
    rf, rg = map_residuals(s, q(), q(), q() - 1, q(), q() - 1, Fr(rng.randint(1, 999), 1000))
    nz += (rf != 0) + (rg != 0)
report("exact map f(r)=fhat(s r), sigma(r)=sigmahat(s r), w^2=a+(1-a)what^2", nz == 0,
       "200 exact rational points, %d nonzero residuals" % nz)
# control: the code-comment amplitude map (sigma_bar = sqrt(1-a) sigma, f_bar = sqrt(1-a) f, no length rescaling) must NOT pass
s = Fr(9, 10); a = 1 - s * s
F0, F1, G0, G1, wh, u = Fr(1, 3), Fr(-1, 5), Fr(7, 10), Fr(1, 9), Fr(3, 5), Fr(2)
w2 = a + s * s * wh * wh
F2 = -2 * F1 / u + (G0 * G0 - wh * wh) * F0
res_ctrl = (F2 + 2 * F1 / u) / s - (((1 - a) * (G0 / s) ** 2 + a - w2) * (F0 / s))
report("control: amplitude-only map without x->s x is rejected", res_ctrl != 0, "residual %s" % float(res_ctrl))

# 2. exponent algebra: s-exponent = -3 (volume) + 2*(gradient factors) + 2*(explicit (1-a) factors); (1-a) exponent = half
INTEGRALS = [  # name, gradient factors, explicit (1-a) factors, claim (exponent of (1-a))
    ("I_f2 = int f^2", 0, 0, Fr(-3, 2)),
    ("I_grad_f = int |grad f|^2", 1, 0, Fr(-1, 2)),
    ("I_grad_sigma = 1/2 int |grad sigma|^2", 1, 0, Fr(-1, 2)),
    ("raw I_int = J = int sigma^2 f^2", 0, 0, Fr(-3, 2)),
    ("raw J_1 = int sigma f^2", 0, 0, Fr(-3, 2)),
    ("coupled (1-a) I_int", 0, 1, Fr(-1, 2)),
    ("4 pi C = 2 (1-a) J_1 (Gauss)", 0, 1, Fr(-1, 2)),
]
EXP = {}
for name, ng, nc, claim in INTEGRALS:
    e = Fr(-3 + 2 * ng + 2 * nc, 2)
    EXP[name] = e
    report("exponent of (1-a) for " + name, e == claim, "derived %s, claimed %s" % (e, claim))
report("raw interaction exponent differs from the cell's (1-a)^(-1/2)", EXP["raw I_int = J = int sigma^2 f^2"] != Fr(-1, 2),
       "raw %s vs cell -1/2 (cell wording 'interaction integrals by (1-a)^(-1/2)' holds only for the coupled term)"
       % EXP["raw I_int = J = int sigma^2 f^2"])
# E and ratio, exact with symbols replaced by random rationals: E = Ehat/s + 2 a Ihat/s^3, 4 pi C = Ehat/s
ok_ratio = True
for _ in range(50):
    s = Fr(rng.randint(1, 999), 1000); a = 1 - s * s
    wh = Fr(rng.randint(1, 999), 1000)
    If, Igf, Igs, Ii = [Fr(rng.randint(1, 10 ** 6), 1000) for _ in range(4)]
    Ehat = wh * wh * If + Igf + Igs + Ii
    w2 = a + s * s * wh * wh
    E = w2 * If / s ** 3 + Igf / s + Igs / s + (1 - a) * Ii / s ** 3 + a * If / s ** 3
    ok_ratio &= (E == Ehat / s + 2 * a * If / s ** 3)
    ratio = (Ehat / s) / E  # 4 pi C / E with 4 pi Chat = Ehat at a = 0, sigma_inf = 1 (AUDIT.md §2)
    ok_ratio &= (ratio == 1 / (1 + 2 * a * If / ((1 - a) * Ehat)))
report("E = Ehat/s + 2a Ihat_f2/s^3 and M_g/M_i = 1/(1+2a Ihat_f2/((1-a) Ehat))", ok_ratio, "50 exact rational points")


# 3. quadrature on a smooth test profile pair (not a solution; scaling is kinematic)
def simpson(g, R, n=20000):
    h = R / n
    t = g(0.0) + g(R)
    for i in range(1, n):
        t += (4 if i % 2 else 2) * g(i * h)
    return t * h / 3


fh = lambda r: 0.8 * math.exp(-r * r / 2.0)
dfh = lambda r: -r * fh(r)
sh = lambda r: 1.0 - 0.5 * math.exp(-r * r / 8.0)
dsh = lambda r: 0.5 * r / 4.0 * math.exp(-r * r / 8.0)
R = 40.0
for a in (0.01, 0.3):
    s = math.sqrt(1 - a)
    defs = {
        "I_f2 = int f^2": (lambda r: fh(s * r) ** 2, lambda r: fh(r) ** 2),
        "I_grad_f = int |grad f|^2": (lambda r: (s * dfh(s * r)) ** 2, lambda r: dfh(r) ** 2),
        "I_grad_sigma = 1/2 int |grad sigma|^2": (lambda r: 0.5 * (s * dsh(s * r)) ** 2, lambda r: 0.5 * dsh(r) ** 2),
        "raw I_int = J = int sigma^2 f^2": (lambda r: sh(s * r) ** 2 * fh(s * r) ** 2, lambda r: sh(r) ** 2 * fh(r) ** 2),
        "raw J_1 = int sigma f^2": (lambda r: sh(s * r) * fh(s * r) ** 2, lambda r: sh(r) * fh(r) ** 2),
        "coupled (1-a) I_int": (lambda r: (1 - a) * sh(s * r) ** 2 * fh(s * r) ** 2, lambda r: sh(r) ** 2 * fh(r) ** 2),
        "4 pi C = 2 (1-a) J_1 (Gauss)": (lambda r: 2 * (1 - a) * sh(s * r) * fh(s * r) ** 2, lambda r: 2 * sh(r) * fh(r) ** 2),
    }
    for name, (g, gh) in defs.items():
        I = 4 * math.pi * simpson(lambda r: g(r) * r * r, R)
        Ih = 4 * math.pi * simpson(lambda r: gh(r) * r * r, R)
        e = math.log(I / Ih) / math.log(1 - a)
        report("quadrature a=%g %s" % (a, name), abs(e - float(EXP[name])) < 1e-6, "measured exponent %.9f" % e)

# 4. committed C1a data spot check
ap = argparse.ArgumentParser(); ap.add_argument("--root", default="."); A = ap.parse_args()
D = os.path.join(A.root, "data", "lab", "c1a_b1_xverify-t1229-41a940")
fam = [r for r in csv.DictReader(open(os.path.join(D, "radial_family.csv"))) if r["kind"] == "solution"]
dirc = list(csv.DictReader(open(os.path.join(D, "alpha_b_direct.csv"))))
for row in dirc:
    if row["h"] == "0":
        continue
    hc, hh = 1 / float(row["corrected"]) - 1, 1 / float(row["historical"]) - 1
    a_inf = 1 - hh / hc
    m = [r for r in fam if r["w"] == row["w_hat"] and r["h"] == row["h"] and r["R"] == row["R"]]
    IE = float(m[0]["I_over_E"])
    pc, ph = 1 / (1 + 2 * 0.01 * IE / 0.99), 1 / (1 + 2 * 0.01 * IE)
    report("committed data w=%s h=%s R=%s" % (row["w_hat"], row["h"], row["R"]),
           abs(pc - float(row["corrected"])) < 5e-11 and abs(ph - float(row["historical"])) < 5e-11 and abs(a_inf - 0.01) < 1e-8,
           "I_over_E=%s: recomputed corrected %.11f (file %s), historical %.11f (file %s); alpha_b inferred %.10f"
           % (m[0]["I_over_E"], pc, row["corrected"], ph, row["historical"], a_inf))
dc = [abs(float(r["delta_corrected"])) for r in dirc if r["R"] == "80" and r["h"] != "0"]
dh = [float(r["delta_historical"]) for r in dirc if r["R"] == "80"]
o1, o2 = math.log2(dc[0] / dc[1]), math.log2(dc[1] / dc[2])
report("direct solve converges to corrected formula (order ~2), not historical", 1.8 < o1 < 2.2 and 1.8 < o2 < 2.2 and
       abs(float([r for r in dirc if r["h"] == "0"][0]["delta_corrected"])) < 1e-8 and abs(dh[-1]) > 1e-4,
       "|direct-corrected| orders %.3f, %.3f; extrapolated delta_corrected %s; delta_historical(h->0) %s"
       % (o1, o2, [r for r in dirc if r["h"] == "0"][0]["delta_corrected"], dh[-1]))
print("C1A08_CHECK: %s" % ("ALL PASS" if ok_all else "FAIL"))
sys.exit(0 if ok_all else 1)

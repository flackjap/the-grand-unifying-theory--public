#!/usr/bin/env python3
"""C2 r2 revision 2 (review finding R1): exact control for the zero-space restriction of the energy-form count.

Scope (N3): finite real gyroscopic pencils with C = I only. Pure Python, exact integer arithmetic (no floats,
no sqrt(3) is ever evaluated). Says nothing about any continuum operator, nonlinear or orbital stability.

Example (from the review of t1227-f299fd r1, finding R1), meeting Theorem T's premises:
  K = diag(0,-1) (symmetric), G = [[0,-2],[2,0]] (skew), C = I, Phi = (1,0), ker K = span{Phi},
  X1 = (0,2) with K X1 = -G Phi, S = <Phi, Phi + G X1> = -3 (nonzero, negative).
BJK linearization (arXiv:1207.3764v1, (3.1)-(3.2)), with C = I: w = (u, lam u), L = diag(K, I),
J L = M = [[0, I], [-K, -G]].

Checks (PASS/FAIL each; exit 0 only if all pass):
  Z1 premises: K = K^T, G = -G^T, K Phi = 0, rank K = 1, K X1 = -G Phi.
  Z2 S = <Phi, Phi + G X1> = -3; BJK condition (i) <Phi, G Phi> = 0; BJK constraint (normalised compression)
     D = <e, (I - G K^{-1} G) e> = S / |Phi|^2 = -3, using K^{-1} G Phi = -X1 on ker(K)^perp.
  Z3 det P(lam) = lam^2 (lam^2 + 3) and det(lam I - M) = lam^2 (lam^2 + 3) as exact polynomial identities
     (agreement at 7 integer points, degree 4). Roots: 0 (algebraic multiplicity 2), +-i sqrt3 (simple);
     no root off the imaginary axis, so k_r = k_c = 0.
  Z4 generalized zero space of M: z0 = (Phi, 0), z1 = (X1, Phi), M z0 = 0, M z1 = z0, so E_0 = span{z0, z1}
     (dimension 2 = algebraic multiplicity).
  Z5 energy form L = diag(K, I) on E_0 has Gram [[0, 0], [0, -3]] => n^-(L|E_0) = 1 (the chain vector
     (X1, Phi) has energy -3).
  Z6 at the simple roots lam = +-i mu, mu^2 = 3, the energy of an eigenvector (v, lam v) is v^*(K + 3 I) v and
     K + 3 I = diag(3, 2) is positive definite => k_i^-(+-i sqrt3) = 0.
  Z7 the printed pencil form (3.8), -lam P'(lam), is the zero matrix at lam = 0 => contributes 0 at lam = 0.
  Z8 count: n(K) + n(C) - n(D) = 1 + 0 - 1 = 0. Energy-form sum over the nonzero imaginary roots: 0 (agrees).
     Energy-form sum including lam = 0: 1 (disagrees). So the zero root must be excluded from the energy-form
     sum; its inertia is carried by the constraint term n(D) = [S < 0].
"""
import sys

K = [[0, 0], [0, -1]]
G = [[0, -2], [2, 0]]
Id = [[1, 0], [0, 1]]
Phi = [1, 0]
X1 = [0, 2]


def mv(A, v):
    return [sum(A[i][k] * v[k] for k in range(len(v))) for i in range(len(A))]


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def det(A):
    n = len(A)
    if n == 1:
        return A[0][0]
    return sum(((-1) ** j) * A[0][j] * det([r[:j] + r[j + 1:] for r in A[1:]]) for j in range(n))


def T(A):
    return [list(r) for r in zip(*A)]


results = []


def check(name, ok, detail):
    results.append(bool(ok))
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', name, detail))


# Z1
negGPhi = [-x for x in mv(G, Phi)]
ok1 = (K == T(K) and G == [[-x for x in r] for r in T(G)] and mv(K, Phi) == [0, 0]
       and det(K) == 0 and any(x != 0 for r in K for x in r) and mv(K, X1) == negGPhi)
check('Z1', ok1, 'K=K^T, G=-G^T, K Phi=0, rank K=1, K X1=-G Phi=%s' % negGPhi)

# Z2
GX1 = mv(G, X1)
S = dot(Phi, [a + b for a, b in zip(Phi, GX1)])
cond_i = dot(Phi, mv(G, Phi))
KinvGPhi = [-x for x in X1]                     # K^{-1} G Phi on ker(K)^perp, since K(-X1) = G Phi
ok_kinv = mv(K, KinvGPhi) == mv(G, Phi) and dot(KinvGPhi, Phi) == 0
D_num = dot(Phi, Phi) - dot(Phi, mv(G, KinvGPhi))  # <Phi,(I - G K^{-1} G)Phi>; D = D_num / |Phi|^2
nPhi2 = dot(Phi, Phi)
check('Z2', S == -3 and cond_i == 0 and ok_kinv and D_num == S and nPhi2 == 1,
      'S=%d, <Phi,G Phi>=%d, D=%d/%d=S/|Phi|^2' % (S, cond_i, D_num, nPhi2))

# Z3
def P(l):
    return [[K[i][j] + l * G[i][j] + l * l * Id[i][j] for j in range(2)] for i in range(2)]


M = [[0, 0, 1, 0], [0, 0, 0, 1]] + [[-K[i][0], -K[i][1], -G[i][0], -G[i][1]] for i in range(2)]


def lamI_minus_M(l):
    return [[(l if r == c else 0) - M[r][c] for c in range(4)] for r in range(4)]


pts = [-3, -2, -1, 0, 1, 2, 3]
ok3 = all(det(P(t)) == t * t * (t * t + 3) for t in pts) and \
    all(det(lamI_minus_M(t)) == t * t * (t * t + 3) for t in pts)
check('Z3', ok3, 'det P(lam) = det(lam I - M) = lam^2 (lam^2+3) at 7 points (degree 4)')

# Z4
z0 = Phi + [0, 0]
z1 = X1 + Phi
ok4 = mv(M, z0) == [0, 0, 0, 0] and mv(M, z1) == z0
check('Z4', ok4, 'M z0 = 0, M z1 = z0 with z0=(Phi,0), z1=(X1,Phi); dim E_0 = 2 = alg. mult.')

# Z5
L = [[K[0][0], K[0][1], 0, 0], [K[1][0], K[1][1], 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
Gram = [[dot(a, mv(L, b)) for b in (z0, z1)] for a in (z0, z1)]
# 2x2 real symmetric Gram [[0,0],[0,-3]]: eigenvalues 0 and -3 => exactly one negative direction
n_E0 = 1 if Gram == [[0, 0], [0, -3]] else None
check('Z5', n_E0 == 1, 'Gram(L on E_0) = %s => n^-(L|E_0) = 1; energy of (X1,Phi) = %d' % (Gram, Gram[1][1]))

# Z6
K3 = [[K[i][j] + 3 * Id[i][j] for j in range(2)] for i in range(2)]
ok6 = K3[0][1] == 0 and K3[1][0] == 0 and K3[0][0] > 0 and K3[1][1] > 0
check('Z6', ok6, 'K + 3I = %s positive definite => energy > 0 at +-i sqrt3, k_i^- = 0 there' % K3)

# Z7: -lam P'(lam) at lam = 0
Z7 = [[-0 * (G[i][j] + 2 * 0 * Id[i][j]) for j in range(2)] for i in range(2)]
check('Z7', Z7 == [[0, 0], [0, 0]], "-lam P'(lam) at lam = 0 is the zero matrix => contributes 0")

# Z8
nK = 1                      # eigenvalues of K = diag(0,-1): 0, -1
nC = 0
nD = 1 if D_num < 0 else 0
rhs = nK + nC - nD
k_r = k_c = 0               # Z3: every root is on the imaginary axis
lhs_nonzero = k_r + k_c + 0  # Z6: both nonzero imaginary roots have positive energy
lhs_with_zero = lhs_nonzero + n_E0
check('Z8', rhs == 0 and lhs_nonzero == rhs and lhs_with_zero == 1 and lhs_with_zero != rhs,
      'n(K)+n(C)-n(D) = %d; energy-form sum over nonzero imaginary roots = %d (agrees); '
      'including lam = 0 = %d (disagrees)' % (rhs, lhs_nonzero, lhs_with_zero))

print('RESULT: %s (%d/%d checks)' % ('PASS' if all(results) else 'FAIL', sum(results), len(results)))
sys.exit(0 if all(results) else 1)

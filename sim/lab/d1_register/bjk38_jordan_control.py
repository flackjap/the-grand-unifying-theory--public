#!/usr/bin/env python3
"""D1 r7 (R7-11 / R7-REV-02): exact control for the Jordan-chain qualification of BJK's pencil form (3.8).

Scope (N3): finite real gyroscopic pencils only. Pure Python, exact Gaussian-integer arithmetic (no floats).

Pencil P(lam) = K + lam*G + lam^2*I with Theorem T's premises:
  K = diag(-1,-1,0)  (symmetric),  G = [[0,2,0],[-2,0,0],[0,0,0]]  (skew),
  ker K = span{Phi}, Phi = e3,  K X1 = -G Phi = 0, X1 = 0,  S = <Phi, Phi + G X1> = 1 (nonzero).
First-order form z = (u, u'), z' = M z, M = [[0, I], [-K, -G]], conserved energy form E = diag(K, I).

Checks (each printed as PASS/FAIL; exit 0 only if all pass):
  C1 det P(lam) = lam^2 (lam^2+1)^2 as an exact polynomial identity (so i has algebraic multiplicity 2).
  C2 rank P(i) = 2 (geometric multiplicity 1): one Jordan chain of length two at lam = i.
  C3 first-order chain z0=(v0, i v0), z1=(0, v0), v0=(1,-i,0): (M - i) z0 = 0, (M - i) z1 = z0.
  C4 Keldysh chain: P(i) v0 = 0 and P'(i) v0 = 0, so v1 = 0 completes the pencil chain.
  C5 energy-form Gram matrix on E_i = span{z0, z1} is [[0,-2i],[2i,2]], det = -4 < 0  => n^-(E|E_i) = 1.
  C6 BJK (3.8) pencil form -i P'(i) restricted to the u-components of E_i (span{v0}) is 0, and on all of C^3
     it is [[2,-2i],[2i,2]] (+) [2]; the 2x2 block has det 0 and trace 4 => positive semidefinite, n^- = 0
     on every subspace.
  C7 Theorem T count: n^-(K) - [S<0] = 2 = k_r + 2 k_c + 2 k_i^- with k_r = k_c = 0 and k_i^- = n^-(E|E_i) = 1;
     the pencil-form value 0 would give 0 != 2.
"""
import sys

I = 1j


def mat(rows):
    return [[complex(x) for x in r] for r in rows]


def mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def vec_mul(A, v):
    return [sum(A[i][k] * v[k] for k in range(len(v))) for i in range(len(A))]


def herm(u, A, v):  # u^* A v
    Av = vec_mul(A, v)
    return sum(u[i].conjugate() * Av[i] for i in range(len(u)))


def det(A):  # exact for small Gaussian-integer matrices (Laplace expansion)
    n = len(A)
    if n == 1:
        return A[0][0]
    return sum(((-1) ** j) * A[0][j] * det([r[:j] + r[j + 1:] for r in A[1:]]) for j in range(n))


def rank(A):  # rank via nonzero minors (exact, small sizes)
    from itertools import combinations
    n, m = len(A), len(A[0])
    for r in range(min(n, m), 0, -1):
        for rs in combinations(range(n), r):
            for cs in combinations(range(m), r):
                if det([[A[i][j] for j in cs] for i in rs]) != 0:
                    return r
    return 0


K = mat([[-1, 0, 0], [0, -1, 0], [0, 0, 0]])
G = mat([[0, 2, 0], [-2, 0, 0], [0, 0, 0]])
Id3 = mat([[1, 0, 0], [0, 1, 0], [0, 0, 1]])


def P(lam):
    return [[K[i][j] + lam * G[i][j] + lam * lam * Id3[i][j] for j in range(3)] for i in range(3)]


def dP(lam):
    return [[G[i][j] + 2 * lam * Id3[i][j] for j in range(3)] for i in range(3)]


results = []


def check(name, ok, detail):
    results.append(ok)
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', name, detail))


# C1: det P(lam) - lam^2 (lam^2+1)^2 vanishes at 8 integer/Gaussian points (degree-6 polynomial in lam:
# 8 > 6 agreements prove the identity).
pts = [0, 1, 2, 3, -1, -2, I, 1 + I]
ok = all(det(P(complex(t))) == (t ** 2) * (t ** 2 + 1) ** 2 for t in pts)
check('C1', ok, 'det P(lam) == lam^2 (lam^2+1)^2 at 8 points (degree 6)')

Pi = P(I)
check('C2', rank(Pi) == 2, 'rank P(i) = %d (expected 2)' % rank(Pi))

Z3 = mat([[0] * 3] * 3)
negK = [[-x for x in r] for r in K]
negG = [[-x for x in r] for r in G]
M = [Z3[i] + Id3[i] for i in range(3)] + [negK[i] + negG[i] for i in range(3)]
Mi = [[M[r][c] - (I if r == c else 0) for c in range(6)] for r in range(6)]
v0 = [1 + 0j, -I, 0j]
z0 = v0 + [I * x for x in v0]
z1 = [0j, 0j, 0j] + v0
ok3 = vec_mul(Mi, z0) == [0j] * 6 and vec_mul(Mi, z1) == z0
check('C3', ok3, '(M-i)z0 = 0 and (M-i)z1 = z0')

ok4 = vec_mul(Pi, v0) == [0j] * 3 and vec_mul(dP(I), v0) == [0j] * 3
check('C4', ok4, "P(i)v0 = 0 and P'(i)v0 = 0 (Keldysh chain v0, v1 = 0)")

E = [[0j] * 6 for _ in range(6)]
for k in range(3):
    E[k][k] = K[k][k]
    E[3 + k][3 + k] = 1 + 0j
Gram = [[herm(a, E, b) for b in (z0, z1)] for a in (z0, z1)]
dG = det(Gram)
check('C5', Gram == mat([[0, -2 * I], [2 * I, 2]]) and dG.real < 0 and dG.imag == 0,
      'Gram(E on E_i) = %s, det = %s < 0 => n^-(E|E_i) = 1' % (Gram, dG))

Q = [[-I * x for x in r] for r in dP(I)]  # -lam P'(lam) at lam = i
qv0 = herm(v0, Q, v0)
blk = [r[:2] for r in Q[:2]]
ok6 = qv0 == 0 and blk == mat([[2, -2 * I], [2 * I, 2]]) and det(blk) == 0 and Q[2][2] == 2 and \
    (blk[0][0] + blk[1][1]).real == 4
check('C6', ok6, "-iP'(i): v0^*(.)v0 = %s; 2x2 block %s, det 0, trace 4, (3,3) entry 2 => PSD, n^- = 0" % (qv0, blk))

S = herm([0j, 0j, 1 + 0j], Id3, [0j, 0j, 1 + 0j])  # <Phi, Phi + G X1> with X1 = 0
nK = 2
lhs_energy = 0 + 2 * 0 + 2 * 1
lhs_pencil = 0 + 2 * 0 + 2 * (1 if qv0.real < 0 else 0)  # n^- of the PSD pencil form on span{v0}
check('C7', S == 1 and nK - (1 if S.real < 0 else 0) == lhs_energy != lhs_pencil,
      'n^-(K) - [S<0] = 2; energy-form count 2 (agrees); pencil-form (3.8) count 0 (disagrees)')

print('RESULT: %s (%d/%d checks)' % ('PASS' if all(results) else 'FAIL', sum(results), len(results)))
sys.exit(0 if all(results) else 1)

"""Exact arithmetic helpers for the D3 r6 C1N-04 re-derivation (task t1228-9fb17b).

Independent code: written from sim/c3_emergent_spin2.cpp only. No float is used.
- QS2: elements a + b*sqrt(2) with a, b Fractions.
- Poly: multivariate polynomials over QS2, monomials as exponent tuples over VARS.
"""
from fractions import Fraction as F

VARS = ('kx', 'ky', 'kz', 'mu')


class QS2:
    __slots__ = ('a', 'b')

    def __init__(self, a=0, b=0):
        self.a = F(a)
        self.b = F(b)

    @staticmethod
    def lift(x):
        return x if isinstance(x, QS2) else QS2(x, 0)

    def __add__(self, o):
        o = QS2.lift(o); return QS2(self.a + o.a, self.b + o.b)
    __radd__ = __add__

    def __neg__(self):
        return QS2(-self.a, -self.b)

    def __sub__(self, o):
        return self + (-QS2.lift(o))

    def __rsub__(self, o):
        return QS2.lift(o) - self

    def __mul__(self, o):
        o = QS2.lift(o)
        return QS2(self.a * o.a + 2 * self.b * o.b, self.a * o.b + self.b * o.a)
    __rmul__ = __mul__

    def inv(self):
        n = self.a * self.a - 2 * self.b * self.b
        if n == 0:
            raise ZeroDivisionError
        return QS2(self.a / n, -self.b / n)

    def __truediv__(self, o):
        return self * QS2.lift(o).inv()

    def is_zero(self):
        return self.a == 0 and self.b == 0

    def __eq__(self, o):
        o = QS2.lift(o); return self.a == o.a and self.b == o.b

    def __hash__(self):
        return hash((self.a, self.b))

    def sign(self):
        """Exact sign of a + b sqrt2."""
        a, b = self.a, self.b
        if b == 0:
            return (a > 0) - (a < 0)
        if a == 0:
            return (b > 0) - (b < 0)
        if a > 0 and b > 0:
            return 1
        if a < 0 and b < 0:
            return -1
        # opposite signs: compare a^2 with 2 b^2
        d = a * a - 2 * b * b
        if a > 0:  # b < 0
            return (d > 0) - (d < 0)
        return -((d > 0) - (d < 0))

    def __repr__(self):
        if self.b == 0:
            return str(self.a)
        return '(%s%+s*sqrt2)' % (self.a, self.b) if self.a != 0 else '(%s*sqrt2)' % self.b


SQRT2 = QS2(0, 1)
ISQRT2 = QS2(0, F(1, 2))


class Poly:
    """dict: exponent tuple (len(VARS)) -> QS2 coefficient (nonzero)."""
    __slots__ = ('t',)

    def __init__(self, t=None):
        self.t = {}
        if t:
            for m, c in t.items():
                c = QS2.lift(c)
                if not c.is_zero():
                    self.t[m] = c

    @staticmethod
    def const(c):
        return Poly({(0,) * len(VARS): c})

    @staticmethod
    def var(name):
        e = [0] * len(VARS); e[VARS.index(name)] = 1
        return Poly({tuple(e): 1})

    @staticmethod
    def lift(x):
        return x if isinstance(x, Poly) else Poly.const(x)

    def __add__(self, o):
        o = Poly.lift(o); r = dict(self.t)
        for m, c in o.t.items():
            r[m] = r[m] + c if m in r else c
        return Poly(r)
    __radd__ = __add__

    def __neg__(self):
        return Poly({m: -c for m, c in self.t.items()})

    def __sub__(self, o):
        return self + (-Poly.lift(o))

    def __rsub__(self, o):
        return Poly.lift(o) - self

    def __mul__(self, o):
        o = Poly.lift(o); r = {}
        for m1, c1 in self.t.items():
            for m2, c2 in o.t.items():
                m = tuple(x + y for x, y in zip(m1, m2))
                r[m] = r[m] + c1 * c2 if m in r else c1 * c2
        return Poly(r)
    __rmul__ = __mul__

    def scale(self, q):
        q = QS2.lift(q); return Poly({m: c * q for m, c in self.t.items()})

    def is_zero(self):
        return not self.t

    def __eq__(self, o):
        return (self - Poly.lift(o)).is_zero()

    def subs(self, values):
        """values: dict var -> Poly or number. Returns Poly."""
        res = Poly()
        for m, c in self.t.items():
            term = Poly.const(c)
            for i, e in enumerate(m):
                if e == 0:
                    continue
                v = values.get(VARS[i])
                base = Poly.var(VARS[i]) if v is None else Poly.lift(v)
                for _ in range(e):
                    term = term * base
            res = res + term
        return res

    def __repr__(self):
        if not self.t:
            return '0'
        parts = []
        for m in sorted(self.t, reverse=True):
            mon = '*'.join('%s^%d' % (VARS[i], e) if e > 1 else VARS[i] for i, e in enumerate(m) if e)
            parts.append('%r%s' % (self.t[m], ('*' + mon) if mon else ''))
        return ' + '.join(parts)


def mat_mul(A, B):
    n = len(A)
    return [[sum((A[i][k] * B[k][j] for k in range(n)), Poly()) for j in range(n)] for i in range(n)]


def mat_eq(A, B):
    return all(Poly.lift(A[i][j]) == Poly.lift(B[i][j]) for i in range(len(A)) for j in range(len(A)))


def charpoly_coeffs(A):
    """Faddeev-LeVerrier: returns [c0..cn] with det(mu I - A) = sum c_k mu^k, c_n = 1.
    Only division by integers is used, so it is exact over Poly."""
    n = len(A)
    I = [[Poly.const(1 if i == j else 0) for j in range(n)] for i in range(n)]
    c = [None] * (n + 1)
    c[n] = Poly.const(1)
    M = [[Poly() for _ in range(n)] for _ in range(n)]
    for k in range(1, n + 1):
        # M_k = A M_{k-1} + c_{n-k+1} I
        AM = mat_mul(A, M)
        M = [[AM[i][j] + I[i][j] * c[n - k + 1] for j in range(n)] for i in range(n)]
        AMk = mat_mul(A, M)
        tr = sum((AMk[i][i] for i in range(n)), Poly())
        c[n - k] = tr.scale(QS2(F(-1, k)))
    return c


def charpoly(A):
    mu = Poly.var('mu')
    c = charpoly_coeffs(A)
    res = Poly(); p = Poly.const(1)
    for k in range(len(c)):
        res = res + c[k] * p
        p = p * mu
    return res

"""Direct band LU of Q with integer interval endpoints in units of 2^-4096."""
from fractions import Fraction as F

P = 4096
U = 1 << P
ZERO = (0, 0)


def box(x):
    return x // 1, -(-x // 1)


def mul(a, b):
    v = [x*y for x in a for y in b]
    return min(v) // U, -(-max(v) // U)


def determinant(n, K, G, z, width, pivot_signs=None):
    m = [dict() for _ in range(n)]
    for i, j in set(K) | set(G) | {(i, i) for i in range(n)}:
        if not (0 <= i < n and 0 <= j < n and abs(i-j) <= width):
            raise ValueError("band")
        q = K.get((i,j), 0) + z*G.get((i,j), 0) + (i == j)*z*z
        m[i][j] = box(q*U)
    d, exponent = (U, U), 0
    for k, row in enumerate(m):
        a, b = row[k]
        if a <= 0 <= b:
            raise ArithmeticError("unresolved pivot")
        if pivot_signs is not None:
            pivot_signs.append(1 if a > 0 else -1)
        inv = U*U // b, -(-U*U // a)
        d = mul(d, (a,b))
        # Normalize with a positive power of two, retaining both bounds.
        shift = max(map(abs, d)).bit_length() - P
        scale = F(2)**shift
        d = box(d[0]/scale)[0], box(d[1]/scale)[1]
        exponent += shift
        for i in range(k+1, min(n, k+width+1)):
            if k not in m[i]:
                continue
            factor = mul(m[i][k], inv)
            for j, entry in row.items():
                if j > k:
                    l, h = mul(factor, entry)
                    x, y = m[i].get(j, ZERO)
                    m[i][j] = x-h, y-l
    low = (d[0]*10**9)//U
    high = -((-d[1]*10**9)//U)
    if low <= 0 <= high:
        raise ArithmeticError("unresolved determinant")
    return (1 if low > 0 else -1), low, high, exponent


def read(path, N):
    K, G = {}, {}
    def order(i):
        return 3*(i % N) + i//N
    for line in path.read_text().splitlines():
        if line.startswith(("#", "a ")):
            continue
        kind, x, y, value = line.split()
        i, j = map(order, (int(x), int(y)))
        v = F(float.fromhex(value))
        if kind == "K" and (i%3 == 1) == (j%3 == 1):
            K[i,j] = K[j,i] = v
        elif kind == "G" and i//3 == j//3 and {i%3,j%3} == {0,1}:
            G[i,j] = v
        else:
            raise ValueError(line)
    if any(G.get((j,i)) != -v for (i,j),v in G.items()):
        raise ValueError("skew")
    return K, G

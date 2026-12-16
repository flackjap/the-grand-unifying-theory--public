from sign import F, determinant

# Instead use K=(-3,1,4), G12=2: (z^2-1)(z^2+3)(z^2+4).
K = {(0,0):-3, (1,1):1, (2,2):4}
G = {(0,1):2, (1,0):-2}
for z, expected in [(F(-3,2),1), (F(-1,2),-1), (F(1,2),-1), (F(3,2),1)]:
    s, l, h, e = determinant(3,K,G,z,1)
    true = (z*z-1)*(z*z+3)*(z*z+4)
    if s != expected or not l <= true*10**9/F(2)**e <= h:
        raise ArithmeticError("control")
    # Dropping the odd parity correction returns det(JQ)'s sign.
    wrong = determinant(3,{**K,(1,1):-1-2*z*z},
                        {(0,1):2,(1,0):2},z,1)[0]
    if wrong == expected:
        raise ArithmeticError("insensitive control")
    print(z, s, "wrong", wrong)


# Independent cofactor expansion along successive rows.
from functools import lru_cache
from random import Random


def expansion(matrix):
    @lru_cache(None)
    def minor(cols):
        if not cols:
            return F(1)
        row = matrix[len(matrix)-len(cols)]
        return sum((-1)**j * row[c] * minor(cols[:j]+cols[j+1:])
                   for j,c in enumerate(cols) if row[c])
    return minor(tuple(range(len(matrix))))


rng = Random(314159)
for trial in range(12):
    n = 9
    z = F(trial+1, 13)
    K, G = {}, {}
    for i in range(n):
        K[i,i] = -20 if i == 0 and trial % 2 else 20
        if i % 3 == 0:
            G[i,i+1] = rng.randint(1,3)
            G[i+1,i] = -G[i,i+1]
        for j in range(i+1, min(n,i+7)):
            if (i%3 == 1) == (j%3 == 1):
                K[i,j] = K[j,i] = rng.choice([-2,-1,1,2])
    matrix = [[K.get((i,j),0)+z*G.get((i,j),0)+(i==j)*z*z
               for j in range(n)] for i in range(n)]
    true = expansion(matrix)
    s,l,h,e = determinant(n,K,G,z,6)
    if s*true <= 0 or not l <= true*10**9/F(2)**e <= h:
        raise ArithmeticError("multi-site determinant")
    pivots = []
    determinant(n,K,G,F(0),6,pivots)
    if pivots.count(-1) != trial % 2:
        raise ArithmeticError("pivot signs")
print("12 multi-site enclosures and pivot patterns passed")

"""Vérifie les calculs de frontend/content/en/algebraic-structures.md (version anglaise de
backend/courses/notes/sup/structures-algebriques.md)."""

from itertools import permutations
from math import gcd

from sympy import I, Matrix, binomial, exp, expand, pi, simplify, symbols

# (N, +) : 1 n'a pas d'opposé dans N (x + 1 = 0 n'a pas de solution x >= 0 ; on teste un
# segment, x + 1 >= 1 > 0 de toute façon).
assert all(x + 1 != 0 for x in range(10**4))
# (N, +) est un monoïde : 0 est neutre, l'addition est associative (sur un échantillon).
assert all(x + 0 == x == 0 + x for x in range(100))
assert all((a + b) + c == a + (b + c) for a in range(20) for b in range(20) for c in range(20))

# (Z, ×) n'est pas un groupe : 2k = 1 n'a pas de solution entière (2k est pair).
assert all(2 * k != 1 for k in range(-10**4, 10**4))
# Les inversibles de (Z, ×) sont -1 et 1 : ab = 1 avec a, b entiers impose |a| = |b| = 1.
units = {a for a in range(-50, 51) for b in range(-50, 51) if a * b == 1}
assert units == {-1, 1}

# La soustraction n'est pas associative : (1 - 1) - 1 = -1, 1 - (1 - 1) = 1.
assert (1 - 1) - 1 == -1 and 1 - (1 - 1) == 1

# Le groupe des bijections d'un ensemble à 3 éléments n'est pas abélien.
def compose(p, q):
    return tuple(p[q[i]] for i in range(len(q)))


S3 = list(permutations(range(3)))
assert any(compose(p, q) != compose(q, p) for p in S3 for q in S3)
# À deux éléments, il l'est.
S2 = list(permutations(range(2)))
assert all(compose(p, q) == compose(q, p) for p in S2 for q in S2)

# exp : (R, +) -> (R+*, ×) est un morphisme ; θ -> e^{iθ} a pour noyau 2πZ.
a, b = symbols("a b", real=True)
assert simplify(exp(a + b) - exp(a) * exp(b)) == 0
assert all(simplify(exp(I * 2 * pi * k) - 1) == 0 for k in range(-5, 6))
assert simplify(exp(I * pi) - 1) != 0  # π n'est pas dans le noyau.

# Binôme et factorisation de a^n - b^n pour des éléments qui commutent.
x, y = symbols("x y")
for n in range(0, 9):
    assert expand((x + y) ** n - sum(binomial(n, k) * x**k * y ** (n - k) for k in range(n + 1))) == 0
for n in range(1, 9):
    assert expand(x**n - y**n - (x - y) * sum(x**k * y ** (n - 1 - k) for k in range(n))) == 0

# Dans M_2(R), qui n'est pas commutatif : (A + B)^2 ≠ A^2 + 2AB + B^2, et il y a des diviseurs de zéro.
A = Matrix([[0, 1], [0, 0]])
B = Matrix([[0, 0], [1, 0]])
assert A * B != B * A
assert (A + B) ** 2 != A**2 + 2 * A * B + B**2
assert A * A == Matrix.zeros(2, 2) and A != Matrix.zeros(2, 2)

# Z/nZ (n >= 2) est un corps exactement quand n est premier : tout résidu non nul inversible.
def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, int(n**0.5) + 1))


for n in range(2, 200):
    field = all(gcd(r, n) == 1 for r in range(1, n))
    assert field == is_prime(n)
    # L'inverse existe bien quand le pgcd vaut 1.
    for r in range(1, n):
        if gcd(r, n) == 1:
            assert any(r * s % n == 1 for s in range(1, n))

print("structures-algebriques : tout est vérifié.")

"""Vérifie les calculs de backend/courses/notes/demonstrations/theoreme-de-wilson.md."""

from math import factorial

from sympy import GF, Poly, isprime, symbols

# Exemple : 6! = 720 et 721 = 7 × 103.
assert factorial(6) == 720 and 721 == 7 * 103

# (n - 1)! ≡ -1 [n] si et seulement si n est premier ; pour n > 4 composé, (n - 1)! ≡ 0 [n].
for n in range(2, 600):
    r = factorial(n - 1) % n
    assert (r == n - 1) == isprime(n)
    if n > 4 and not isprime(n):
        assert r == 0
assert factorial(3) % 4 == 2

# Appariement : dans {2, …, p - 2}, aucun élément n'est son propre inverse modulo p.
for p in (q for q in range(5, 200) if isprime(q)):
    assert all(a * a % p != 1 for a in range(2, p - 1))
    assert {a for a in range(1, p) if a * a % p == 1} == {1, p - 1}

# Avec les polynômes : X^{p-1} - 1 = Π (X - a) dans (ℤ/pℤ)[X].
X = symbols("X")
for p in (3, 5, 7, 11, 13, 17):
    product = Poly(1, X, domain=GF(p))
    for a in range(1, p):
        product *= Poly(X - a, X, domain=GF(p))
    assert product == Poly(X ** (p - 1) - 1, X, domain=GF(p))

print("Wilson : 6! + 1 = 7 × 103, critère pour n < 600, composés, appariement, X^(p-1) - 1.")

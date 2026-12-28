"""Vérifie les calculs de backend/courses/notes/articles/critere-d-eisenstein.md."""

from itertools import product
from math import comb, factorial

from sympy import Poly, Rational, binomial, div, expand, factor_list, factorint, primerange, symbols

X, Y, s, a = symbols("X Y s a")


def coeffs(expr):
    """Coefficients entiers, du terme constant au coefficient dominant."""
    return [int(c) for c in reversed(Poly(expr, X).all_coeffs())]


def failed(c, p):
    """Les hypothèses 1, 2, 3 que (c, p) ne vérifie pas (p non supposé premier)."""
    bad = set()
    if c[-1] % p == 0:
        bad.add(1)
    if any(x % p for x in c[:-1]):
        bad.add(2)
    if c[0] % p**2 == 0:
        bad.add(3)
    return bad


def irreducible(expr):
    return Poly(expr, X, domain="QQ").is_irreducible


# Le théorème, sur tous les petits cas : degrés 1 à 4, p = 2 et 3, coefficients bornés.
for p, bound in ((2, 4), (3, 6)):
    for n in (1, 2, 3, 4):
        low = [x for x in range(-bound, bound + 1) if x % p == 0]
        for c0, *mid in product([x for x in low if x % p**2], *([low] * (n - 1))):
            assert irreducible(sum(x * X**k for k, x in enumerate([c0, *mid, 1])))

# Exemples directs.
assert not failed(coeffs(X**5 - 6 * X + 3), 3) and irreducible(X**5 - 6 * X + 3)
A = X**4 - 10 * X**2 + 5 * X + 15
assert not failed(coeffs(A), 5) and irreducible(A) and failed(coeffs(A), 3) == {2}
B = X**3 / 3 - Rational(5, 2) * X + Rational(5, 6)
assert expand(6 * B) == 2 * X**3 - 15 * X + 5
assert not failed(coeffs(6 * B), 5) and irreducible(B)
for n in range(1, 9):
    assert not failed(coeffs(X**n - 12), 3) and irreducible(X**n - 12)
    assert 3 in failed(coeffs(X**n - 12), 2)
    for p in (2, 3, 5):
        assert not failed(coeffs(X**n - p), p) and irreducible(X**n - p)

# Renversement des coefficients.
R = 2 * X**3 + 4 * X + 1
assert expand(X**3 * R.subs(X, 1 / X)) == X**3 + 4 * X**2 + 2
assert not failed(coeffs(X**3 + 4 * X**2 + 2), 2) and irreducible(R)

# Polynômes cyclotomiques d'indice premier, et l'indice 4.
for p in primerange(2, 30):
    shifted = expand(sum((X + 1) ** k for k in range(p)))
    assert shifted == sum(binomial(p, k) * X ** (k - 1) for k in range(1, p + 1))
    assert not failed(coeffs(shifted), p)
    assert irreducible(sum(X**k for k in range(p)))
    assert all(k * comb(p, k) == p * comb(p - 1, k - 1) for k in range(1, p))
assert expand((X + 1) * (X**2 + 1)) == X**3 + X**2 + X + 1

# X⁴ + 1 : irréductible sur Q, réductible modulo tout nombre premier.
assert expand((X + 1) ** 4 + 1) == X**4 + 4 * X**3 + 6 * X**2 + 4 * X + 2
assert not failed(coeffs((X + 1) ** 4 + 1), 2) and irreducible(X**4 + 1)
assert all(c % 2 == 0 for c in coeffs((X + 1) ** 4 - X**4 - 1 + 2))
assert expand((X**2 - s) * (X**2 + s)) == X**4 - s**2  # s² = -1
assert expand((X**2 + s * X + 1) * (X**2 - s * X + 1)) == expand(X**4 + (2 - s**2) * X**2 + 1)
assert expand((X**2 + s * X - 1) * (X**2 - s * X - 1)) == expand(X**4 - (2 + s**2) * X**2 + 1)
for ell in primerange(3, 300):
    squares = {x * x % ell for x in range(1, ell)}
    assert 2 * len(squares) == ell - 1
    assert squares & {ell - 1, 2 % ell, -2 % ell}

# Exponentielle tronquée.
for p in primerange(2, 20):
    c = [factorial(p) // factorial(k) for k in range(p + 1)]
    assert not failed(c, p) and factorint(factorial(p))[p] == 1
    assert irreducible(sum(x * X**k for k, x in enumerate(c)))

# Pièges : une seule hypothèse manque à chaque fois, et le polynôme est réductible.
assert failed(coeffs(X**2 - 4), 2) == {3} and expand((X - 2) * (X + 2)) == X**2 - 4
assert failed(coeffs(X**2 + X - 2), 2) == {2} and expand((X - 1) * (X + 2)) == X**2 + X - 2
assert failed(coeffs(2 * X**2 - 2), 2) == {1} and expand(2 * (X - 1) * (X + 1)) == 2 * X**2 - 2
assert failed(coeffs(X**2 - 4), 4) == set()
assert expand((X + a) ** 2 + 4) == expand(X**2 + 2 * a * X + a**2 + 4) and irreducible(X**2 + 4)
for shift in range(-40, 41):
    c = [shift**2 + 4, 2 * shift, 1]
    assert all(failed(c, p) for p in factorint(c[0]))
assert not failed(coeffs(3 * X**2 - 6), 2) and factor_list(3 * X**2 - 6) == (3, [(X**2 - 2, 1)])
assert expand((X**2 + 2 * X + 2) * (X**2 - 2 * X + 2)) == X**4 + 4
assert not Poly(X**4 + 4, X).real_roots()

# Deux variables : X divise -X³ + X, X² ne le divise pas ; irréductible sur Q et sur de petits corps.
assert div(-(X**3) + X, X, X)[1] == 0 and div(-(X**3) + X, X**2, X)[1] == X
assert len(factor_list(Y**2 - X**3 + X)[1]) == 1

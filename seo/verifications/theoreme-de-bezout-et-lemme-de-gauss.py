"""Vérifie les calculs de backend/courses/notes/demonstrations/theoreme-de-bezout-et-lemme-de-gauss.md."""

from math import gcd

from sympy import gcdex, symbols


def igcdex(a, b):
    """Algorithme d'Euclide étendu : (u, v, d) avec a u + b v = d = pgcd(a, b) ≥ 0."""
    u0, v0, u1, v1 = 1, 0, 0, 1
    while b:
        q, (a, b) = a // b, (b, a % b)
        u0, u1, v0, v1 = u1, u0 - q * u1, v1, v0 - q * v1
    return (u0, v0, a) if a >= 0 else (-u0, -v0, -a)


# Identité de Bézout et caractérisation des entiers premiers entre eux.
for a in range(-30, 31):
    for b in range(-30, 31):
        if a == 0 and b == 0:
            continue
        u, v, d = igcdex(a, b)
        assert a * u + b * v == d == gcd(a, b)
        # Le plus petit élément > 0 de aℤ + bℤ est le pgcd.
        H = {a * s + b * t for s in range(-40, 41) for t in range(-40, 41)}
        assert min(h for h in H if h > 0) == d

# Lemme de Gauss.
for a in range(1, 40):
    for b in range(1, 40):
        if gcd(a, b) == 1:
            for c in range(1, 60):
                if (b * c) % a == 0:
                    assert c % a == 0

# Exemple : 12 = 3 × 84 - 2 × 120.
assert 120 == 84 + 36 and 84 == 2 * 36 + 12 and 36 == 3 * 12
assert 84 - 2 * 36 == 84 - 2 * (120 - 84) == 3 * 84 - 2 * 120 == 12 == gcd(120, 84)
# Toutes les solutions : (u + k b/d, v - k a/d).
for k in range(-5, 6):
    assert 120 * (-2 + k * 84 // 12) + 84 * (3 - k * 120 // 12) == 12

# Conséquences : a, b premiers entre eux divisant n ⇒ ab | n ; ax + by = c résoluble ⟺ pgcd | c.
for n in range(1, 400):
    for a, b in ((4, 9), (5, 7), (8, 15)):
        if n % a == 0 and n % b == 0:
            assert n % (a * b) == 0
for c in range(-30, 31):
    solvable = any(6 * x + 10 * y == c for x in range(-30, 31) for y in range(-30, 31))
    assert solvable == (c % 2 == 0)

# Dans 𝕂[X] : deux polynômes premiers entre eux vérifient AU + BV = 1.
X = symbols("X")
U, V, g = gcdex(X**2 + 1, X**3 - X, X)
assert g == 1 and ((X**2 + 1) * U + (X**3 - X) * V).expand() == 1

print("Bézout : identité et pgcd minimal, Gauss, 12 = 3 × 84 - 2 × 120, ax + by = c, 𝕂[X].")

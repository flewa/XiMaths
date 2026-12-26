"""Vérifie les calculs de backend/courses/notes/demonstrations/formule-du-binome-de-newton.md."""

from sympy import Matrix, Rational, binomial, eye, expand, ff, factorial, series, symbols

a, b, x = symbols("a b x")

for n in range(0, 12):
    assert expand((a + b) ** n) == expand(sum(binomial(n, k) * a**k * b ** (n - k) for k in range(n + 1)))
    # Pascal.
    for k in range(0, n + 2):
        assert binomial(n, k - 1) + binomial(n, k) == binomial(n + 1, k)
    # Sommes classiques.
    assert sum(binomial(n, k) for k in range(n + 1)) == 2**n
    if n >= 1:
        assert sum((-1) ** k * binomial(n, k) for k in range(n + 1)) == 0
        assert sum(k * binomial(n, k) for k in range(n + 1)) == n * 2 ** (n - 1)

# Convention : C(n, k) = 0 hors de 0 ≤ k ≤ n.
assert binomial(5, -1) == 0 and binomial(5, 6) == 0

# Triangle de Pascal.
assert [[binomial(n, k) for k in range(n + 1)] for n in range(5)] == [
    [1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]

# Matrices qui ne commutent pas : (A + B)² ≠ A² + 2AB + B².
A, B = Matrix([[1, 1], [0, 1]]), Matrix([[1, 0], [1, 1]])
assert A * B != B * A
assert (A + B) ** 2 == A**2 + A * B + B * A + B**2 != A**2 + 2 * A * B + B**2
# Développements écrits, signes alternés.
assert expand((a + b) ** 3 - (a**3 + 3 * a**2 * b + 3 * a * b**2 + b**3)) == 0
assert expand((a + b) ** 4 - (a**4 + 4 * a**3 * b + 6 * a**2 * b**2 + 4 * a * b**3 + b**4)) == 0
assert expand((a - b) ** 3 - (a**3 - 3 * a**2 * b + 3 * a * b**2 - b**3)) == 0
for n in range(0, 9):
    assert expand((a - b) ** n - sum((-1) ** (n - k) * binomial(n, k) * a**k * b ** (n - k) for k in range(n + 1))) == 0

# Coefficient de x³ dans (2x − 1)⁵.
assert expand((2 * x - 1) ** 5).coeff(x, 3) == 80

# Puissance de A = I + N, N nilpotente.
N = Matrix([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
assert N**2 == Matrix([[0, 0, 1], [0, 0, 0], [0, 0, 0]]) and N**3 == Matrix.zeros(3)
for p in range(0, 8):
    assert (eye(3) + N) ** p == eye(3) + p * N + Rational(p * (p - 1), 2) * N**2
    assert (eye(3) + N) ** p == Matrix([[1, p, Rational(p * (p - 1), 2)], [0, 1, p], [0, 0, 1]])

# Série du binôme généralisé.
alpha = Rational(1, 2)
s = series((1 + x) ** alpha, x, 0, 6).removeO()
assert expand(s - sum(ff(alpha, k) / factorial(k) * x**k for k in range(6))) == 0
assert series((1 + x) ** alpha, x, 0, 3).removeO() == 1 + x / 2 - x**2 / 8
assert series(1 / (1 + x), x, 0, 3).removeO() == 1 - x + x**2

print("Binôme : n ≤ 11, Pascal, sommes classiques, contre-exemple matriciel, série du binôme.")

"""Vérifie les calculs de backend/courses/notes/articles/determinant-de-vandermonde.md."""

from itertools import combinations, product
from math import prod

from sympy import LC, I, Matrix, Poly, Rational, degree, interpolate, simplify, symbols

X = symbols("X")
x = symbols("x1:7")
a, b, c = symbols("a b c")


def vandermonde(values):
    return Matrix(len(values), len(values), lambda i, j: values[i] ** j)


def formula(values):
    return prod((v - u for u, v in combinations(values, 2)), start=1)


# Théorème, n = 1 à 5, et transposition.
for n in range(1, 6):
    M = vandermonde(x[:n])
    assert (M.det(method="berkowitz") - formula(x[:n])).expand() == 0
    assert (M.T.det(method="berkowitz") - formula(x[:n])).expand() == 0
assert formula((a, b)) == b - a and (formula((a, b, c)) - (b - a) * (c - a) * (c - b)).expand() == 0

# Corollaire : inversible si et seulement si les nombres sont distincts.
for values in product(range(-1, 3), repeat=3):
    assert (vandermonde(values).det() != 0) == (len(set(values)) == 3)

# Première preuve, n = 4 : degré, coefficient dominant et racines de P.
P = Poly(vandermonde((*x[:3], X)).det(method="berkowitz"), X)
assert degree(P) == 3 and (LC(P) - formula(x[:3])).expand() == 0
assert all(P.eval(r).expand() == 0 for r in x[:3])

# Seconde preuve, n = 4 : C_j ← C_j − x1 C_{j−1}, de la dernière colonne à la deuxième.
M = vandermonde(x[:4])
for j in (3, 2, 1):
    M[:, j] = (M[:, j] - x[0] * M[:, j - 1]).expand()
assert list(M[0, :]) == [1, 0, 0, 0]
assert all((M[i, j] - (x[i] - x[0]) * x[i] ** (j - 1)).expand() == 0 for i in range(1, 4) for j in range(1, 4))
# Dans l'autre ordre, la première ligne n'est plus (1, 0, 0, 0).
wrong = vandermonde(x[:4])
for j in (1, 2, 3):
    wrong[:, j] = (wrong[:, j] - x[0] * wrong[:, j - 1]).expand()
assert list(wrong[0, :]) != [1, 0, 0, 0]

# Exemples.
assert Matrix([[1, 1, 1], [1, 2, 4], [1, 4, 16]]).det() == formula((1, 2, 4)) == 6
D = Matrix([[1, a, b * c], [1, b, c * a], [1, c, a * b]])
s, q = a + b + c, a * b + b * c + c * a
assert (b * c - (q - s * a + a**2)).expand() == 0
assert (c * a - (q - s * b + b**2)).expand() == 0 and (a * b - (q - s * c + c**2)).expand() == 0
assert (D[:, 2] - q * D[:, 0] + s * D[:, 1]).expand() == Matrix([a**2, b**2, c**2])
assert (D.det() - formula((a, b, c))).expand() == 0

# Interpolation : l'inverse contient en colonnes les coefficients des polynômes de Lagrange.
points, values = [Rational(-1), Rational(0), Rational(2), Rational(5)], [3, -1, 4, 2]
inverse = vandermonde(points).inv()
for j, p in enumerate(points):
    L = Poly(prod((X - r) / (p - r) for r in points if r != p), X)
    assert [L.coeff_monomial(X**k) for k in range(4)] == list(inverse[:, j])
solution = inverse * Matrix(values)
assert Poly(interpolate(list(zip(points, values)), X), X) == Poly(sum(solution[k] * X**k for k in range(4)), X)

# Critère de nilpotence : déterminant du système en (m_i), et les deux cas sur des exemples.
mu = symbols("m1:4")
system = Matrix(3, 3, lambda k, i: mu[i] ** (k + 1))
assert (system.det(method="berkowitz") - prod(mu) * formula(mu)).expand() == 0
Q = Matrix([[1, 2, 0], [0, 1, 1], [1, 0, 1]])
N = Q * Matrix([[0, 1, 0], [0, 0, 1], [0, 0, 0]]) * Q.inv()
assert all((N**k).trace() == 0 for k in (1, 2, 3)) and N**3 == Matrix.zeros(3)
j3 = Rational(-1, 2) + I * 3 ** Rational(1, 2) / 2  # Traces nulles pour k = 1 et 2 seulement.
R = Matrix.diag(1, j3, j3**2)
assert [simplify((R**k).trace()) for k in (1, 2, 3)] == [0, 0, 3]

# Remarques : signe si l'on renverse les facteurs, puissance manquante.
for n in range(2, 6):
    reverse = prod(u - v for u, v in combinations(x[:n], 2))
    assert (reverse - (-1) ** (n * (n - 1) // 2) * formula(x[:n])).expand() == 0
assert (Matrix([[1, a**2], [1, b**2]]).det() - (b - a) * (b + a)).expand() == 0

print("Vandermonde : n ≤ 5, deux preuves, déterminant caché, Lagrange, nilpotence, remarques.")

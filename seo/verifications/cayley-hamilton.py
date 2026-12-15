"""Vérifie les calculs de backend/courses/notes/demonstrations/cayley-hamilton.md."""

from sympy import Matrix, Poly, eye, symbols, zeros

X = symbols("X")

# La matrice compagnon de Q = X^p + a_{p-1} X^{p-1} + … + a_0 a pour polynôme caractéristique Q.
for p in range(1, 7):
    a = symbols(f"a0:{p}")
    C = zeros(p, p)
    for i in range(1, p):
        C[i, i - 1] = 1
    for i in range(p):
        C[i, p - 1] = -a[i]
    Q = X**p + sum(a[i] * X**i for i in range(p))
    assert (X * eye(p) - C).det().expand() == Q.expand()
    # Le cofacteur d'indice (1, p) vaut 1.
    if p >= 2:
        assert (-1) ** (1 + p) * (-1) ** (p - 1) == 1

# Cayley-Hamilton sur des exemples, et le piège « det(A I - A) » : χ_A(A) est une matrice.
for A in (Matrix([[1, 2], [3, 4]]), Matrix([[2, 1, 0], [0, 2, 1], [1, 0, 3]]), Matrix([[0, -1], [1, 0]])):
    n = A.shape[0]
    chi = Poly((X * eye(n) - A).det(), X)
    value = zeros(n, n)
    for k, c in enumerate(reversed(chi.all_coeffs())):
        value += c * A**k
    assert value == zeros(n, n)
    # Inverse : A^{-1} = -(1/c_0)(A^{n-1} + … + c_1 I_n), avec c_0 = (-1)^n det A.
    coeffs = list(reversed(chi.all_coeffs()))
    c0 = coeffs[0]
    assert c0 == (-1) ** n * A.det()
    inverse = zeros(n, n)
    for k in range(1, n + 1):
        inverse += coeffs[k] * A ** (k - 1)
    assert -inverse / c0 == A.inv()

print("Cayley-Hamilton : matrices compagnons jusqu'à p = 6, exemples, formule de l'inverse.")

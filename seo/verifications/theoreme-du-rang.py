"""Vérifie les calculs de backend/courses/notes/demonstrations/theoreme-du-rang.md."""

from random import Random

from sympy import Matrix, Poly, diff, symbols, zeros

# p = dim Ker A + rg A, sur des matrices de toutes tailles et de tous rangs.
rng = Random(3)
for _ in range(200):
    n, p, r = rng.randint(1, 5), rng.randint(1, 5), rng.randint(0, 5)
    B = Matrix(n, r, lambda i, j: rng.randint(-3, 3))
    C = Matrix(r, p, lambda i, j: rng.randint(-3, 3))
    A = B * C if r else zeros(n, p)
    assert len(A.nullspace()) + A.rank() == p
    # Un supplémentaire du noyau est envoyé injectivement sur l'image.
    K = A.nullspace()
    S = Matrix.hstack(*K).T.nullspace() if K else [Matrix.eye(p)[:, i] for i in range(p)]
    if S:
        img = A * Matrix.hstack(*S)
        assert img.rank() == len(S) == A.rank()

# Dimension infinie : dérivation surjective non injective, multiplication par X injective non surjective.
X = symbols("X")
assert diff(5, X) == 0  # les constantes sont dans le noyau
for P in (X**3 + 2, 7 * X, 1):
    from sympy import integrate
    assert diff(integrate(P, X), X) == P  # toute P est une dérivée
assert all(Poly(X * P, X).eval(0) == 0 for P in (X + 1, 3 + X**2))  # 1 n'est pas de la forme X P

# u(x, y) = (y, 0) : Ker u = Im u = ℝ × {0}.
U = Matrix([[0, 1], [0, 0]])
assert U.nullspace() == [Matrix([1, 0])] and U.columnspace() == [Matrix([1, 0])]

print("Rang : p = dim Ker + rg sur 200 matrices, supplémentaire du noyau, contre-exemples.")

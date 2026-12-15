"""Vérifie les calculs de backend/courses/notes/demonstrations/theoreme-spectral.md."""

from random import Random

from sympy import I, Matrix, eye, simplify, zeros

# Matrices symétriques réelles : valeurs propres réelles et base orthonormée de vecteurs propres.
for A in (Matrix([[2, 1], [1, 2]]), Matrix([[1, 2, 0], [2, 1, 0], [0, 0, 3]]),
          Matrix([[4, 1, 0], [1, 4, 1], [0, 1, 4]])):
    assert A == A.T
    assert all(ev.is_real for ev in A.eigenvals())
    P, D = A.diagonalize(normalize=True)
    assert simplify(P.T * P - eye(A.shape[0])) == zeros(*A.shape)
    assert simplify(P * D * P.T - A) == zeros(*A.shape)

# Sous-espaces propres orthogonaux.
A = Matrix([[2, 1], [1, 2]])
vecs = {ev: vs for ev, _, vs in A.eigenvects()}
assert (vecs[1][0].T * vecs[3][0])[0] == 0

# s = Z̄ᵀ A Z est réel pour A symétrique réelle et Z complexe.
rng = Random(4)
for _ in range(20):
    M = Matrix(3, 3, lambda i, j: rng.randint(-4, 4))
    S = M + M.T
    Z = Matrix([rng.randint(-3, 3) + I * rng.randint(-3, 3) for _ in range(3)])
    s = (Z.H * S * Z)[0]
    assert simplify(s - s.conjugate()) == 0

# Le caractère réel est essentiel : [[1, i], [i, -1]] est symétrique, nilpotente non nulle.
N = Matrix([[1, I], [I, -1]])
assert N == N.T and N != zeros(2, 2) and N**2 == zeros(2, 2) and not N.is_diagonalizable()

# Positivité : Xᵀ A X = Σ λ_k y_k² dans une base orthonormée de vecteurs propres.
A = Matrix([[2, 1], [1, 2]])
P, D = A.diagonalize(normalize=True)
x = Matrix([3, -5])
y = P.T * x
assert simplify((x.T * A * x)[0] - sum(D[k, k] * y[k] ** 2 for k in range(2))) == 0

print("Spectral : diagonalisation orthogonale, s réel, contre-exemple complexe, positivité.")

"""Vérifie les calculs de backend/courses/notes/demonstrations/disques-de-gershgorin.md."""

from sympy import Abs, Matrix, sqrt

A = Matrix([[4, 1, 0], [1, 4, 1], [0, 1, 4]])
centers = [A[i, i] for i in range(3)]
radii = [sum(Abs(A[i, j]) for j in range(3) if j != i) for i in range(3)]
assert centers == [4, 4, 4] and radii == [1, 2, 1]

eigen = A.eigenvals()
assert set(eigen) == {4, 4 + sqrt(2), 4 - sqrt(2)}
assert all(2 <= ev <= 6 for ev in eigen)
assert A.det() != 0 and A.is_positive_definite

# Chaque valeur propre est dans un disque (théorème), et A, Aᵀ ont les mêmes valeurs propres.
for ev in eigen:
    assert any(Abs(ev - c) <= r for c, r in zip(centers, radii))
B = Matrix([[5, 2, 1], [0, -3, 1], [1, 1, 7]])
assert B.eigenvals() == B.T.eigenvals()
assert all(abs(complex(ev.evalf())) > 0 for ev in B.eigenvals())  # diagonale strictement dominante
assert all(abs(B[i, i]) > sum(abs(B[i, j]) for j in range(3) if j != i) for i in range(3))
assert B.det() != 0

print("Gershgorin : centres 4, rayons 1, 2, 1, valeurs propres 4 et 4 ± √2, matrice dominante.")

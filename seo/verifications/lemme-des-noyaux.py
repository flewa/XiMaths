"""Vérifie les calculs de backend/courses/notes/demonstrations/lemme-des-noyaux.md."""

from sympy import Matrix, Poly, eye, gcdex, symbols, zeros

X = symbols("X")


def ev(P, A):
    """P(A) pour un polynôme P et une matrice carrée A."""
    out = zeros(*A.shape)
    for c in Poly(P, X).all_coeffs():
        out = out * A + c * eye(A.shape[0])
    return out


A = Matrix([[2, 1, 0, 0], [0, 2, 0, 0], [0, 0, 3, 0], [0, 0, 1, -1]])
P1, P2 = (X - 2) ** 2, (X - 3) * (X + 1)
U1, U2, g = gcdex(P1, P2, X)
assert g == 1 and (U1 * P1 + U2 * P2).expand() == 1

# (∗) évaluée en A, et commutation de deux polynômes en A.
assert ev(U1 * P1, A) + ev(U2 * P2, A) == eye(4)
assert ev(U1, A) * ev(P1, A) == ev(P1, A) * ev(U1, A)
assert ev(P1 * P2, A) == ev(P1, A) * ev(P2, A)

# P = P1 P2 annule A ; projecteurs p1 = U2(A) P2(A), p2 = U1(A) P1(A).
assert ev(P1 * P2, A) == zeros(4, 4)
p1, p2 = ev(U2 * P2, A), ev(U1 * P1, A)
assert p1 * p1 == p1 and p2 * p2 == p2 and p1 * p2 == zeros(4, 4) and p1 + p2 == eye(4)
assert ev(P1, A) * p1 == zeros(4, 4) and ev(P2, A) * p2 == zeros(4, 4)
K1, K2 = ev(P1, A).nullspace(), ev(P2, A).nullspace()
assert len(K1) + len(K2) == 4 and Matrix.hstack(*K1, *K2).rank() == 4

# Contre-exemple : u = 0, P1 = P2 = X ; les deux noyaux valent E.
Z = zeros(3, 3)
assert len(ev(X, Z).nullspace()) == 3

print("Lemme des noyaux : Bézout, projecteurs U2(A)P2(A) et U1(A)P1(A), somme directe, contre-exemple.")

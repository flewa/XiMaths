"""Vérifie les calculs de backend/courses/notes/demonstrations/diagonalisabilite-polynome-annulateur.md."""

from sympy import I, Matrix, eye, symbols, zeros, Poly, roots

X = symbols("X")

# P = Π (X - λ) sur les valeurs propres distinctes annule une matrice diagonalisable.
A = Matrix([[2, 0, 0], [0, 2, 0], [0, 0, 5]])
P = Matrix([[1, 2, 0], [0, 1, 1], [1, 0, 1]])
B = P * A * P.inv()
assert (B - 2 * eye(3)) * (B - 5 * eye(3)) == zeros(3, 3)
# Une matrice non diagonalisable n'annule pas (X - 2) : son polynôme minimal est (X - 2)².
J = Matrix([[2, 1], [0, 2]])
assert J - 2 * eye(2) != zeros(2, 2) and (J - 2 * eye(2)) ** 2 == zeros(2, 2)
assert not J.is_diagonalizable()

# Projecteur : X² - X ; symétrie : X² - 1.
p = Matrix([[1, 1], [0, 0]])
s = Matrix([[0, 1], [1, 0]])
assert p**2 == p and s**2 == eye(2)
assert p.is_diagonalizable() and s.is_diagonalizable()

# Rotation : annule X² + 1, diagonalisable sur ℂ et pas sur ℝ.
R = Matrix([[0, -1], [1, 0]])
assert R**2 + eye(2) == zeros(2, 2)
assert R.is_diagonalizable(reals_only=True) is False and R.is_diagonalizable()
assert set(roots(Poly(X**2 + 1, X))) == {I, -I}

print("Polynôme annulateur : exemples diagonalisable / non, projecteur, symétrie, rotation.")

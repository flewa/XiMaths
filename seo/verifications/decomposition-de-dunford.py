"""Vérifie les calculs de backend/courses/notes/demonstrations/decomposition-de-dunford.md."""

from sympy import Matrix, binomial, eye, exp, simplify, symbols, zeros

# La décomposition non commutative de la remarque.
A = Matrix([[1, 1], [0, 2]])
D, N = Matrix([[1, 0], [0, 2]]), Matrix([[0, 1], [0, 0]])
assert A == D + N and N**2 == zeros(2, 2) and D * N != N * D
assert A.is_diagonalizable() and len(set(A.eigenvals())) == 2  # Dunford : d = A, ν = 0

# Une matrice non diagonalisable : d = Σ λ_i p_i, ν = A - d nilpotent, d ν = ν d.
B = Matrix([[2, 1, 0], [0, 2, 0], [0, 0, 3]])
d = Matrix([[2, 0, 0], [0, 2, 0], [0, 0, 3]])
nu = B - d
assert nu**2 == zeros(3, 3) and d * nu == nu * d and d.is_diagonalizable()

# Binôme pour deux nilpotents qui commutent : (ν' - ν)^{2n} = 0 si ν^n = ν'^n = 0.
n = 3
nu1 = Matrix([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
nu2 = 2 * nu1**2
assert nu1 * nu2 == nu2 * nu1 and nu1**n == zeros(3, 3) and nu2**n == zeros(3, 3)
assert (nu2 - nu1) ** (2 * n) == zeros(3, 3)
assert sum((binomial(2 * n, k) * nu2**k * (-nu1) ** (2 * n - k) for k in range(2 * n + 1)), zeros(3, 3)) == zeros(3, 3)

# Exponentielle : e^A = e^D e^N, avec e^N somme finie.
t = symbols("t")
expN = eye(3) + nu + nu**2 / 2
assert simplify((t * B).exp() - (t * d).exp() * (t * nu).exp()) == zeros(3, 3)
assert nu.exp() == expN
assert simplify(B.exp()[0, 1] - exp(2)) == 0

print("Dunford : contre-exemple non commutatif, exemple 3×3, binôme des nilpotents, exponentielle.")

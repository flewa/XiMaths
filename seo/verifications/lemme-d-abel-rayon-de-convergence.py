"""Vérifie les calculs de backend/courses/notes/demonstrations/lemme-d-abel-rayon-de-convergence.md."""

from sympy import Rational, Sum, factorial, limit, oo, symbols

n = symbols("n", positive=True, integer=True)

# Comparaison géométrique : |a_n z^n| ≤ M q^n avec q = |z|/|z_0| < 1 converge.
q = Rational(2, 3)
assert Sum(q**n, (n, 0, oo)).doit() == 3

# Sur le cercle unité : Σ z^n diverge, Σ z^n / n² converge absolument, Σ z^n / n converge sauf en 1.
assert limit(1**n, n, oo) == 1  # terme général de module 1 : divergence grossière
assert Sum(1 / n**2, (n, 1, oo)).is_convergent()
assert not Sum(1 / n, (n, 1, oo)).is_convergent()
assert Sum((-1) ** n / n, (n, 1, oo)).is_convergent()  # z = -1

# sup_{|z|<1} |z^n| = 1 : |z^n| = r^n → 1 quand r → 1.
r = symbols("r", positive=True)
assert limit(r**5, r, 1) == 1

# Règle de d'Alembert : R = 1/ℓ.
cases = {1 / factorial(n): oo, factorial(n): 0, 2**n: Rational(1, 2), n**3: 1}
for a, R in cases.items():
    ell = limit(abs(a.subs(n, n + 1) / a), n, oo)
    assert (oo if ell == 0 else 0 if ell == oo else 1 / ell) == R

print("Abel : comparaison géométrique, bord du disque, d'Alembert sur quatre exemples.")

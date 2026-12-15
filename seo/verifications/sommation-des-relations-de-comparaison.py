"""Vérifie les calculs de backend/courses/notes/demonstrations/sommation-des-relations-de-comparaison.md."""

from sympy import Rational, Sum, harmonic, limit, log, oo, sqrt, symbols

n, k = symbols("n k", positive=True, integer=True)
h = symbols("h", positive=True)

# 1/k ~ ln(k + 1) - ln k, et les sommes partielles télescopiques valent ln(n + 1).
assert limit(k * (log(k + 1) - log(k)), k, oo) == 1
assert sum(log(i + 1) - log(i) for i in range(1, 50)).simplify() == log(50)
assert limit(harmonic(n) / log(n + 1), n, oo) == 1
assert limit(log(n + 1) / log(n), n, oo) == 1

# Cas convergent : restes équivalents, pour 1/(k² + k) ~ 1/k² (reste exact 1/(n+1)).
assert Sum(1 / (k * (k + 1)), (k, n + 1, oo)).doit().simplify() == 1 / (n + 1)
assert limit((1 / (n + 1)) / (1 / n), n, oo) == 1  # Σ_{k>n} 1/k² ~ 1/n

# Le signe compte : u_n = (-1)^n/√n + 1/n ~ v_n = (-1)^n/√n.
assert limit((1 / n) / (1 / sqrt(n)), n, oo) == 0
assert Sum((-1) ** k / sqrt(k), (k, 1, oo)).is_convergent()
assert not Sum(1 / k, (k, 1, oo)).is_convergent()

# Cesàro : u_n = ℓ + 1/n ; la moyenne tend vers ℓ.
ell = Rational(3, 2)
assert limit((n * ell + harmonic(n)) / n, n, oo) == ell

print("Sommation : 1/k ~ ln(k+1) - ln k, restes de 1/k², contre-exemple signé, Cesàro.")

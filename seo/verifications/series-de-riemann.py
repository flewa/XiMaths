"""Vérifie les calculs de backend/courses/notes/demonstrations/series-de-riemann.md."""

import math

import sympy as sp

GAMMA = float(sp.EulerGamma)
assert abs(GAMMA - 0.5772) < 1e-4  # γ ≈ 0,5772

h, previous = 0.0, math.inf
harmonic = [0.0]
for n in range(1, 20001):
    h += 1 / n
    harmonic.append(h)
    # Encadrement (1) pour α = 1 : ln(n+1) ≤ H_n ≤ 1 + ln n.
    assert math.log(n + 1) <= h <= 1 + math.log(n) + 1e-12
    # a_n = H_n - ln n décroît, reste positif et tend vers γ.
    a = h - math.log(n)
    assert 0 < a <= previous + 1e-15
    previous = a
assert abs(previous - GAMMA) < 1 / 20000

# Sans intégrale : H_{2n} - H_n ≥ 1/2.
for n in range(1, 10001):
    assert harmonic[2 * n] - harmonic[n] >= 0.5 - 1e-12

# ln(1 + x) ≥ x / (1 + x) pour x > -1.
for k in range(-999, 5001):
    t = k / 1000
    assert math.log1p(t) >= t / (1 + t) - 1e-12

# α = 2 : S_n ≤ 1 + 1/(α - 1) = 2, et le reste est équivalent à 1/((α - 1) n^(α - 1)) = 1/n.
zeta2 = math.pi**2 / 6
assert zeta2 <= 2
n = 10**4
rest = zeta2 - sum(1 / k**2 for k in range(1, n + 1))
assert abs(rest * n - 1) < 1e-3

# Σ 1/(n² + n) converge (sa somme vaut 1) ; Σ 1/√n diverge (série de Riemann, α = 1/2).
k = sp.symbols("k", integer=True, positive=True)
assert sp.summation(1 / (k**2 + k), (k, 1, sp.oo)) == 1
# (Pas de sp.summation ici : SymPy y répond ζ(1/2), le prolongement analytique, pas une somme.)
s = 0.0
for n in range(1, 10**5 + 1):
    s += 1 / math.sqrt(n)
    assert s >= 2 * math.sqrt(n + 1) - 2  # minorant de l'encadrement (1) pour α = 1/2
assert s > 600

print("Riemann : encadrement de H_n, γ ≈ 0,5772, H_2n - H_n ≥ 1/2, reste pour α = 2, exemples.")

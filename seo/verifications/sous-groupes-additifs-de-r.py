"""Vérifie les calculs de backend/courses/notes/demonstrations/sous-groupes-additifs-de-r.md."""

from math import cos, sqrt

from sympy import Rational, floor as sfloor

# Cas a > 0 : g = n a + r avec n = ⌊g/a⌋ et 0 ≤ r < a.
a = Rational(3, 7)
for g in [Rational(p, 7) * 3 for p in range(-40, 41)]:
    n = sfloor(g / a)
    r = g - n * a
    assert 0 <= r < a and r == 0

# Densité : pour g ∈ ]0, y - x[, n = ⌊x/g⌋ + 1 donne x < n g ≤ x + g < y.
x, y = Rational(17, 5), Rational(171, 50)
g = Rational(1, 100)
n = sfloor(x / g) + 1
assert n - 1 <= x / g < n and x < n * g <= x + g < y

# α rationnel : ℤ + (p/q)ℤ ⊂ (1/q)ℤ, qui évite ]0, 1/q[.
p, q = 5, 3
vals = {Rational(s) + Rational(p, q) * t for s in range(-20, 21) for t in range(-20, 21)}
assert all((v * q).is_integer for v in vals) and not any(0 < v < Rational(1, q) for v in vals)

# α = √2 : on trouve des éléments de ℤ + √2ℤ dans des intervalles de plus en plus petits.
for width in (1e-1, 1e-2, 1e-3, 1e-4):
    target = 0.123456
    found = any(abs((s + sqrt(2) * t) - target) < width
                for t in range(-50000, 50001) for s in [round(target - sqrt(2) * t)])
    assert found

# {cos n : n ∈ ℤ} est dense dans [-1, 1] : il approche 0,3 à 10⁻³ près.
assert any(abs(cos(k) - 0.3) < 1e-3 for k in range(0, 5000))

print("Sous-groupes de ℝ : division par a, densité, cas rationnel, ℤ + √2ℤ et cos n.")

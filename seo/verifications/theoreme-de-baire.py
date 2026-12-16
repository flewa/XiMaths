"""Vérifie les calculs de backend/courses/notes/articles/theoreme-de-baire.md."""

from fractions import Fraction as F
from math import gcd

from sympy import Poly, Rational, sqrt as ssqrt, symbols


# Une énumération de ℚ (suite de Calkin-Wilf, puis 0, q, -q) : chaque rationnel apparaît.
def calkin_wilf(count):
    q, out = F(1), []
    for _ in range(count):
        out.append(q)
        q = 1 / (2 * (q.numerator // q.denominator) + 1 - q)
    return out


positives = calkin_wilf(6000)
rationals = [F(0)] + [s * q for q in positives for s in (1, -1)]
for p in range(-12, 13):
    for d in range(1, 13):
        if gcd(p, d) == 1:
            assert F(p, d) in rationals


# La construction de la preuve dans E = ℝ, avec U_n = ℝ \ {q_n} et W = ]0, 1[ :
# B'(x_n, r_n) ⊂ U_n ∩ B(x_{n-1}, r_{n-1}), r_0 ≤ 1, r_n ≤ 2^{-n}.
def closed_ball_inside(lo, hi, avoid, cap):
    """Une boule fermée [c - r, c + r] dans ]lo, hi[ qui évite `avoid`, de rayon r ≤ cap."""
    c = (lo + hi) / 2
    if c == avoid:
        c = (lo + 3 * hi) / 4
    r = min(cap, (hi - lo) / 8, abs(c - avoid) / 2)
    assert lo < c - r and c + r < hi and not (c - r <= avoid <= c + r) and 0 < r <= cap
    return c, r


centers, radii = [], []
lo, hi = F(0), F(1)
for n in range(40):
    c, r = closed_ball_inside(lo, hi, rationals[n], F(1, 2**n))
    centers.append(c)
    radii.append(r)
    lo, hi = c - r, c + r  # la boule ouverte B(x_n, r_n), dans laquelle on choisit la suivante
assert radii[0] <= 1
for n in range(40):
    assert radii[n] <= F(1, 2**n)
    for p in range(n, 40):
        # Boules emboîtées, d(x_p, x_n) ≤ r_n ≤ 2^{-n}.
        assert centers[n] - radii[n] <= centers[p] - radii[p] and centers[p] + radii[p] <= centers[n] + radii[n]
        assert abs(centers[p] - centers[n]) <= radii[n] <= F(1, 2**n)
        for q in range(n, 40):
            assert abs(centers[p] - centers[q]) <= F(2, 2**n)
    # La boule n évite q_n, et la première est dans W = ]0, 1[.
    assert not (centers[n] - radii[n] <= rationals[n] <= centers[n] + radii[n])
assert 0 < centers[0] - radii[0] and centers[0] + radii[0] < 1


# O_k est ouvert : si |x' - x| < δ, l'intervalle de rayon δ - |x' - x| autour de x' est dans
# ]x - δ, x + δ[.
for x, delta, xp in [(F(0), F(1), F(9, 10)), (F(1, 3), F(1, 100), F(1, 3) - F(1, 101)), (F(-2), F(5), F(2))]:
    assert abs(xp - x) < delta
    dp = delta - abs(xp - x)
    assert dp > 0 and x - delta <= xp - dp and xp + dp <= x + delta


# Fonction de Thomae f(p/q) = 1/q, f = 0 sur ℝ \ ℚ : près de √2, les rationnels de
# dénominateur ≤ N sont à une distance minimale > 0, donc |f| < 1/N sur un voisinage.
s2 = ssqrt(2)
for N in (5, 20, 60):
    gap = min(abs(s2 - Rational(p, q)) for q in range(1, N + 1) for p in range(q, 2 * q + 1))
    assert gap > 0
    delta = gap / 2
    for q in range(1, 3 * N):
        for p in range(q, 2 * q + 1):
            if abs(s2 - Rational(p, q)) < delta:
                assert q > N  # f(p/q) = 1/q < 1/N
# En un rationnel, f vaut 1/q > 0 alors que des irrationnels arbitrairement proches donnent 0.
for m in (10, 1000, 10**6):
    near = F(1, 2) + ssqrt(2) / m
    assert near.is_irrational and abs(near - Rational(1, 2)) < Rational(2, m)


# ℝ_n[X] est d'intérieur vide : a + (r/2) X^{n+1} est dans B(a, r) (normes « somme » et
# « max » des coefficients), mais pas dans ℝ_n[X].
X = symbols("X")
for n in (0, 1, 4):
    a = Poly(sum((k + 1) * X**k for k in range(n + 1)), X)
    for r in (F(1, 10), F(3)):
        P = a + Poly(Rational(r.numerator, r.denominator) / 2 * X ** (n + 1), X)
        diff = (P - a).all_coeffs()
        assert sum(abs(c) for c in diff) < r and max(abs(c) for c in diff) < r
        assert P.degree() == n + 1 > n


# Contre-exemples : ℚ et ℝ \ ℚ denses, d'intersection vide ; ℚ réunion dénombrable de singletons.
assert ssqrt(2).is_irrational and not Rational(1, 3).is_irrational
assert set(rationals[:50]) <= {F(p, d) for p in range(-200, 201) for d in range(1, 200)}

print("Baire : boules emboîtées (r_n ≤ 2^-n, Cauchy), énumération de ℚ, O_k ouvert, Thomae, ℝ_n[X].")

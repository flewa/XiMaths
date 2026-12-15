"""Vérifie les calculs de backend/courses/notes/demonstrations/formule-de-taylor-reste-integral.md."""

from sympy import Abs, Rational, cos, diff, exp, factorial, integrate, simplify, sin, symbols

a, b, t = symbols("a b t", real=True)

# La formule avec reste intégral, pour plusieurs fonctions et ordres.
for f in (exp(t), sin(t), cos(2 * t), t**7 - 3 * t**2):
    for n in range(0, 4):
        poly = sum(diff(f, t, k).subs(t, a) / factorial(k) * (b - a) ** k for k in range(n + 1))
        rest = integrate((b - t) ** n / factorial(n) * diff(f, t, n + 1), (t, a, b))
        assert simplify(poly + rest - f.subs(t, b)) == 0

# L'intégration par parties : u = -(b - t)^n / n!, u' = (b - t)^{n-1} / (n-1)!.
for n in range(1, 6):
    u = -(b - t) ** n / factorial(n)
    assert simplify(diff(u, t) - (b - t) ** (n - 1) / factorial(n - 1)) == 0
    # ∫_a^b (b - t)^n / n! dt = (b - a)^{n+1} / (n+1)!.
    assert simplify(integrate((b - t) ** n / factorial(n), (t, a, b)) - (b - a) ** (n + 1) / factorial(n + 1)) == 0

# Application : |e^x - Σ x^k/k!| ≤ e^{|x|} |x|^{n+1} / (n+1)!.
for x in (Rational(-3), Rational(1, 2), Rational(2), Rational(5)):
    for n in range(0, 12):
        err = Abs(exp(x) - sum(x**k / factorial(k) for k in range(n + 1)))
        assert (err - exp(Abs(x)) * Abs(x) ** (n + 1) / factorial(n + 1)).evalf(30) <= 0
    # Pour sin et cos, M = 1.
    for n in range(0, 12):
        s = sum(diff(sin(t), t, k).subs(t, 0) / factorial(k) * x**k for k in range(n + 1))
        assert (Abs(sin(x) - s) - Abs(x) ** (n + 1) / factorial(n + 1)).evalf(30) <= 0

print("Taylor : reste intégral exact sur des exemples, intégration par parties, majorations.")

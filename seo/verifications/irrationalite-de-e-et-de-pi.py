"""Vérifie les calculs de backend/courses/notes/demonstrations/irrationalite-de-e-et-de-pi.md."""

from sympy import (E, Rational, Sum, cos, diff, factorial, integrate, oo, pi, sin, simplify,
                   symbols)

k, j = symbols("k j", integer=True, positive=True)
x = symbols("x")

# e : A = q! (e - Σ_{k≤q} 1/k!) = Σ_{k>q} q!/k! est dans ]0, 1/q[.
for q in range(1, 12):
    A = factorial(q) * (E - sum(Rational(1, factorial(i)) for i in range(q + 1)))
    assert 0 < A.evalf(50) < Rational(1, q)
    for kk in range(q + 1, q + 8):
        bound = Rational(1, (q + 1) ** (kk - q))
        assert factorial(q) / factorial(kk) <= bound
        if kk >= q + 2:
            assert factorial(q) / factorial(kk) < bound
# Σ_{j≥1} 1/(q+1)^j = 1/q ≤ 1.
for q in range(1, 30):
    assert Sum(Rational(1, q + 1) ** j, (j, 1, oo)).doit() == Rational(1, q) <= 1

# π (Niven) : avec a, b entiers, f_n(x) = x^n (a - bx)^n / n!.
a, b = 22, 7  # un exemple ; la symétrie f_n(a/b - x) = f_n(x) vaut pour tous a, b
for n in range(1, 6):
    f = x**n * (a - b * x) ** n / factorial(n)
    r = Rational(a, b)
    assert simplify(f.subs(x, r - x) - f) == 0
    for d in range(0, 2 * n + 2):
        v0 = diff(f, x, d).subs(x, 0)
        assert v0.is_integer
        assert simplify(diff(f, x, d).subs(x, r) - (-1) ** d * v0) == 0
    # F + F'' = f et (F' sin - F cos)' = f sin.
    F = sum((-1) ** i * diff(f, x, 2 * i) for i in range(n + 1))
    assert simplify(F + diff(F, x, 2) - f) == 0
    assert simplify(diff(diff(F, x) * sin(x) - F * cos(x), x) - f * sin(x)) == 0

# Avec la vraie valeur π (a, b fictifs : π = a/b), I_n = F(π) + F(0) et 0 < I_n ≤ π (πa)^n / n!.
for n in range(1, 5):
    f = x**n * (pi - x) ** n / factorial(n)  # b = 1, a = π
    I = integrate(f * sin(x), (x, 0, pi))
    F = sum((-1) ** i * diff(f, x, 2 * i) for i in range(n + 1))
    assert simplify(I - (F.subs(x, pi) + F.subs(x, 0))) == 0
    assert 0 < I.evalf() <= (pi * (pi * pi) ** n / factorial(n)).evalf()

print("Irrationalité : 0 < A < 1/q pour e, symétrie et dérivées entières de Niven, F + F'' = f.")

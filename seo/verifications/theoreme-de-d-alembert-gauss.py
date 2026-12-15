"""Vérifie les calculs de backend/courses/notes/demonstrations/theoreme-de-d-alembert-gauss.md."""

from sympy import I, Poly, Rational, expand, factor, nroots, root, roots, simplify, symbols

X, h = symbols("X h")

# Descente : P(z0 + h) = P(z0) + b_k h^k + h^{k+1} Q(h) et ω^k = -P(z0)/b_k.
P = X**3 - 2 * X + 2
for z0 in (0, 1, Rational(1, 2) + I):
    shifted = Poly(expand(P.subs(X, z0 + h)), h)
    c = shifted.all_coeffs()[::-1]
    P0 = c[0]
    if P0 == 0:
        continue
    k = next(i for i in range(1, len(c)) if c[i] != 0)
    bk = c[k]
    w = root(-P0 / bk, k)
    assert simplify(w**k + P0 / bk) == 0
    # P(z0 + tω) = P(z0)(1 - t^k) + t^{k+1} (…) : pour t petit, le module diminue.
    for tt in (Rational(1, 10), Rational(1, 100)):
        val = P.subs(X, z0 + tt * w)
        assert abs(complex(val.evalf(30))) < abs(complex(P0.evalf(30)))

# Tout polynôme complexe non constant est scindé : exemples.
for Q in (X**2 + 1, X**3 - 2 * X + 2, X**5 - X + 1, X**4 + I * X + 2):
    rs = nroots(Q, n=30)
    assert len(rs) == Poly(Q, X).degree()
    assert all(abs(complex(Q.subs(X, r).evalf(30))) < 1e-20 for r in rs)

# Dans ℝ, X² + 1 n'a pas de racine, son module atteint son minimum en 0, et ω² = -1 n'a pas de solution réelle.
assert roots(X**2 + 1, X) == {I: 1, -I: 1}
assert all((x**2 + 1) >= 1 for x in [Rational(k, 10) for k in range(-50, 51)])

# Irréductibles de ℝ[X] : degré 2 sans racine réelle, par exemple X² + X + 1.
assert factor(X**4 + X**2 + 1) == (X**2 - X + 1) * (X**2 + X + 1)

print("d'Alembert-Gauss : direction de descente, polynômes scindés, X² + 1, irréductibles réels.")

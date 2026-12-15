"""Vérifie les calculs de backend/courses/notes/demonstrations/critere-des-series-alternees.md."""

import math

import sympy as sp

# La série harmonique alternée a pour somme ln 2.
k = sp.symbols("k", integer=True, positive=True)
assert sp.simplify(sp.summation((-1) ** (k - 1) / k, (k, 1, sp.oo)) - sp.log(2)) == 0

# Reste : |R_n| ≤ a_{n+1} = 1/(n+1), du signe de son premier terme (-1)^n / (n+1).
s = 0.0
for n in range(1, 5001):
    s += (-1) ** (n - 1) / n
    rest = math.log(2) - s
    assert abs(rest) <= 1 / (n + 1)
    assert rest * (-1) ** n > 0

# Sommes partielles S_n = Σ_{k=0}^{n} (-1)^k a_k, a_k = 1/(k+1) : (S_2n) décroît, (S_2n+1) croît,
# et S_{2n+1} ≤ S ≤ S_{2n}.
partial = []
s = 0.0
for j in range(2001):
    s += (-1) ** j / (j + 1)
    partial.append(s)
for j in range(0, 1998, 2):
    assert partial[j + 2] <= partial[j] and partial[j + 3] >= partial[j + 1]
    assert partial[j + 1] <= math.log(2) <= partial[j]

# Contre-exemple : u_n = (-1)^n / (√n + (-1)^n). Avec x = 1/√n :
# n pair : u_n = x/(1 + x) ; n impair : u_n = -x/(1 - x) ; dans les deux cas
# u_n = (-1)^n x - x² + O(x³), soit (-1)^n/√n - 1/n + O(1/n^{3/2}).
x = sp.symbols("x", positive=True)
assert sp.series(x / (1 + x), x, 0, 3).removeO() == x - x**2
assert sp.series(-x / (1 - x), x, 0, 3).removeO() == -x - x**2
# |u_n| ne décroît pas : |u_3| > |u_2|.
u = lambda n: (-1) ** n / (math.sqrt(n) + (-1) ** n)  # noqa: E731
assert abs(u(3)) > abs(u(2))
# Et la série Σ u_n diverge : ses sommes partielles plongent comme -ln n.
total = sum(u(n) for n in range(2, 10**6))
assert total < -10

print("Séries alternées : somme ln 2, signe et borne du reste, suites adjacentes, contre-exemple.")

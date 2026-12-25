"""Vérifie les calculs de backend/courses/notes/sup/geometrie-plan-espace.md."""

from random import Random

from sympy import I, Matrix, Rational, cos, det, exp, expand, im, pi, re, simplify, sin, sqrt, symbols

rng = Random(11)


def vecteur(n):
    return Matrix([rng.randint(-5, 5) for _ in range(n)])


# Produit scalaire et déterminant du plan, d'après les normes et l'angle orienté.
r, s, a, t = symbols("r s a t", positive=True)
u, v = Matrix([r * cos(a), r * sin(a)]), Matrix([s * cos(a + t), s * sin(a + t)])
assert simplify(u.dot(v) - r * s * cos(t)) == 0
assert simplify(u[0] * v[1] - v[0] * u[1] - r * s * sin(t)) == 0

# Produit vectoriel : la formule, l'orthogonalité, la norme, le produit mixte.
x, y, z, x2, y2, z2 = symbols("x y z x2 y2 z2", real=True)
u, v = Matrix([x, y, z]), Matrix([x2, y2, z2])
w = u.cross(v)
assert w == Matrix([y * z2 - z * y2, z * x2 - x * z2, x * y2 - y * x2])
assert expand(w.dot(u)) == 0 and expand(w.dot(v)) == 0
assert expand(w.dot(w) - (u.dot(u) * v.dot(v) - u.dot(v) ** 2)) == 0
p = Matrix(symbols("p q s", real=True))
assert expand(det(Matrix.hstack(u, v, p)) - w.dot(p)) == 0

# Ni commutatif, ni associatif.
i, j = Matrix([1, 0, 0]), Matrix([0, 1, 0])
assert i.cross(j) == -j.cross(i) != j.cross(i)
assert i.cross(i).cross(j) != i.cross(i.cross(j))

# Aire du triangle et volume du tétraèdre : la moitié d'un carré, le sixième d'un cube.
assert Rational(1, 2) * abs(det(Matrix([[1, 0], [0, 1]]))) == Rational(1, 2)
assert Rational(1, 6) * abs(det(Matrix.eye(3))) == Rational(1, 6)

# La droite ax + by + c = 0 : normale (a, b), directeur (-b, a).
ca, cb = symbols("ca cb", real=True)
assert Matrix([ca, cb]).dot(Matrix([-cb, ca])) == 0

# Projeté sur un plan : il est dans le plan, et sa distance à M0 est celle de la formule.
for _ in range(10):
    n, d, m = vecteur(3), rng.randint(-5, 5), vecteur(3)
    if n.dot(n) == 0:
        continue
    k = Rational(n.dot(m) + d, n.dot(n))
    h = m - k * n
    assert n.dot(h) + d == 0
    assert simplify((m - h).norm() - Rational(abs(n.dot(m) + d)) / n.norm()) == 0

# Distance d'un point à une droite, et entre deux droites : le minimum des distances.
lam, mu = symbols("lam mu", real=True)
for _ in range(6):
    A, U, B, V = vecteur(3), vecteur(3), vecteur(3), vecteur(3)
    if U.cross(V).norm() == 0:
        continue
    f = (A + lam * U - B).dot(A + lam * U - B)
    minimum = f.subs(lam, -Rational((A - B).dot(U), U.dot(U)))
    assert simplify(minimum - (B - A).cross(U).dot((B - A).cross(U)) / U.dot(U)) == 0
    # Le vecteur qui joint les deux droites est le plus court quand il leur est orthogonal.
    systeme = Matrix([[U.dot(U), -U.dot(V)], [U.dot(V), -V.dot(V)]])
    solution = systeme.solve(Matrix([(B - A).dot(U), (B - A).dot(V)]))
    joint = A + solution[0] * U - B - solution[1] * V
    n = U.cross(V)
    assert simplify(joint.dot(joint) - Rational(det(Matrix.hstack(U, V, B - A)) ** 2, n.dot(n))) == 0

# Cercles : la forme canonique, et le diamètre.
ax, bx, c = symbols("ax bx c", real=True)
assert expand(x**2 + y**2 - 2 * ax * x - 2 * bx * y + c - ((x - ax) ** 2 + (y - bx) ** 2 - (ax**2 + bx**2 - c))) == 0
M, A, B = Matrix([x, y]), Matrix([ax, bx]), Matrix([ca, cb])
milieu = (A + B) / 2
assert expand((A - M).dot(B - M) - ((M - milieu).dot(M - milieu) - (A - B).dot(A - B) / 4)) == 0

# Plan complexe : module, argument, rotation et homothétie.
q = (4 * I) / 2  # a = 0, b = 2, c = 4i
assert abs(q) == Rational(4, 2) and re(q) == 0
assert simplify(1 + exp(I * pi / 2) * (2 - 1) - (1 + I)) == 0
assert im(q) == 2

# L'exemple : le plan (ABC), sa distance à l'origine, le projeté, l'aire.
A, B, C = Matrix([1, 0, 0]), Matrix([0, 2, 0]), Matrix([0, 0, 2])
n = (B - A).cross(C - A)
assert n == Matrix([4, 2, 2])
N = n / 2
assert N == Matrix([2, 1, 1]) and all(N.dot(point) == 2 for point in (A, B, C))
assert simplify(Rational(2) / N.norm() - 2 / sqrt(6)) == 0
H = Rational(2, 6) * N
assert H == Matrix([Rational(2, 3), Rational(1, 3), Rational(1, 3)]) and N.dot(H) == 2
assert simplify(n.norm() / 2 - sqrt(6)) == 0

# Deux droites sans point commun qui ne sont pas parallèles : l'axe des x, et la verticale par (0, 1, 0).
U, V, AB = Matrix([1, 0, 0]), Matrix([0, 0, 1]), Matrix([0, 1, 0])
assert U.cross(V).norm() != 0 and det(Matrix.hstack(U, V, AB)) != 0

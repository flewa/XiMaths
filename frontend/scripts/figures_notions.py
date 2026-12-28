"""Les figures des notions : un objet mathématique par notion, sur le modèle des chapitres (figures.py).

    python scripts/figures_notions.py [slug ...]     (quelques secondes par figure)

Une notion dont le dessin de chapitre dit déjà l'essentiel le garde (voir CHAPITRES dans
src/lib/figures.ts). Le nom d'une figure est ici le slug de sa notion. Les légendes affichées sur le
site sont dans src/lib/figures.ts : les garder d'accord avec ce fichier.
"""

import sys
from math import gcd

import cairo
import numpy as np
from figures import OUT, Planche, _morceaux

TOUR = np.linspace(0, 2 * np.pi, 721)


def _cache(fig, x, y):
    """Efface tout ce qui est sous la ligne brisée : la coupe de devant cache celles de derrière."""
    c = cairo.Context(fig.calques["craie"])
    c.set_operator(cairo.OPERATOR_CLEAR)
    p, q = fig.pixels(x, y)
    c.move_to(p[0], fig.h)
    for point in zip(p, q):
        c.line_to(*point)
    c.line_to(p[-1], fig.h)
    c.fill()


def _grille(fig):
    """Les coordonnées de chaque pixel du calque, deux fois plus fin que l'image."""
    x = fig.x0 + (np.arange(fig.w) + 0.5) / fig.w * (fig.x1 - fig.x0)
    y = fig.y1 - (np.arange(fig.h) + 0.5) / fig.h * (fig.y1 - fig.y0)
    return np.meshgrid(x, y)


def _niveaux(g, largeur=1.3):
    """Les lignes où g est entier, d'épaisseur constante (en pixels de l'image) quelle que soit la pente."""
    pente = np.hypot(np.gradient(g, axis=0), np.gradient(g, axis=1)) + 1e-9
    trait = np.clip(largeur - np.abs(g - np.round(g)) / pente + 0.5, 0, 1)
    # Là où les lignes se toucheraient, on les laisse s'éteindre plutôt que de faire une tache.
    return trait * np.clip(0.42 / pente / largeur, 0, 1)


def _moitie(a):
    return (a[::2, ::2] + a[1::2, ::2] + a[::2, 1::2] + a[1::2, 1::2]) / 4


# ------------------------------------------------------------------ analyse


def nombres_reels():
    """Cercles de Ford : en chaque fraction irréductible p/q, un cercle tangent à l'axe, de diamètre 1/q² ;
    dedans, d'autres cercles tangents au même point. En corail, 1/2, 2/3, 3/5, 5/8… vers 1/phi."""
    fig = Planche(1800, 1300, (0.27, 0.87, -0.012, 0.42133))
    fig.trait([0.2, 0.9], [0, 0], 1.6, 0.8)
    pixel = 0.6 / 1800
    for q in range(1, 90):
        for p in range(q + 1):
            if gcd(p, q) != 1:
                continue
            for k in range(14):
                r = 1 / (2 * q * q * 1.2**k)
                if r < (1.4 if k == 0 else 5) * pixel:
                    break
                fig.trait(
                    p / q + r * np.cos(TOUR),
                    r + r * np.sin(TOUR),
                    1.7 if k == 0 else 1.15,
                    0.9 if k == 0 else 0.42,
                    ferme=True,
                )
    for p, q in ((1, 2), (2, 3), (3, 5), (5, 8), (8, 13), (13, 21), (21, 34)):
        r = 1 / (2 * q * q)
        t = TOUR[:: 2 if q < 8 else 8]
        fig.trait(p / q + r * np.cos(t), r + r * np.sin(t), 3.4, 1, "corail", ferme=True)
    fig.save("nombres-reels", quality=62)


def fonctions_usuelles():
    """Les fonctions (x^a - 1)/a, pour a de -4 à 4 ; en corail, leur limite quand a tend vers 0 : le logarithme."""
    fig = Planche(1800, 1300, (0, 3.3, -1.25, 1.1333))
    x = np.linspace(0.004, 4.25, 4000)
    for a in np.linspace(-4, 4, 65):
        if abs(a) < 1e-9:
            continue
        y = (x**a - 1) / a
        for i, j in _morceaux(np.abs(y) < 2.2):
            fig.trait(x[i:j], y[i:j], 1.3, 0.55)
    x = x[(x > 0.27) & (x < 3.15)]
    fig.trait(x, np.log(x), 3.6, 1, "corail")
    fig.save("fonctions-usuelles", quality=62)


def limites_continuite():
    """Les fonctions x sin(1/x + c), pour 48 valeurs de c : toutes tendent vers 0 en 0. En corail, c = 0."""
    fig = Planche(1800, 1300, (-0.42, 0.42, -0.3033, 0.3033))
    x, y = _grille(fig)
    # Par (x, y) passent deux courbes de la famille : arcsin(y/x) donne leurs deux valeurs de c.
    dedans = np.abs(y) < np.abs(x)
    a = np.arcsin(np.clip(y / x, -1, 1))
    craie = np.maximum(*(_niveaux((b - 1 / x) * 48 / (2 * np.pi)) for b in (a, np.pi - a))) * dedans * 0.52
    v = np.concatenate([np.linspace(1 / 0.43, 60, 5000), np.linspace(60, 420, 9000)])
    for s in (1, -1):
        fig.trait(s / v, np.sin(v) / v, 3.2, 1, "corail")
    fig.save("limites-continuite", quality=62, craie=_moitie(craie))


def derivation():
    """Les tangentes à la courbe y = x³ - 3x, qu'on voit apparaître sans la tracer ; en corail, elle."""
    fig = Planche(1800, 1300, (-3.1, 3.1, -5.4, 5.4))
    for a in np.linspace(-2.75, 2.75, 171):
        x = np.array([-3.3, 3.3])
        fig.trait(x, a**3 - 3 * a + (3 * a * a - 3) * (x - a), 1.1, 0.42)
    x = np.linspace(-2.31, 2.31, 900)
    fig.trait(x, x**3 - 3 * x, 3.6, 1, "corail")
    fig.save("derivation", quality=62)


def integrales_generalisees():
    """La trompette de Gabriel, y = 1/x tournée autour de l'axe pour x >= 1. En corail, la courbe y = 1/x."""
    fig = Planche(1800, 1300, (0, 1800, 0, 1300))
    # L'axe s'enfonce vers la droite ; le pavillon est tourné vers nous.
    vue, pente, echelle = np.radians(58), np.radians(-13), 560
    cv, sv, cp, sp = np.cos(vue), np.sin(vue), np.cos(pente), np.sin(pente)

    def ecran(x, t):
        r = 1 / x
        u = (x - 1) * 0.62 * sv + r * np.cos(t) * cv
        v = r * np.sin(t)
        return 430 + echelle * (u * cp - v * sp), 760 + echelle * (u * sp + v * cp)

    def devant(t):
        # La face extérieure regarde vers nous quand la normale a une composante vers l'œil.
        return np.cos(t) > 0

    abscisses = np.geomspace(1, 7.2, 120)
    for x in abscisses:
        u, v = ecran(x, TOUR)
        force = np.where(np.cos(TOUR) < 0, 0.62, 0.2)
        fig.segments(u, v, force, 1.15)
    for t in np.arange(72) * 2 * np.pi / 72:
        u, v = ecran(np.geomspace(1, 7.2, 300), t)
        fig.trait(u, v, 1, 0.5 if not devant(t) else 0.14)
    u, v = ecran(np.ones(1), TOUR)
    fig.trait(*ecran(1.0, TOUR), 2, 0.95, ferme=True)
    fig.trait(*ecran(np.geomspace(1, 4.1, 500), np.pi / 2), 3.6, 1, "corail")
    fig.save("integrales-generalisees", quality=62)


def integrales_a_parametre():
    """Les fonctions de Bessel J_n, n de 0 à 60, l'une derrière l'autre. En corail, J_0."""
    fig = Planche(1800, 1300, (0, 74, -0.75, 5.2))
    x = np.linspace(-0.5, 74.5, 2400)
    t = (np.arange(480) + 0.5) / 480 * np.pi
    s = np.outer(x, np.sin(t))
    for n in range(60, -1, -1):
        y = np.cos(n * t - s).mean(1) * 1.35 + 0.073 * n
        _cache(fig, x, y)
        fig.trait(x, y, 1.35, 0.82 - 0.42 * n / 60)
    fig.trait(x, np.cos(-s).mean(1) * 1.35, 3.6, 1, "corail")
    fig.save("integrales-a-parametre", quality=62)


def series_numeriques():
    """La série harmonique alternée, réordonnée pour converger vers 56 nombres différents.
    En corail, dans l'ordre naturel : sa somme est ln 2."""
    fig = Planche(1800, 1300, (np.log(0.9), np.log(900), -1.05, 2.25))
    n = 900
    abscisse = np.log(np.arange(1, n + 1))
    for cible in np.linspace(-1, 2.2, 57):
        i, j, somme, chemin = 1, 2, 0.0, []
        for _ in range(n):
            if somme <= cible:
                somme, i = somme + 1 / i, i + 2
            else:
                somme, j = somme - 1 / j, j + 2
            chemin.append(somme)
        fig.trait(abscisse, chemin, 1.1, 0.46)
    k = np.arange(1, n + 1)
    fig.trait(abscisse, np.cumsum((-1.0) ** (k + 1) / k), 3.2, 1, "corail")
    fig.save("series-numeriques", quality=62)


def series_entieres():
    """L'image des cercles |z| = r par la somme de la série entière sum z^(2^n), de rayon de convergence 1,
    pour r de 0 à 0,9. En corail, r = 0,72."""
    fig = Planche(1800, 1400, (-2.3, 3.4, -2.2167, 2.2167))
    t = np.linspace(0, 2 * np.pi, 5001)

    def image(r):
        return sum(r ** (2**n) * np.exp(1j * 2**n * t) for n in range(10))

    for r in np.linspace(0.06, 0.9, 46):
        z = image(r)
        fig.trait(z.real, z.imag, 1.2, 0.55, ferme=True)
    z = image(0.72)
    fig.trait(z.real, z.imag, 3.4, 1, "corail", ferme=True)
    fig.save("series-entieres", quality=62)


def suites_series_fonctions():
    """Les sommes des séries de fonctions sum w^n s(2^n x), s(x) la distance de x à l'entier le plus proche,
    pour w de 0 à 0,57. En corail, w = 1/4 : une parabole."""
    fig = Planche(1800, 1300, (-0.05, 1.05, -0.02, 0.7744))
    x = np.linspace(0, 1, 8193)
    dents = [np.abs(2.0**n * x - np.round(2.0**n * x)) for n in range(14)]

    def somme(w):
        return sum(w**n * dent for n, dent in enumerate(dents))

    for k, w in enumerate(np.linspace(0, 0.57, 49)):
        fig.trait(x[::2], somme(w)[::2], 1.15, 0.52)
    y = somme(0.25)
    assert np.abs(y - 2 * x * (1 - x)).max() < 1e-7
    fig.trait(x[::16], y[::16], 3.6, 1, "corail")
    fig.save("suites-series-fonctions", quality=62)


def fonctions_plusieurs_variables():
    """Les lignes de niveau de x³ + y³ - 3xy ; en corail, celle du point col (0, 0) : le folium de Descartes."""
    fig = Planche(1800, 1400, (-2.35, 2.7, -1.7639, 2.1639))
    x, y = _grille(fig)
    f = x**3 + y**3 - 3 * x * y
    # Des niveaux espacés comme les cubes : les lignes gardent un écart régulier loin des points critiques.
    craie = _niveaux(np.cbrt(f) / 0.092) * 0.62
    t = np.linspace(-0.62, 40, 6000)
    bx, by = 3 * t / (1 + t**3), 3 * t * t / (1 + t**3)
    fig.trait(np.concatenate([bx, [0]]), np.concatenate([by, [0]]), 3.6, 1, "corail")
    # L'autre branche, t < -1, parcourue en 1/t.
    t = 1 / np.linspace(-0.62, 0, 1500)[:-1]
    fig.trait(3 * t / (1 + t**3), 3 * t * t / (1 + t**3), 3.6, 1, "corail")
    fig.save("fonctions-plusieurs-variables", quality=62, craie=_moitie(craie))


def integration_lebesgue():
    """Une fonction f, et à chaque hauteur y l'ensemble {f > y}. En corail, un de ces ensembles."""
    fig = Planche(1800, 1300, (0, 1, -0.02, 1.06))
    x = np.linspace(0, 1, 7201)
    rng = np.random.default_rng(232)
    k = np.arange(1, 27)
    a, p = rng.normal(size=26) / (3 + k) ** 1.1, rng.uniform(0, 2 * np.pi, 26)
    g = (a[:, None] * np.sin(2 * np.pi * k[:, None] * x + p[:, None])).sum(0)
    f = (g - g.min()) / (g.max() - g.min()) * 0.92 + 0.06
    for i, y in enumerate(np.linspace(0, 1, 101)[:-1]):
        for a, b in _morceaux(f > y):
            fig.trait(x[[a, b - 1]], [y, y], 1.35, 0.62)
            if i == 52:
                fig.trait(x[[a, b - 1]], [y, y], 4, 1, "corail")
    fig.trait(x[::4], f[::4], 2, 0.95)
    fig.save("integration-lebesgue", quality=62)


def analyse_fonctionnelle():
    """Les fonctions d'Hermite, base hilbertienne de L²(R), chacune posée à la hauteur de son rang.
    En corail, la vingtième."""
    fig = Planche(1800, 1300, (-11.6, 11.6, -1.9, 53))
    x = np.linspace(-11.8, 11.8, 2600)
    avant, h = np.zeros_like(x), np.pi**-0.25 * np.exp(-x * x / 2)
    for n in range(50):
        if n == 20:
            choisie = h.copy()
        fig.trait(x, n + 2.3 * h, 1.3, 0.72)
        avant, h = h, np.sqrt(2 / (n + 1)) * x * h - np.sqrt(n / (n + 1)) * avant
    fig.trait(x, 20 + 2.3 * choisie, 3.4, 1, "corail")
    fig.save("analyse-fonctionnelle", quality=62)


# ------------------------------------------------------------------ algèbre


def nombres_complexes():
    """L'image d'un quadrillage par z -> z² : deux familles de paraboles qui se coupent à angle droit.
    En corail, les images des droites Re z = 1 et Im z = 1."""
    fig = Planche(1800, 1400, (-4.4, 4.4, -3.422, 3.422))
    t = np.linspace(-3.4, 3.4, 700)
    for c in np.arange(38) * 0.0625:
        for signe in (1, -1):
            fig.trait(signe * (c * c - t * t), 2 * c * t, 1.15, 0.5)
    t = np.linspace(-1.75, 1.75, 500)
    for signe in (1, -1):
        fig.trait(signe * (1 - t * t), 2 * t, 3.4, 1, "corail")
    fig.save("nombres-complexes", quality=62)


def sommes_recurrence():
    """1³ + 2³ + ... + 12³ = (1 + ... + 12)² : la k-ième équerre est faite de k carrés de côté k (pour k pair,
    l'un d'eux est coupé en deux moitiés). En corail, les 9 carrés de côté 9."""
    fig = Planche(1700, 1400, (-10.57, 88.57, -1.82, 79.82))
    n = 12
    total = n * (n + 1) // 2
    hachures = 6
    for k in range(1, n + 1):
        bas = k * (k - 1) // 2
        cases = [(bas, bas, k, k)]
        fin = bas
        while fin > 0:
            debut = max(0, fin - k)
            cases += [(bas, debut, k, fin - debut), (debut, bas, fin - debut, k)]
            fin = debut
        for m, (x, y, l, h) in enumerate(cases):
            sens = (x // k + y // k + k) % 2
            pas = k / hachures
            # Des hachures à 45°, dans un sens puis dans l'autre d'un carré à son voisin.
            for d in np.arange(-h + pas / 2, l, pas):
                a, b = max(0, d), min(l, d + h)
                if b <= a:
                    continue
                yy = np.array([a - d, b - d])
                fig.trait(np.array([a, b]) + x, (yy if sens else h - yy) + y, 1.1, 0.42)
            for calque, largeur, force in (("craie", 1.8, 0.9), *([("corail", 3.4, 1)] if k == 9 else [])):
                fig.trait(
                    np.array([x, x + l, x + l, x]), np.array([y, y, y + h, y + h]), largeur, force, calque, ferme=True
                )
    assert total == 78
    fig.save("sommes-recurrence", quality=62)


def denombrement():
    """Le triangle de Pascal jusqu'à la ligne 127 : un point par coefficient impair. En corail, un des chemins
    que compte un coefficient de la dernière ligne."""
    fig = Planche(1800, 1500, (-78, 78, -128.5, 1.5))
    for n in range(128):
        for k in range(n + 1):
            if n & k == k:
                fig.point(1.16 * (k - n / 2), -n, 4.1, "craie", 0.72)
    rng = np.random.default_rng(12)
    pas = rng.permutation([1] * 74 + [0] * 53)
    k = np.concatenate([[0], np.cumsum(pas)])
    n = np.arange(128)
    fig.trait(1.16 * (k - n / 2), -n, 3.6, 1, "corail")
    fig.save("denombrement", quality=62)


def _ellipses(a, b, d, biais):
    """Cinq ellipses égales, tournées d'un cinquième de tour : centre, grand axe."""
    return [
        (d * np.cos(2 * np.pi * k / 5), d * np.sin(2 * np.pi * k / 5), 2 * np.pi * k / 5 + biais, a, b)
        for k in range(5)
    ]


def _dans(x, y, ellipse):
    cx, cy, angle, a, b = ellipse
    u = (x - cx) * np.cos(angle) + (y - cy) * np.sin(angle)
    v = (y - cy) * np.cos(angle) - (x - cx) * np.sin(angle)
    return (u / a) ** 2 + (v / b) ** 2 < 1


VENN = (1.0, 0.68, 0.17, np.radians(24))


def ensembles_applications():
    """Un diagramme de Venn à cinq ensembles, cinq ellipses égales (Grünbaum) : les 32 régions possibles y sont.
    Chaque ensemble est hachuré dans sa direction. En corail, l'un d'eux."""
    ellipses = _ellipses(*VENN)
    fig = Planche(1700, 1400, (-1.43, 1.43, -1.1776, 1.1776))
    for ellipse in ellipses:
        cx, cy, angle, a, b = ellipse
        c, s = np.cos(angle), np.sin(angle)
        for v in np.linspace(-b, b, 48)[1:-1]:
            u = a * np.sqrt(1 - (v / b) ** 2) * np.array([-1, 1])
            fig.trait(cx + u * c - v * s, cy + u * s + v * c, 1, 0.34)
        bord = a * np.cos(TOUR), b * np.sin(TOUR)
        x, y = cx + bord[0] * c - bord[1] * s, cy + bord[0] * s + bord[1] * c
        fig.trait(x, y, 2, 0.95, ferme=True)
        if ellipse is ellipses[1]:
            fig.trait(x, y, 3.6, 1, "corail", ferme=True)
    fig.save("ensembles-applications", quality=62)


def groupes_anneaux():
    """Les miroirs du groupe engendré par trois réflexions du disque de Poincaré, de triangle (2, 3, 7).
    En corail, l'un de ces miroirs."""
    # Trois normales unitaires de l'espace de Minkowski (x² + y² - t²), de produits -cos(pi/m) ; les deux
    # premières passent par l'origine : c'est elle, le sommet d'angle pi/7.
    a = np.array([1.0, 0, 0])
    b = np.array([-np.cos(np.pi / 7), np.sin(np.pi / 7), 0])
    x = -np.cos(np.pi / 2)
    y = (-np.cos(np.pi / 3) + x * np.cos(np.pi / 7)) / np.sin(np.pi / 7)
    c = np.array([x, y, np.sqrt(x * x + y * y - 1)])
    J = np.diag([1, 1, -1])
    generateurs = [np.eye(3) - 2 * np.outer(n, J @ n) for n in (a, b, c)]
    vus, file = {}, [a, b, c]
    while file:
        n = file.pop()
        n = n if n[2] > 1e-9 or (abs(n[2]) <= 1e-9 and (n[1], n[0]) > (0, 0)) else -n
        cle = tuple(np.round(n, 5))
        if cle in vus or n[2] > 90:
            continue
        vus[cle] = n
        file += [g @ n for g in generateurs]
    fig = Planche(1800, 1500, (-1.24, 1.24, -1.0333, 1.0333))
    fig.trait(np.cos(TOUR), np.sin(TOUR), 2, 0.9, ferme=True)
    choisi = None
    for n in sorted(vus.values(), key=lambda n: n[2]):
        if abs(n[2]) < 1e-9:
            d = np.array([-n[1], n[0]])
            fig.trait([-d[0], d[0]], [-d[1], d[1]], 1.3, 0.66)
            continue
        centre, rayon = n[:2] / n[2], 1 / n[2]
        # L'arc orthogonal au cercle unité.
        milieu = np.arctan2(-centre[1], -centre[0])
        t = milieu + np.linspace(-1, 1, 160) * np.arctan(1 / rayon)
        arc = centre[0] + rayon * np.cos(t), centre[1] + rayon * np.sin(t)
        fig.trait(*arc, max(0.7, 1.35 - n[2] / 90), 0.62)
        if choisi is None and n[2] > 0.9 and centre[0] > 0.25 and centre[1] > 0:
            choisi = arc
    fig.trait(*choisi, 3.6, 1, "corail")
    fig.save("groupes-anneaux", quality=62)


# ------------------------------------------------------------------ arithmétique


def divisibilite_pgcd():
    """Le crible de Matiyasevich : la corde de (a², a) à (b², -b) coupe l'axe en ab. En corail, les nombres
    qu'aucune corde ne touche, pour a, b >= 2 : les nombres premiers."""
    fig = Planche(1800, 1300, (-3, 103, -10.6, 10.6))
    y = np.linspace(-11, 11, 600)
    for a in range(2, 52):
        for b in range(2, 52):
            if a * b < 104:
                fig.trait([a * a, b * b], [a, -b], 1.1, 0.42)
    fig.trait(y * y, y, 2, 0.9)
    fig.trait([-4, 104], [0, 0], 1.6, 0.8)
    for p in range(2, 104):
        if all(p % d for d in range(2, int(p**0.5) + 1)):
            fig.point(p, 0, 7)
    fig.save("divisibilite-pgcd", quality=62)


# ------------------------------------------------------------------ algèbre linéaire


def calcul_matriciel():
    """Un parallélogramme et ses images par les puissances d'une même matrice : chaque sommet tombe sur un côté
    du précédent. En corail, les images successives d'un sommet."""
    fig = Planche(1800, 1400, (-1.32, 1.32, -1.0267, 1.0267))
    angle = np.radians(3.1)
    r = 1 / (np.cos(angle) + np.sin(angle))
    tourne = r * np.array([[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]])
    p = np.array([[1.28, 0.26], [0.05, 0.98]])
    m = p @ tourne @ np.linalg.inv(p)
    points = p @ np.array([[1, -1, -1, 1], [1, 1, -1, -1]]) * 0.98
    sommets = []
    for k in range(86):
        fig.trait(*points, 1.35, 0.72 - 0.25 * k / 86, ferme=True)
        sommets.append(points[:, 0])
        points = m @ points
    fig.trait(*np.array(sommets).T, 3.6, 1, "corail")
    fig.save("calcul-matriciel", quality=62)


def applications_lineaires():
    """L'image du cube de dimension 7 par une application linéaire de R^7 dans le plan : 448 arêtes. En corail,
    les images des sept vecteurs de la base canonique."""
    fig = Planche(1700, 1400, (-5.35, 5.35, -4.406, 4.406))
    n = 7
    angles = np.pi * (np.arange(n) + 0.5) / n - np.pi / 2
    v = np.stack([np.cos(angles), np.sin(angles)], 1) * 1.72
    centre = v.sum(0) / 2
    sommets = np.array([sum((v[i] for i in range(n) if s >> i & 1), np.zeros(2)) for s in range(1 << n)]) - centre
    for s in range(1 << n):
        for i in range(n):
            if not s >> i & 1:
                fig.trait(*np.stack([sommets[s], sommets[s | 1 << i]], 1), 1.3, 0.6)
    for w in sommets:
        fig.point(*w, 4, "craie", 0.95)
    for i in range(n):
        fig.trait(*np.stack([sommets[0], sommets[1 << i]], 1), 3.6, 1, "corail")
    fig.save("applications-lineaires", quality=62)


def determinants():
    """Les images du cercle unité par les matrices diag(a, 1/a), de déterminant 1 : des ellipses de même aire.
    En corail, le cercle."""
    fig = Planche(1800, 1400, (-3.6, 3.6, -2.8, 2.8))
    for a in np.geomspace(1 / 90, 90, 187):
        # Les plus aplaties se serrent contre les axes : plus pâles, elles n'y font pas de tache.
        fig.trait(a * np.cos(TOUR), np.sin(TOUR) / a, 1.2, max(0.03, 0.52 * min(1, 5 / max(a, 1 / a))), ferme=True)
    fig.trait(np.cos(TOUR), np.sin(TOUR), 3.6, 1, "corail", ferme=True)
    fig.save("determinants", quality=62)


def espaces_euclidiens():
    """Les 15 plans de symétrie de l'icosaèdre découpent la sphère en 120 triangles ; hachurés, les 60 qu'une
    rotation échange, c'est-à-dire de déterminant +1. En corail, la trace d'un de ces plans."""
    fig = Planche(1700, 1500, (-1.2, 1.2, -1.0588, 1.0588))
    x, y = _grille(fig)
    demi = 1 - x * x - y * y
    z = np.sqrt(np.clip(demi, 0, None))
    p = np.stack([x, y, z], -1).reshape(-1, 3)
    phi = (1 + 5**0.5) / 2
    normales = [np.eye(3)[i] for i in range(3)]
    for s in (1, -1):
        for t in (1, -1):
            w = np.array([1, s * phi, t / phi]) / 2
            normales += [np.roll(w, k) for k in range(3)]
    normales = np.array(normales)
    assert len(normales) == 15
    q = np.linalg.qr(np.random.default_rng(5).normal(size=(3, 3)))[0]
    normales = normales @ q
    produits = p @ normales.T
    signe = np.prod(np.sign(produits), 1).reshape(x.shape)
    dedans = demi > 0
    # Les miroirs, d'épaisseur constante à l'écran.
    trait = np.zeros(x.shape)
    for k in range(15):
        g = produits[:, k].reshape(x.shape)
        pente = np.hypot(np.gradient(g, axis=0), np.gradient(g, axis=1)) + 1e-9
        trait = np.maximum(trait, np.clip(1.7 - np.abs(g) / pente + 0.5, 0, 1) * 0.85)
    lumiere = np.clip(p @ np.array([-0.45, 0.55, 0.7]), 0, 1).reshape(x.shape)
    # Dans chaque triangle hachuré, des lignes parallèles à ses côtés : elles suivent les mêmes symétries.
    niveau = np.abs(produits).min(1).reshape(x.shape) / 0.0115
    hachures = _niveaux(niveau, 1.4) * (signe > 0) * (0.42 + 0.5 * lumiere)
    craie = np.maximum(trait, hachures) * dedans
    fig.trait(np.cos(TOUR), np.sin(TOUR), 2, 0.95, ferme=True)
    # Un grand cercle, sa moitié visible.
    n = normales[np.argmin(np.abs(np.abs(normales[:, 2]) - 0.55))]
    u = np.cross(n, [0, 0, 1])
    u /= np.linalg.norm(u)
    v = np.cross(n, u)
    v = v if v[2] > 0 else -v
    t = np.linspace(0, np.pi, 400)
    arc = np.outer(np.cos(t), u) + np.outer(np.sin(t), v)
    fig.trait(arc[:, 0], arc[:, 1], 3.6, 1, "corail")
    fig.save("espaces-euclidiens", quality=62, craie=_moitie(craie))


# ------------------------------------------------------------------ topologie


def espaces_vectoriels_normes():
    """Des sphères de rayon croissant, chacune pour sa norme : p = 1 au centre (des losanges), puis p augmente
    jusqu'à l'infini (le carré). En corail, p = 2 : un cercle."""
    fig = Planche(1700, 1400, (-2.6, 2.6, -2.1412, 2.1412))
    c, s = np.cos(TOUR), np.sin(TOUR)

    def sphere(u):
        # u de 0 à 1 : le rayon croît, et 1/p descend de 1 à 0 après les losanges du centre.
        q = 1 - np.clip((u - 0.32) / 0.68, 0, 1)
        norme = np.maximum(np.abs(c), np.abs(s)) if q < 1e-9 else (np.abs(c) ** (1 / q) + np.abs(s) ** (1 / q)) ** q
        rayon = 0.03 + 1.99 * u
        return rayon * c / norme, rayon * s / norme

    for u in np.concatenate([np.linspace(0, 0.66, 51)[:-1], np.linspace(0.66, 1, 27)[1:]]):
        fig.trait(*sphere(u), 1.3, 0.62, ferme=True)
    fig.trait(*sphere(0.66), 3.6, 1, "corail", ferme=True)
    fig.save("espaces-vectoriels-normes", quality=62)


# ------------------------------------------------------------------ probabilités


def probabilites_conditionnelles():
    """Urne de Pólya : une boule de chaque couleur au départ ; on remet la boule tirée avec une autre de sa
    couleur. La proportion d'une couleur, sur 150 essais. En corail, l'un d'eux."""
    fig = Planche(1800, 1300, (np.log(1.85), np.log(1500), -0.03, 1.03))
    rng = np.random.default_rng(4)
    n = 1500
    temps = np.arange(2, n + 2)
    garde = np.unique(np.round(np.geomspace(1, n, 420)).astype(int) - 1)
    for essai in range(150):
        rouges, chemin = 1, [0.5]
        for t in temps[:-1]:
            rouges += rng.random() < rouges / t
            chemin.append(rouges / (t + 1))
        chemin = np.array(chemin)
        fig.trait(np.log(temps[garde]), chemin[garde], 1.15, 0.44)
        if essai == 11:
            corail = chemin
    fig.trait(np.log(temps[garde]), corail[garde], 3.4, 1, "corail")
    fig.save("probabilites-conditionnelles", quality=62)


def variables_aleatoires_discretes():
    """La probabilité qu'une variable de Poisson de paramètre x vaille k, en fonction de x : une courbe par
    valeur de k, de 0 à 70. En corail, k = 12."""
    from math import lgamma

    fig = Planche(1800, 1300, (0, 40, -0.006, 0.262))
    x = np.linspace(1e-6, 40.5, 3000)
    for k in range(71):
        fig.trait(x, np.exp(k * np.log(x) - x - lgamma(k + 1)), 1.35, 0.66)
    fig.trait(x, np.exp(12 * np.log(x) - x - lgamma(13)), 3.6, 1, "corail")
    fig.save("variables-aleatoires-discretes", quality=62)


def theoremes_limites():
    """La planche de Galton : 900 billes qui dévient à gauche ou à droite à chacune des 40 rangées. En corail,
    la densité normale dont leur répartition s'approche."""
    fig = Planche(1800, 1500, (-21.5, 21.5, -34.7, 1.1333))
    rng = np.random.default_rng(3)
    lignes, billes = 40, 900
    pas = rng.integers(0, 2, (billes, lignes)) * 2 - 1
    x = np.concatenate([np.zeros((billes, 1)), np.cumsum(pas, 1) / 2 * 1.4], 1)
    y = -np.arange(lignes + 1) * 0.55
    for chemin in x:
        fig.trait(chemin, y, 1.2, 0.055)
    for r in range(lignes):
        for k in range(r + 1):
            fig.point((k - r / 2) * 1.4, y[r], 1.6, "craie", 0.5)
    # Les billes tombées, empilées par case.
    fond, unite = -34.2, 0.095
    cases, combien = np.unique(np.round(x[:, -1] / 1.4 * 2).astype(int), return_counts=True)
    for case, m in zip(cases, combien):
        cx = case / 2 * 1.4
        # Un trait pour quatre billes.
        for h in range(0, m, 4):
            fig.trait([cx - 0.52, cx + 0.52], [fond + (h + 2) * unite] * 2, 1.6, 0.7)
    t = np.linspace(-19, 19, 500)
    sigma = np.sqrt(lignes) / 2 * 1.4
    densite = np.exp(-t * t / 2 / sigma**2) / sigma / np.sqrt(2 * np.pi)
    fig.trait(t, fond + densite * billes * 1.4 * unite, 3.6, 1, "corail")
    fig.save("theoremes-limites", quality=62)


def marches_aleatoires():
    """Une marche au hasard sur le quadrillage. En corail, le même trajet sans ses boucles."""
    rng = np.random.default_rng(107)
    pas = np.array([[1, 0], [-1, 0], [0, 1], [0, -1]])[rng.integers(0, 4, 14000)]
    chemin = np.concatenate([[[0, 0]], np.cumsum(pas, 0)])
    bas, haut = chemin.min(0), chemin.max(0)
    centre, taille = (bas + haut) / 2, (haut - bas) + 8
    ratio = 1800 / 1400
    h = max(taille[1], taille[0] / ratio)
    fig = Planche(
        1800, 1400, (centre[0] - h * ratio / 2, centre[0] + h * ratio / 2, centre[1] - h / 2, centre[1] + h / 2)
    )
    aretes = {}
    for a, b in zip(map(tuple, chemin[:-1]), map(tuple, chemin[1:])):
        cle = (min(a, b), max(a, b))
        aretes[cle] = aretes.get(cle, 0) + 1
    for (a, b), m in aretes.items():
        fig.trait([a[0], b[0]], [a[1], b[1]], 1.9, min(0.95, 0.4 + 0.14 * m))
    simple, rang = [], {}
    for point in map(tuple, chemin):
        if point in rang:
            for oublie in simple[rang[point] + 1 :]:
                del rang[oublie]
            del simple[rang[point] + 1 :]
        else:
            rang[point] = len(simple)
            simple.append(point)
    fig.trait(*np.array(simple).T, 3.6, 1, "corail")
    fig.save("marches-aleatoires", quality=62)


def statistique_descriptive():
    """Un nuage de 320 points et, en corail, sa droite des moindres carrés : celle qui rend la plus petite
    possible la somme des carrés des écarts verticaux, tracés ici. Le gros point : le point moyen."""
    fig = Planche(1800, 1300, (-3.3, 3.3, -2.3833, 2.3833))
    rng = np.random.default_rng(8)
    x = np.concatenate([np.linspace(-3.05, 3.05, 200) + rng.normal(size=200) * 0.02, rng.normal(size=120) * 1.1])
    y = 0.48 * x + rng.normal(size=len(x)) * 0.55
    ok = (np.abs(x) < 3.2) & (np.abs(y) < 2.3)
    x, y = x[ok], y[ok]
    a = np.cov(x, y, bias=True)[0, 1] / x.var()
    b = y.mean() - a * x.mean()
    for u, v in zip(x, y):
        fig.trait([u, u], [a * u + b, v], 1.15, 0.6)
        fig.point(u, v, 5, "craie", 0.95)
    t = np.array([-3.25, 3.25])
    fig.trait(t, a * t + b, 4, 1, "corail")
    fig.point(x.mean(), y.mean(), 12)
    fig.save("statistique-descriptive", quality=62)


# ------------------------------------------------------------------ géométrie


def geometrie_plan_espace():
    """L'hyperboloïde à une nappe x² + y² - z² = 1 : par chaque point passent deux droites de la surface.
    En corail, deux d'entre elles, qui se coupent."""
    fig = Planche(1700, 1500, (-3.35, 3.35, -2.956, 2.956))
    haut = np.radians(24)
    ch, sh = np.cos(haut), np.sin(haut)

    def ecran(p):
        x, y, z = p
        return x, y * sh + z * ch * 1.06, -y * ch + z * sh

    z = np.linspace(-1.95, 1.95, 240)

    def droite(t, signe):
        return np.array([np.cos(t) - signe * z * np.sin(t), np.sin(t) + signe * z * np.cos(t), z])

    for signe in (1, -1):
        for t in np.arange(54) * 2 * np.pi / 54:
            x, y, loin = ecran(droite(t, signe))
            fig.segments(x, y, np.clip(0.4 + 0.2 * loin, 0.12, 0.85), 1.3)
    r = np.sqrt(1 + 1.95**2)
    for h in (-1.95, 1.95):
        x, y, _ = ecran(np.array([r * np.cos(TOUR), r * np.sin(TOUR), 0 * TOUR + h]))
        fig.trait(x, y, 1.8, 0.85, ferme=True)
    for t, signe in ((-np.pi / 2 - 0.35, 1), (-np.pi / 2 - 0.35, -1)):
        x, y, _ = ecran(droite(t, signe))
        fig.trait(x[[0, -1]], y[[0, -1]], 3.8, 1, "corail")
    fig.save("geometrie-plan-espace", quality=62)


FIGURES = {
    "nombres-reels": nombres_reels,
    "fonctions-usuelles": fonctions_usuelles,
    "limites-continuite": limites_continuite,
    "derivation": derivation,
    "integrales-generalisees": integrales_generalisees,
    "integrales-a-parametre": integrales_a_parametre,
    "series-numeriques": series_numeriques,
    "series-entieres": series_entieres,
    "suites-series-fonctions": suites_series_fonctions,
    "fonctions-plusieurs-variables": fonctions_plusieurs_variables,
    "integration-lebesgue": integration_lebesgue,
    "analyse-fonctionnelle": analyse_fonctionnelle,
    "nombres-complexes": nombres_complexes,
    "sommes-recurrence": sommes_recurrence,
    "denombrement": denombrement,
    "ensembles-applications": ensembles_applications,
    "groupes-anneaux": groupes_anneaux,
    "divisibilite-pgcd": divisibilite_pgcd,
    "calcul-matriciel": calcul_matriciel,
    "applications-lineaires": applications_lineaires,
    "determinants": determinants,
    "espaces-euclidiens": espaces_euclidiens,
    "espaces-vectoriels-normes": espaces_vectoriels_normes,
    "probabilites-conditionnelles": probabilites_conditionnelles,
    "variables-aleatoires-discretes": variables_aleatoires_discretes,
    "theoremes-limites": theoremes_limites,
    "marches-aleatoires": marches_aleatoires,
    "statistique-descriptive": statistique_descriptive,
    "geometrie-plan-espace": geometrie_plan_espace,
}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name in sys.argv[1:] or FIGURES:
        FIGURES[name]()

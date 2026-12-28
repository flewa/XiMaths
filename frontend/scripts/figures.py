"""Les figures du site : un objet mathématique par chapitre, calculé, jamais dessiné à la main.
Celles des notions sont dans figures_notions.py.

    python scripts/figures.py [nom ...]     (numpy, pycairo, pillow ; moins d'une minute par figure)

Chaque figure donne deux images, avec et sans son corail (<nom>.webp et <nom>-craie.webp), et le
corail en tracés dans src/lib/traces.json : c'est lui que le site dessine sous les yeux du lecteur.

Elles sont faites comme les planches d'un traité : des traits de craie d'épaisseur constante, sans
halo ni dégradé, et un seul élément en corail, celui dont parle la légende. Le fond est noir pur :
la feuille de style le pose en « screen » sur le thème sombre, et l'inverse sur le thème clair.
Les légendes affichées sur le site sont dans src/lib/figures.ts : les garder d'accord avec ce fichier.
"""

import json
import sys
from multiprocessing import Pool
from pathlib import Path

import cairo
import numpy as np
from PIL import Image

RACINE = Path(__file__).resolve().parent.parent
OUT = RACINE / "public" / "planches"
TRACES = RACINE / "src" / "lib" / "traces.json"
# Les 27 droites dans l'espace (un point, une direction), pour la surface qu'on fait tourner.
ESPACE = RACINE / "src" / "lib" / "droites.json"
CRAIE = np.array([236, 231, 219])
CORAIL = np.array([255, 128, 98])


def _simplifie(points, ecart=0.6):
    """Douglas-Peucker : la même ligne brisée à `ecart` pixels près, avec bien moins de points."""
    garde = np.zeros(len(points), bool)
    garde[[0, -1]] = True
    pile = [(0, len(points) - 1)]
    while pile:
        a, b = pile.pop()
        if b - a < 2:
            continue
        p, corde = points[a + 1 : b] - points[a], points[b] - points[a]
        longueur = np.hypot(*corde)
        d = np.abs(p[:, 0] * corde[1] - p[:, 1] * corde[0]) / longueur if longueur > 1e-9 else np.hypot(*p.T)
        k = int(d.argmax())
        if d[k] > ecart:
            garde[a + 1 + k] = True
            pile += [(a, a + 1 + k), (a + 1 + k, b)]
    return points[garde]


class Planche:
    """Deux calques, la craie et le corail, dessinés deux fois trop grands puis réduits."""

    def __init__(self, width, height, box):
        self.w, self.h = width * 2, height * 2
        self.x0, self.x1, self.y0, self.y1 = box
        self.calques = {name: cairo.ImageSurface(cairo.FORMAT_A8, self.w, self.h) for name in ("craie", "corail")}
        self.corail = {"traits": [], "points": []}

    def pixels(self, x, y):
        return (np.asarray(x) - self.x0) / (self.x1 - self.x0) * self.w, (self.y1 - np.asarray(y)) / (
            self.y1 - self.y0
        ) * self.h

    def trait(self, x, y, largeur=1.3, force=0.5, calque="craie", ferme=False):
        """Une ligne brisée. `largeur` en pixels de l'image finale, `force` : l'opacité de la craie."""
        c = cairo.Context(self.calques[calque])
        c.set_line_width(largeur * 2)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_source_rgba(0, 0, 0, force)
        u, v = self.pixels(x, y)
        if calque == "corail":
            points = _simplifie(np.stack([u, v], 1) / 2).round().astype(int)
            d = "M" + "L".join(f"{p} {q}" for p, q in points) + ("Z" if ferme else "")
            self.corail["largeur"] = largeur
            self.corail["traits"].append({"d": d})
        c.move_to(u[0], v[0])
        for p, q in zip(u[1:], v[1:]):
            c.line_to(p, q)
        if ferme:
            c.close_path()
        c.stroke()

    def segments(self, x, y, force, largeur=1.3, calque="craie"):
        """La même ligne, mais dont l'opacité change en chemin."""
        c = cairo.Context(self.calques[calque])
        c.set_line_width(largeur * 2)
        u, v = self.pixels(x, y)
        for i in range(len(u) - 1):
            c.set_source_rgba(0, 0, 0, force[i])
            c.move_to(u[i], v[i])
            c.line_to(u[i + 1], v[i + 1])
            c.stroke()

    def point(self, x, y, rayon, calque="corail", force=1):
        c = cairo.Context(self.calques[calque])
        c.set_source_rgba(0, 0, 0, force)
        u, v = self.pixels(x, y)
        if calque == "corail":
            self.corail["points"].append([round(float(u) / 2), round(float(v) / 2), rayon])
        c.arc(float(u), float(v), rayon * 2, 0, 2 * np.pi)
        c.fill()

    def lire(self, calque):
        surface = self.calques[calque]
        surface.flush()
        data = np.ndarray((self.h, surface.get_stride()), np.uint8, surface.get_data())[:, : self.w]
        return data.astype(np.float32) / 255

    def save(self, name, craie=None, quality=74, fichier=None):
        """`fichier` : le nom des images si ce n'est pas celui du chapitre (voir lib/figures.ts)."""

        def moitie(a):
            return (a[::2, ::2] + a[1::2, ::2] + a[::2, 1::2] + a[1::2, 1::2]) / 4

        c = moitie(self.lire("craie"))
        if craie is not None:
            c = 1 - (1 - c) * (1 - craie)
        k = moitie(self.lire("corail"))[..., None]
        for suite, part in (("", k), ("-craie", 0 * k)):
            rgb = c[..., None] * CRAIE * (1 - part) + CORAIL * part
            path = OUT / f"{fichier or name}{suite}.webp"
            Image.fromarray(np.clip(rgb + 0.5, 0, 255).astype("uint8")).save(path, quality=quality, method=6)
            print(path.name, path.stat().st_size // 1024, "Ko", flush=True)
        traces = json.loads(TRACES.read_text()) if TRACES.exists() else {}
        traces[name] = {key: value for key, value in self.corail.items() if value}
        TRACES.write_text(json.dumps(dict(sorted(traces.items())), separators=(",", ":")) + "\n")


# ------------------------------------------------------------------ la surface de Clebsch


def _clebsch(x, y, z):
    return (
        81 * (x**3 + y**3 + z**3)
        - 189 * (x * x * y + x * x * z + y * y * x + y * y * z + z * z * x + z * z * y)
        + 54 * x * y * z
        + 126 * (x * y + x * z + y * z)
        - 9 * (x * x + y * y + z * z)
        - 9 * (x + y + z)
        + 1
    )


def _droites():
    """Les 27 droites de la surface, trouvées par Newton puis dédoublonnées : (point, direction)."""
    rng = np.random.default_rng(1)
    t = np.array([-1.0, 0, 1, 2])
    trouvees = []
    for _ in range(6000):
        q = np.linalg.qr(rng.normal(size=(3, 3)))[0]
        u = rng.normal(size=4) * 0.6

        def g(u):
            p = q[0] * u[0] + q[1] * u[1] + t[:, None] * (q[2] + q[0] * u[2] + q[1] * u[3])
            return _clebsch(*p.T)

        for _ in range(40):
            r = g(u)
            if not np.isfinite(r).all() or np.abs(u).max() > 1e3:
                break
            jac = np.stack([(g(u + e) - g(u - e)) / 2e-6 for e in np.eye(4) * 1e-6], 1)
            try:
                pas = np.linalg.solve(jac, r)
            except np.linalg.LinAlgError:
                break
            u = u - pas
            if np.abs(pas).max() < 1e-12:
                break
        if not np.isfinite(u).all() or np.abs(u).max() > 50 or np.abs(g(u)).max() > 1e-6:
            continue
        d = q[2] + q[0] * u[2] + q[1] * u[3]
        d /= np.linalg.norm(d)
        p = q[0] * u[0] + q[1] * u[1]
        p = p - d * (p @ d)
        if all(np.linalg.norm(p - a) + min(np.linalg.norm(d - b), np.linalg.norm(d + b)) > 1e-3 for a, b in trouvees):
            trouvees.append((p, d))
        if len(trouvees) == 27:
            break
    return trouvees


def _repere(azimut, hauteur):
    """La caméra : l'axe de symétrie (1, 1, 1) de la surface est vertical."""
    axe = np.ones(3) / 3**0.5
    e1 = np.array([1, -1, 0]) / 2**0.5
    e2 = np.cross(axe, e1)
    a, h = np.radians(azimut), np.radians(hauteur)
    vers = (np.cos(a) * e1 + np.sin(a) * e2) * np.cos(h) + axe * np.sin(h)
    droite = np.cross(axe, vers)
    droite /= np.linalg.norm(droite)
    return droite, np.cross(vers, droite), vers


CLEBSCH = {"azimut": 15, "hauteur": 45, "rayon": 2.05, "pas": 0.054}


def _bande(args):
    """Quelques lignes de l'image : le premier point de la surface vu depuis chaque pixel."""
    v, u, droite, haut, vers, rayon = args
    gu, gv = np.meshgrid(u, v)
    o = gu[..., None] * droite + gv[..., None] * haut
    demi = rayon**2 - gu**2 - gv**2
    dedans = demi > 0
    profondeur = np.full(gu.shape, np.nan)
    if not dedans.any():
        return profondeur
    o, s = o[dedans], np.sqrt(demi[dedans])
    # Le long d'un rayon, l'équation est un polynôme de degré 3 : quatre valeurs le déterminent.
    n = 64
    valeurs = np.stack([_clebsch(*(o + (t * s)[:, None] * vers).T) for t in (1.0, 1 / 3, -1 / 3, -1.0)], 1)
    coef = np.linalg.solve(np.vander([1.0, 1 / 3, -1 / 3, -1.0], 4), valeurs.T).T
    ts = np.linspace(1, -1, n)
    poly = coef @ np.vander(ts, 4).T
    change = np.signbit(poly[:, 1:]) != np.signbit(poly[:, :-1])
    touche = change.any(1)
    k = change.argmax(1)
    a, b = ts[k], ts[k + 1]
    f = lambda t: ((coef[:, 0] * t + coef[:, 1]) * t + coef[:, 2]) * t + coef[:, 3]
    fa = np.signbit(f(a))
    for _ in range(30):
        m = (a + b) / 2
        meme = np.signbit(f(m)) == fa
        a, b = np.where(meme, m, a), np.where(meme, b, m)
    profondeur[dedans] = np.where(touche, a * s, np.nan)
    return profondeur


def accueil():
    """Surface cubique de Clebsch, coupée par une boule, gravée par ses lignes de niveau ; ses 27 droites."""
    fig = Planche(2200, 1900, (-2.55, 2.55, -2.2, 2.2))
    droite, haut, vers = _repere(CLEBSCH["azimut"], CLEBSCH["hauteur"])
    rayon = CLEBSCH["rayon"]
    u = fig.x0 + (np.arange(fig.w) + 0.5) / fig.w * (fig.x1 - fig.x0)
    v = fig.y1 - (np.arange(fig.h) + 0.5) / fig.h * (fig.y1 - fig.y0)
    with Pool(4) as pool:
        z = np.concatenate(list(pool.imap(_bande, [(b, u, droite, haut, vers, rayon) for b in np.array_split(v, 76)])))
    gu, gv = np.meshgrid(u, v)
    points = gu[..., None] * droite + gv[..., None] * haut + np.nan_to_num(z)[..., None] * vers
    x, y, w = np.moveaxis(points, -1, 0)
    normale = np.stack(
        [
            243 * a * a - 378 * a * (b + c) - 189 * (b * b + c * c) + 54 * b * c + 126 * (b + c) - 18 * a - 9
            for a, b, c in ((x, y, w), (y, x, w), (w, x, y))
        ],
        -1,
    )
    normale /= np.linalg.norm(normale, axis=-1, keepdims=True) + 1e-9
    face = normale @ vers
    normale *= np.sign(face)[..., None]
    lumiere = np.clip(normale @ (0.62 * vers - 0.5 * droite + 0.6 * haut), 0, 1)
    # Les lignes de niveau de la hauteur, plus épaisses là où la lumière tombe.
    niveau = points @ (np.ones(3) / 3**0.5) / CLEBSCH["pas"]
    du = np.gradient(niveau, axis=1)
    dv = np.gradient(niveau, axis=0)
    pente = np.hypot(du, dv) + 1e-6
    ecart = np.abs(niveau - np.round(niveau)) / pente
    largeur = np.minimum(1.0 + 7.5 * lumiere**1.6, 0.66 / pente)
    craie = np.clip(largeur / 2 - ecart + 0.5, 0, 1) * (0.42 + 0.5 * lumiere)
    craie[np.isnan(z)] = 0
    # Le contour : là où la surface s'arrête, ou passe derrière elle-même.
    plein = np.nan_to_num(z, nan=-9.0)
    saut = np.zeros_like(plein, bool)
    for axe in (0, 1):
        d = np.abs(np.diff(plein, axis=axe)) > 0.05
        saut |= np.pad(d, [(0, 1), (0, 0)] if axe == 0 else [(0, 0), (0, 1)])
    saut = saut | np.roll(saut, 1, 0) | np.roll(saut, 1, 1)
    craie = np.maximum(craie, saut * 0.8).astype(np.float32)
    craie = (craie[::2, ::2] + craie[1::2, ::2] + craie[::2, 1::2] + craie[1::2, 1::2]) / 4
    droites = _droites()
    assert len(droites) == 27, len(droites)
    # Tirées en éventail, dans l'ordre de leurs angles ; chacune de bas en haut.
    droites = [(p, d if d @ haut > 0 else -d) for p, d in droites]
    droites.sort(key=lambda droite_: np.arctan2(droite_[1] @ haut, droite_[1] @ droite))
    ESPACE.write_text(json.dumps([[round(float(c), 5) for c in (*p, *d)] for p, d in droites], separators=(",", ":")) + "\n")
    for numero, (p, d) in enumerate(droites):
        t = np.linspace(-6, 6, 9000)
        q = p + t[:, None] * d
        ok = np.linalg.norm(q, axis=1) < rayon
        q = q[ok]
        if len(q) < 2:
            continue
        a, b, c = q @ droite, q @ haut, q @ vers
        i = np.clip(((fig.y1 - b) / (fig.y1 - fig.y0) * fig.h).astype(int), 0, fig.h - 1)
        j = np.clip(((a - fig.x0) / (fig.x1 - fig.x0) * fig.w).astype(int), 0, fig.w - 1)
        vu = c > np.nan_to_num(z[i, j], nan=-9) - 0.03
        # Un morceau visible commence quand la droite sort de derrière la surface.
        morceaux = _morceaux(vu)
        premier, dernier = morceaux[0][0], morceaux[-1][1]
        for debut, fin in morceaux:
            fig.trait(a[debut:fin], b[debut:fin], 3.2, 1, "corail")
            part = [(i - premier) / (dernier - premier) for i in (debut, fin)]
            fig.corail["traits"][-1] |= {"rang": numero, "de": round(part[0], 3), "a": round(part[1], 3)}
    fig.save("accueil", craie)


def _morceaux(vrai):
    """Les plages d'indices où `vrai` est vrai, si elles sont assez longues pour se voir."""
    bords = np.flatnonzero(np.diff(np.concatenate([[0], vrai.astype(int), [0]])))
    return [(a, b) for a, b in zip(bords[::2], bords[1::2]) if b - a > 12]


# ------------------------------------------------------------------ une planche par chapitre


def analyse():
    """Portrait de phase du pendule amorti : x'' = -sin x - 0,1 x'."""
    fig = Planche(2200, 1500, (-7.4, 7.4, -3.3, 3.3))
    x = np.concatenate([np.linspace(-14, 7.6, 60), np.linspace(-7.6, 14, 60)])
    v = np.repeat([3.35, -3.35], 60)
    dt = 0.02
    f = lambda x, v: -np.sin(x) - 0.1 * v
    chemin = [(x, v)]
    for _ in range(2750):
        k1x, k1v = v, f(x, v)
        k2x, k2v = v + dt / 2 * k1v, f(x + dt / 2 * k1x, v + dt / 2 * k1v)
        k3x, k3v = v + dt / 2 * k2v, f(x + dt / 2 * k2x, v + dt / 2 * k2v)
        k4x, k4v = v + dt * k3v, f(x + dt * k3x, v + dt * k3v)
        x, v = x + dt / 6 * (k1x + 2 * k2x + 2 * k3x + k4x), v + dt / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
        chemin.append((x, v))
    xs, vs = np.array(chemin).transpose(1, 0, 2)
    for i in range(120):
        # On s'arrête près du puits : les tours y seraient trop serrés pour se distinguer.
        energie = vs[:, i] ** 2 / 2 + 1 - np.cos(xs[:, i])
        fin = np.argmax(energie < 0.05) or len(xs)
        fig.trait(xs[:fin, i], vs[:fin, i], 1.3, 0.5)
    # Celle qui passe au plus près d'un col avant de retomber dans le puits de droite.
    fins = xs[-1]
    candidates = [i for i in range(60) if abs(fins[i] - 2 * np.pi) < 0.5]
    i = candidates[len(candidates) // 3]
    fig.trait(xs[:, i], vs[:, i], 3.6, 1, "corail")
    fig.save("analyse")


def _littlewood(chunk):
    degree, start, stop = chunk
    bits = (np.arange(start, stop)[:, None] >> np.arange(degree)) & 1
    companion = np.zeros((stop - start, degree, degree))
    companion[:, 1:, :-1] = np.eye(degree - 1)
    companion[:, :, -1] = 1.0 - 2 * bits
    return np.linalg.eigvals(companion).ravel()


def algebre():
    """Racines des 8192 polynômes unitaires de degré 13 à coefficients dans {-1, 1} ; celles d'un seul."""
    fig = Planche(2000, 1600, (-1.95, 1.95, -1.56, 1.56))
    z = np.sort_complex(_littlewood((13, 0, 1 << 13)).reshape(-1, 13))
    # Sans les racines réelles, qui traceraient un trait plein.
    for w in z[np.abs(z.imag) > 1e-9]:
        fig.point(w.real, w.imag, 1.55, "craie", 0.62)
    for w in z[2741]:
        fig.point(w.real, w.imag, 10.5)
    fig.save("algebre")


# Les deux coefficients qui varient.
LINEAR_ENTRIES = (4, 6, 0, 0)


def _matrices(a, b):
    m = np.repeat(np.random.default_rng(14).choice([-1, 0, 1], (7, 7)).astype(complex)[None], len(a), 0)
    i, j, p, q = LINEAR_ENTRIES
    m[:, i, j], m[:, p, q] = 2 * np.exp(1j * a), 2 * np.exp(1j * b)
    return m


def _spectra(b):
    """Les sept valeurs propres quand le premier coefficient fait un tour, suivies une à une."""
    a = np.linspace(0, 4 * np.pi, 4801)
    z = np.linalg.eigvals(_matrices(a, np.full(a.size, b)))
    for k in range(1, len(z)):
        reste = list(range(7))
        ordre = []
        for w in z[k - 1]:
            i = min(reste, key=lambda i: abs(z[k, i] - w))
            reste.remove(i)
            ordre.append(i)
        z[k] = z[k, ordre]
    return z


def algebre_lineaire():
    """Valeurs propres d'une matrice 7 x 7 dont deux coefficients parcourent le cercle de rayon 2."""
    fig = Planche(2200, 1700, (-3.7, 3.7, -2.86, 2.86))
    with Pool(4) as pool:
        courbes = pool.map(_spectra, np.linspace(0, 2 * np.pi, 56, endpoint=False), chunksize=2)
    for k, z in enumerate(courbes):
        for i in range(7):
            fig.trait(z[:, i].real, z[:, i].imag, 1.2, 0.4)
            if k == 9:
                fig.trait(z[:, i].real, z[:, i].imag, 3.2, 1, "corail")
    fig.save("algebre-lineaire")


def topologie():
    """Fibration de Hopf : des cercles deux à deux enlacés, en projection stéréographique."""
    fig = Planche(2200, 1900, (-3.3, 3.3, -2.85, 2.85))
    t = np.linspace(0, 4 * np.pi, 420)
    cz, sz = np.cos(1.05), np.sin(1.05)

    def fibre(hauteur, phi):
        a, b = np.cos(np.arccos(hauteur) / 2), np.sin(np.arccos(hauteur) / 2)
        x1, x2 = a * np.cos((t + phi) / 2), a * np.sin((t + phi) / 2)
        x3, x4 = b * np.cos((t - phi) / 2), b * np.sin((t - phi) / 2)
        x, y, z = np.array([x1, x2, x3]) / (1 - x4)
        travers = z * 0.94 - x * 0.34
        return x * 0.94 + z * 0.34, y * cz + travers * sz, travers * cz - y * sz

    for hauteur, n in ((-0.55, 64), (0.1, 64), (0.62, 64)):
        for phi in np.arange(n) * 2 * np.pi / n:
            x, y, loin = fibre(hauteur, phi)
            # Ce qui est derrière s'efface un peu : on lit le relief.
            fig.segments(x, y, np.clip(0.44 + 0.18 * loin, 0.14, 0.85), 1.35)
    for hauteur, phi in ((0.1, 0.35), (0.1, 2.3)):
        x, y, _ = fibre(hauteur, phi)
        fig.trait(x, y, 4, 1, "corail")
    fig.save("topologie")


def probabilites():
    """La densité normale dans le plan, vue de biais et gravée par 72 coupes : chacune cache ce qui est
    derrière elle, et le trait s'épaissit du côté éclairé. En corail, la coupe par le sommet."""
    fig = Planche(2200, 1400, (-4.6, 4.6, -1.96, 3.895))
    hauteur, variance, rayon, biais = 2.7, 0.92, 4.1, np.radians(20)
    c = cairo.Context(fig.calques["craie"])
    for y in np.linspace(rayon, -rayon, 73)[1:-1]:
        x = np.linspace(-1, 1, 1201) * np.sqrt(rayon**2 - y * y)
        z = hauteur * np.exp(-(x * x + y * y) / 2 / variance)
        v = y * np.sin(biais) + z * np.cos(biais)
        p, q = fig.pixels(x, v)
        c.set_operator(cairo.OPERATOR_CLEAR)
        c.move_to(p[0], fig.h)
        for point in zip(p, q):
            c.line_to(*point)
        c.line_to(p[-1], fig.h)
        c.fill()
        c.set_operator(cairo.OPERATOR_OVER)
        # La lumière vient de la droite, un peu de face ; la gravure s'efface vers le bord du disque.
        gx, gy = x / variance * z, y / variance * z
        jour = np.clip((0.62 * gx - 0.45 * gy + 0.55) / np.sqrt(1 + gx**2 + gy**2), 0, 1)
        bord = np.clip((rayon - np.hypot(x, y)) / 1.5, 0, 1)
        bord = bord * bord * (3 - 2 * bord)
        for k in range(0, 1200, 4):
            c.set_line_width(2 * (0.75 + 1.25 * jour[k + 2]))
            c.set_source_rgba(0, 0, 0, (0.34 + 0.6 * jour[k + 2]) * bord[k + 2])
            c.move_to(p[k], q[k])
            for m in range(k + 1, k + 5):
                c.line_to(p[m], q[m])
            c.stroke()
        # Rien n'est devant la coupe par le sommet : elle reste entière.
        if abs(y) < 1e-9:
            milieu = np.abs(x) < 3.6
            coupe = x[milieu], v[milieu]
    fig.trait(*coupe, 4, 1, "corail")
    fig.save("probabilites", quality=70, fichier="cloche")


def arithmetique():
    """Table de 8 modulo 900 : un cercle gradué, et une corde de k à 8k. L'enveloppe a 7 pointes."""
    fig = Planche(1600, 1600, (-1.04, 1.04, -1.04, 1.04))
    n, m = 900, 8
    p = np.exp(2j * np.pi * np.arange(n) / n)
    for k in range(n):
        z = p[[k, m * k % n]]
        fig.trait(z.real, z.imag, 1.1, 0.34)
    fig.trait(p.real, p.imag, 1.6, 0.7, ferme=True)
    suite, k = [1], 1
    while (k := m * k % n) not in suite:
        suite.append(k)
    z = p[suite + [k]]
    fig.trait(z.real, z.imag, 3, 1, "corail")
    fig.save("arithmetique", quality=68)


def geometrie():
    """Normales à une ellipse : leur enveloppe est la développée, avec ses quatre rebroussements."""
    fig = Planche(2200, 1700, (-3.3, 3.3, -2.55, 2.55))
    a, b = 1.9, 1.2
    for s in np.arange(220) * 2 * np.pi / 220:
        n = np.array([np.cos(s) / a, np.sin(s) / b])
        n /= np.linalg.norm(n)
        fig.trait([a * np.cos(s), a * np.cos(s) - 4.6 * n[0]], [b * np.sin(s), b * np.sin(s) - 4.6 * n[1]], 1.1, 0.4)
    s = np.linspace(0, 2 * np.pi, 1200)
    fig.trait(a * np.cos(s), b * np.sin(s), 2.4, 0.95, ferme=True)
    fig.trait((a * a - b * b) / a * np.cos(s) ** 3, (b * b - a * a) / b * np.sin(s) ** 3, 3.6, 1, "corail", ferme=True)
    fig.save("geometrie")


# ------------------------------------------------------------------ quatre notions d'analyse


def suites():
    """Diagramme de bifurcation de u_{n+1} = r u_n (1 - u_n), pour r de 2,8 à 4 : au-dessus de chaque r,
    les valeurs que la suite continue de prendre. En corail, le point fixe 1 - 1/r."""
    fig = Planche(2200, 1500, (2.8, 4.0, -0.03, 1.03))
    r = np.linspace(2.8, 4.0, fig.w)
    u = np.full(fig.w, 0.5)
    for _ in range(1200):
        u = r * u * (1 - u)
    compte = np.zeros((fig.h, fig.w), np.float32)
    colonnes = np.arange(fig.w)
    for _ in range(2600):
        u = r * u * (1 - u)
        compte[fig.pixels(r, u)[1].astype(int), colonnes] += 1
    petit = (compte[::2, ::2] + compte[1::2, ::2] + compte[::2, 1::2] + compte[1::2, 1::2]) / 4
    # Là où la suite n'a que quelques valeurs, tout tombe au même endroit : on borne.
    craie = np.clip(petit / 3.2, 0, 1) ** 0.62 * 0.9
    x = np.linspace(2.8, 4.0, 300)
    fig.trait(x, 1 - 1 / x, 3.6, 1, "corail")
    fig.save("suites", craie=craie, quality=62)


def fonctions():
    """Les polynômes de Taylor du sinus en 0, de degré 1 à 61 : chacun le suit un peu plus loin."""
    fig = Planche(2200, 1500, (-25, 25, -5.2, 5.2))
    x = np.linspace(-25.5, 25.5, 6000)
    terme, somme = x.copy(), x.copy()
    for k in range(31):
        visible = np.abs(somme) < 6
        for a, b in _morceaux(visible):
            fig.trait(x[a:b], somme[a:b], 1.5, 0.62)
        terme = -terme * x * x / ((2 * k + 2) * (2 * k + 3))
        somme = somme + terme
    fig.trait(x, np.sin(x), 3.6, 1, "corail")
    fig.save("fonctions")


def series():
    """Les sommes partielles de la série de Fourier d'un créneau, une coupe par somme, la première devant."""
    fig = Planche(2200, 1500, (-4.75, 4.75, -1.9, 4.65))
    x = np.linspace(-4.71, 4.71, 2400)
    sommes = np.cumsum([4 / np.pi * np.sin((2 * k + 1) * x) / (2 * k + 1) for k in range(56)], 0)
    c = cairo.Context(fig.calques["craie"])
    for n in range(55, -1, -1):
        p, q = fig.pixels(x, sommes[n] + 0.054 * n)
        c.set_operator(cairo.OPERATOR_CLEAR)
        c.move_to(p[0], fig.h)
        for point in zip(p, q):
            c.line_to(*point)
        c.line_to(p[-1], fig.h)
        c.fill()
        c.set_operator(cairo.OPERATOR_OVER)
        c.set_line_width(2 * 1.5)
        c.set_source_rgba(0, 0, 0, 0.78 - 0.4 * n / 55)
        c.move_to(p[0], q[0])
        for point in zip(p[1:], q[1:]):
            c.line_to(*point)
        c.stroke()
    fig.trait(x, sommes[0], 4, 1, "corail")
    fig.save("series")


def integrales():
    """Les cercles osculateurs de la spirale de Cornu, t -> (intégrale de cos u², intégrale de sin u²) :
    deux cercles d'une même branche ne se coupent jamais."""
    fig = Planche(2200, 1700, (-1.62, 1.62, -1.252, 1.252))
    t = np.linspace(0, 5.6, 40001)
    dt = t[1] - t[0]
    cumul = lambda f: np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) / 2) * dt])
    cx, cy = cumul(np.cos(t * t)), cumul(np.sin(t * t))
    tour = np.linspace(0, 2 * np.pi, 720)
    # Des rayons en progression géométrique : les cercles se serrent régulièrement.
    for rayon in np.geomspace(1.9, 0.1, 58):
        i = int(round(1 / (2 * rayon) / dt))
        ox, oy = cx[i] - rayon * np.sin(t[i] ** 2), cy[i] + rayon * np.cos(t[i] ** 2)
        for signe in (1, -1):
            fig.trait(signe * (ox + rayon * np.cos(tour)), signe * (oy + rayon * np.sin(tour)), 1.2, 0.46, ferme=True)
    pas = slice(None, None, 40)
    x = np.concatenate([-cx[pas][::-1], cx[pas][1:]])
    y = np.concatenate([-cy[pas][::-1], cy[pas][1:]])
    fig.trait(x, y, 3.4, 1, "corail")
    fig.save("integrales")


FIGURES = {
    "accueil": accueil,
    "analyse": analyse,
    "algebre": algebre,
    "algebre-lineaire": algebre_lineaire,
    "topologie": topologie,
    "probabilites": probabilites,
    "arithmetique": arithmetique,
    "geometrie": geometrie,
    "suites": suites,
    "fonctions": fonctions,
    "series": series,
    "integrales": integrales,
}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name in sys.argv[1:] or FIGURES:
        FIGURES[name]()

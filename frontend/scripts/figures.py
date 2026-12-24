"""Les figures du site : un objet mathématique par chapitre, calculé, jamais dessiné à la main.

    python scripts/figures.py [nom ...]        (numpy et pillow ; environ une minute par figure)

Chaque figure est une densité : on calcule des dizaines de millions de points, on compte combien
tombent dans chaque pixel, et le logarithme de ce compte donne la lumière. Le fond est noir pur :
la feuille de style la pose en « screen » sur le thème sombre, et l'inverse sur le thème clair.
Les légendes affichées sur le site sont dans src/lib/figures.ts : les garder d'accord avec ce fichier.
"""

import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from PIL import Image

OUT = Path(__file__).resolve().parent.parent / "public" / "figures"
# Du presque noir au corail, puis à la craie là où tout se croise.
STOPS = [(0, (0, 0, 0)), (0.25, (46, 16, 28)), (0.55, (190, 62, 54)), (0.8, (247, 150, 110)), (1, (255, 236, 205))]


class Density:
    def __init__(self, width, height, box):
        self.w, self.h = width * 2, height * 2
        self.x0, self.x1, self.y0, self.y1 = box
        self.count = np.zeros(self.w * self.h, dtype=np.float64)

    def add(self, x, y, weight=None):
        u = (x - self.x0) / (self.x1 - self.x0) * self.w
        v = (self.y1 - y) / (self.y1 - self.y0) * self.h
        ok = np.isfinite(u) & np.isfinite(v)
        ok &= (u >= 0) & (u < self.w) & (v >= 0) & (v < self.h)
        index = v[ok].astype(np.int64) * self.w + u[ok].astype(np.int64)
        self.count += np.bincount(index, None if weight is None else weight[ok], minlength=self.w * self.h)

    def save(self, name, gamma=1.35, top=0.9995, quality=72):
        # Deux points de calcul par pixel dans chaque sens, moyennés : des traits sans escaliers.
        c = self.count.reshape(self.h, self.w)
        c = (c[::2, ::2] + c[1::2, ::2] + c[::2, 1::2] + c[1::2, 1::2]) / 4
        light = np.log1p(c)
        light = np.clip(light / np.quantile(light[light > 0], top), 0, 1) ** gamma
        rgb = np.stack([np.interp(light, [s for s, _ in STOPS], [col[k] for _, col in STOPS]) for k in range(3)], -1)
        path = OUT / f"{name}.webp"
        Image.fromarray(rgb.astype("uint8")).save(path, quality=quality, method=6)
        print(name, path.stat().st_size // 1024, "Ko", flush=True)


def accueil():
    """Attracteur de Clifford : x' = sin(ay) + c cos(ax), y' = sin(bx) + d cos(by)."""
    a, b, c, d = -1.7, 1.3, -0.1, -1.21
    fig = Density(2200, 1900, (-1.16, 1.16, -2.28, 2.28))
    rng = np.random.default_rng(1)
    x, y = rng.uniform(-1, 1, (2, 400_000))
    for i in range(330):
        x, y = np.sin(a * y) + c * np.cos(a * x), np.sin(b * x) + d * np.cos(b * y)
        if i >= 15:
            fig.add(x, -y)
    fig.save("accueil", gamma=1.1)


def analyse():
    """Portrait de phase du pendule amorti : x'' = -sin x - 0,1 x'."""
    fig = Density(2200, 1500, (-7.4, 7.4, -3.3, 3.3))
    rng = np.random.default_rng(2)
    # 120 trajectoires, chacune un peu épaissie : elles franchissent des tours, puis tombent dans un puits.
    start = np.concatenate([np.linspace(-14, 7.6, 60), np.linspace(-7.6, 14, 60)])
    x = np.repeat(start, 220) + rng.normal(0, 0.035, start.size * 220)
    v = np.repeat(np.repeat([3.35, -3.35], 60), 220)
    dt = 0.01
    f = lambda x, v: -np.sin(x) - 0.1 * v
    for _ in range(5500):
        k1x, k1v = v, f(x, v)
        k2x, k2v = v + dt / 2 * k1v, f(x + dt / 2 * k1x, v + dt / 2 * k1v)
        s = rng.random(x.size) * dt
        fig.add(x + s * k2x, v + s * k2v)
        x, v = x + dt * k2x, v + dt * k2v
    fig.save("analyse", gamma=1.25)


def _littlewood(chunk):
    degree, start, stop = chunk
    bits = (np.arange(start, stop)[:, None] >> np.arange(degree)) & 1
    companion = np.zeros((stop - start, degree, degree))
    companion[:, 1:, :-1] = np.eye(degree - 1)
    companion[:, :, -1] = 1.0 - 2 * bits
    return np.linalg.eigvals(companion).ravel()


def algebre():
    """Racines de tous les polynômes unitaires de degré 16 à coefficients dans {-1, 1}."""
    fig = Density(2000, 1600, (0, 1.65, 0.02, 1.34))
    with Pool(4) as pool:
        for z in pool.imap_unordered(_littlewood, [(16, k, k + 2048) for k in range(0, 1 << 16, 2048)]):
            # Sans les racines réelles, qui traceraient un trait plein ; -z est racine quand z l'est.
            z = z[np.abs(z.imag) > 0.02]
            for s in (z, -z):
                fig.add(s.real, np.abs(s.imag))
    fig.save("algebre", gamma=0.8, top=0.9985)


# Les deux coefficients qui varient.
LINEAR_ENTRIES = (4, 6, 0, 0)


def _spectra(seed):
    rng = np.random.default_rng(seed)
    base = np.random.default_rng(14).choice([-1, 0, 1], (7, 7)).astype(complex)
    i, j, p, q = LINEAR_ENTRIES
    m = np.repeat(base[None], 60_000, 0)
    m[:, i, j] = np.exp(2j * np.pi * rng.random(60_000)) * 2
    m[:, p, q] = np.exp(2j * np.pi * rng.random(60_000)) * 2
    return np.linalg.eigvals(m).ravel()


def algebre_lineaire():
    """Valeurs propres d'une matrice 7 x 7 dont deux coefficients parcourent le cercle de rayon 2."""
    fig = Density(2200, 1700, (-3.7, 3.7, -2.86, 2.86))
    with Pool(4) as pool:
        for z in pool.imap_unordered(_spectra, range(60)):
            fig.add(z.real, z.imag)
    fig.save("algebre-lineaire", gamma=1.05)


def topologie():
    """Fibration de Hopf : des cercles deux à deux enlacés, en projection stéréographique."""
    fig = Density(2200, 1900, (-3.3, 3.3, -2.85, 2.85))
    rng = np.random.default_rng(4)
    for height in (-0.55, 0.1, 0.62):
        for _ in range(26):
            phi = rng.integers(0, 90, 450_000) * 2 * np.pi / 90
            t = rng.random(450_000) * 4 * np.pi
            theta = np.arccos(height)
            a, b = np.cos(theta / 2), np.sin(theta / 2)
            x1, x2 = a * np.cos((t + phi) / 2), a * np.sin((t + phi) / 2)
            x3, x4 = b * np.cos((t - phi) / 2), b * np.sin((t - phi) / 2)
            k = 1 / (1 - x4)
            x, y, z = x1 * k, x2 * k, x3 * k
            cz, sz = np.cos(1.05), np.sin(1.05)
            fig.add(x * 0.94 + z * 0.34, (y * cz + (z * 0.94 - x * 0.34) * sz))
    fig.save("topologie", gamma=1.25)


def probabilites():
    """Marches aléatoires sur Z : 260 trajectoires de 900 pas, parties de 0."""
    fig = Density(2200, 1500, (0, 900, -85, 85))
    rng = np.random.default_rng(5)
    walk = np.concatenate([np.zeros((260, 1)), rng.choice([-1.0, 1.0], (260, 900)).cumsum(1)], 1)
    steps = np.arange(900)
    for s in rng.random((180, 1)):
        fig.add(np.tile(steps + s, 260), (walk[:, :-1] * (1 - s) + walk[:, 1:] * s).ravel())
    fig.save("probabilites", gamma=1.4, quality=60)


def arithmetique():
    """Table de 8 modulo 900 : un cercle gradué, et une corde de k à 8k. L'enveloppe a 7 pointes."""
    fig = Density(1600, 1600, (-1.04, 1.04, -1.04, 1.04))
    rng = np.random.default_rng(6)
    n, m = 900, 8
    for _ in range(60):
        k = rng.integers(0, n, 500_000)
        t = rng.random(500_000)
        p, q = np.exp(2j * np.pi * k / n), np.exp(2j * np.pi * (m * k % n) / n)
        z = p * (1 - t) + q * t
        # À densité constante le long de la corde, quelle que soit sa longueur.
        fig.add(z.real, z.imag, np.abs(p - q))
    fig.save("arithmetique", gamma=1.6, quality=60)


def geometrie():
    """Normales à une ellipse : leur enveloppe est la développée, avec ses quatre rebroussements."""
    fig = Density(2200, 1700, (-3.3, 3.3, -2.55, 2.55))
    rng = np.random.default_rng(7)
    a, b = 1.9, 1.2
    for _ in range(60):
        s = rng.integers(0, 260, 500_000) * 2 * np.pi / 260
        nx, ny = np.cos(s) / a, np.sin(s) / b
        norm = np.hypot(nx, ny)
        t = rng.uniform(-4.6, 0.0, 500_000)
        fig.add(a * np.cos(s) + t * nx / norm, b * np.sin(s) + t * ny / norm)
    s = rng.random(4_000_000) * 2 * np.pi
    fig.add(a * np.cos(s), b * np.sin(s))
    fig.save("geometrie", gamma=1.4)


FIGURES = {
    "accueil": accueil,
    "analyse": analyse,
    "algebre": algebre,
    "algebre-lineaire": algebre_lineaire,
    "topologie": topologie,
    "probabilites": probabilites,
    "arithmetique": arithmetique,
    "geometrie": geometrie,
}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name in sys.argv[1:] or FIGURES:
        FIGURES[name]()

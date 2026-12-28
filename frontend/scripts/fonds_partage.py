"""Fonds des images de partage (assets/og/fond-*.jpg) : la figure de chaque chapitre et de chaque notion, à droite,
fondue dans la couleur du site. À relancer après scripts/figures.py ou scripts/figures_notions.py.

    python scripts/fonds_partage.py        (Pillow et numpy)
"""

from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
CANVAS = np.array([17, 17, 16]) / 255  # --canvas
WIDTH, HEIGHT = 1200, 630
# Largeur donnée à la figure, et part de l'image qui sort à droite.
SCALE, OVERFLOW = 900, 130
# Les images qui ne portent pas le nom de leur chapitre (`fichier`, dans src/lib/figures.ts).
CHAPITRES = {"cloche": "probabilites"}


def background(source):
    figure = Image.open(source).convert("RGB")
    size = (SCALE, round(figure.height * SCALE / figure.width))
    figure = figure.resize(size, Image.LANCZOS)
    light = Image.new("RGB", (WIDTH, HEIGHT))
    light.paste(figure, (WIDTH - SCALE + OVERFLOW, (HEIGHT - size[1]) // 2))
    x = np.linspace(0, 1, WIDTH)[None, :, None]
    # Rien sous le texte, à gauche ; toute la lumière à partir des deux tiers.
    fade = np.clip((x - 0.42) / 0.3, 0, 1)
    light = np.asarray(light) / 255 * fade * fade * (3 - 2 * fade)
    # « screen », comme sur le site : seule la lumière de la figure s'ajoute au fond.
    mixed = 1 - (1 - CANVAS) * (1 - light)
    return Image.fromarray((mixed * 255 + 0.5).astype("uint8"))


for source in sorted((ROOT / "public/planches").glob("*.webp")):
    if source.stem.endswith("-craie"):
        continue
    target = ROOT / f"assets/og/fond-{CHAPITRES.get(source.stem, source.stem)}.jpg"
    background(source).save(target, quality=86, optimize=True, progressive=False)
    print(target.name, target.stat().st_size // 1024, "ko")

# Images pour Microsoft Ads

Vingt images, le maximum d'un groupe de composants Performance Max : cinq visuels, chacun dans quatre formats.

| Visuel | Ce qu'on voit |
| --- | --- |
| `photo` | une copie écrite à la main, et le téléphone qui la prend en photo |
| `exercice` | l'exercice « Irrationalité de √2 » dans l'application |
| `avis` | la même copie et les trois avis qu'elle reçoit (un exemple) |
| `surface` | la surface de Clebsch de l'accueil, et ses 27 droites |
| `chapitres` | une figure par chapitre, dans sa couleur |

Formats, d'après [la documentation de Microsoft](https://learn.microsoft.com/en-us/advertising/msa-help/hlp_ba_proc_createpmax) : 1200 × 628 (obligatoire), 1200 × 1200, 600 × 1200 et 1200 × 300, rendus au double. Microsoft recadre lui-même pour les autres emplacements.

Pas de slogan ni de logo posés sur les images : Microsoft le déconseille, car ils sont coupés au recadrage. Le message va dans les titres et les descriptions de l'annonce ; le logo s'ajoute à part (`ximaths-logo-512x512.png`, copie de `frontend/public/icons/icon-512.png`).

```bash
(cd frontend && npm ci)
node marketing/microsoft-ads/rendre.mjs            # tout, dans images/ (non versionné)
node marketing/microsoft-ads/rendre.mjs photo      # un seul visuel
```

`CHROMIUM=/chemin/vers/chromium` utilise un Chromium déjà installé. La mise en page est dans `src/index.html` ; l'écriture manuscrite est [Caveat](https://github.com/googlefonts/caveat) (licence OFL).

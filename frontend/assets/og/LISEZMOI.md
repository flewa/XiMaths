# Images de partage

Ce dont `src/lib/og-card.tsx` se sert pour dessiner les images d'aperçu (Open Graph) des pages :

- `ximaths-titres.ttf`, `ximaths-texte-500.ttf` : les polices du site (`src/fonts/LISEZMOI.md`), dans
  un format que l'outil sait lire ; le texte est figé à la graisse 500. Mêmes licences.
- `latinmodern-math.otf` : les symboles mathématiques absents de la police des titres (ℝ, ∑,
  indices…). Projet e-foundry de GUST, sous la GUST Font License :
  https://www.gust.org.pl/projects/e-foundry/latin-modern
- `fond-*.jpg` : la figure de chaque chapitre et de chaque notion, fondue dans la couleur du site par
  `scripts/fonds_partage.py`.

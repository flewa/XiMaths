# Banque de sujets

Des pistes, pas des commandes : chacune se prouve par les suggestions de recherche de Google
et se vérifie contre les textes existants (un sujet, une page) avant d'être écrite. La
routine raye ce qu'elle a traité et ajoute ce qu'elle découvre.

## Le calendrier des étudiants

| Période | Ce qu'ils cherchent |
| --- | --- |
| Décembre – janvier | Partiels du premier semestre (L1, L2) ; premiers concours blancs en prépa. Suites, limites, continuité, dérivation, intégration, récurrence. |
| Février – mars | Concours blancs ; début du second semestre de L1 (algèbre linéaire, intégration). |
| Avril – mai | Écrits des concours (X-ENS, Mines-Ponts, Centrale, CCINP) ; partiels du second semestre. Démonstrations « à savoir refaire ». |
| Juin – juillet | Oraux : exercices classiques d'oral ; rattrapages. |
| Juillet – août | Préparer l'entrée en prépa ou en licence : ce qu'il faut savoir de terminale, premiers chapitres. |
| Septembre – novembre | Rentrée : logique, ensembles, récurrence, sommes (sup) ; réduction, séries (spé) ; premiers DS. |

## Démonstrations qui manquent

- ~~Théorème de la limite monotone et suites adjacentes (sup, L1)~~ : article `theoreme-de-la-limite-monotone` (21 décembre 2026)
- ~~Théorème de Darboux : une dérivée vérifie la propriété des valeurs intermédiaires (L1, L2)~~ : article `theoreme-de-darboux` (23 décembre 2026)
- ~~Convergence des sommes de Riemann (sup, L1)~~ : article `sommes-de-riemann` (25 décembre 2026)
- ~~Non-dénombrabilité de ℝ : l'argument diagonal de Cantor (L1, L2)~~ : article `diagonale-de-cantor` (30 décembre 2026)
- Théorème de Cantor-Bernstein (L1, L2)
- ~~Inégalités de Hölder et de Minkowski (L2, L3)~~ : article `inegalites-de-holder-et-de-minkowski` (1er janvier 2027)
- ~~Critère d'Eisenstein (L2, L3)~~ : article `critere-d-eisenstein` (28 décembre 2026)
- Théorème de Cauchy sur les groupes finis (L2, L3)
- Théorème de Liouville et principe du maximum (L3, analyse complexe)
- Inégalités de Markov et de Bienaymé-Tchebychev (spé, L2) : vérifier d'abord la loi faible des grands nombres, qui les utilise

## Déjà traités ailleurs : ne pas en faire une page

- Intégrales de Wallis : dans la formule de Stirling.
- Théorème de la bijection : article `theoreme-de-la-bijection` (décembre 2026), avec la rédaction
  type, la dérivée de la réciproque et les suites de solutions d'équations.
- Formule de Leibniz : article `formule-de-leibniz` (décembre 2026), avec les dérivées n-ièmes
  usuelles, les dérivées d'arctan en 0 et la multiplicité des racines.
- Déterminant de Vandermonde : article `determinant-de-vandermonde` (décembre 2026), avec
  l'interpolation de Lagrange et le critère de nilpotence par les traces.
- Partiels de L1, colles, écrits et oraux des concours, entrée en prépa : pages « Réviser »
  (`frontend/content/reviser/`, décembre 2026). Les dates des écrits sont à refaire chaque année.
- Calcul du PGCD et d'un déterminant : outils `/outils/pgcd` et `/outils/determinant`.
- Théorème de Baire : article `theoreme-de-baire` (décembre 2026, requête orpheline).
- Théorème de la limite monotone, suites adjacentes, limite monotone des fonctions : article
  `theoreme-de-la-limite-monotone` (décembre 2026), avec les suites adjacentes de e et la moyenne
  arithmético-géométrique. Le théorème des segments emboîtés y est aussi.
- Théorème de Darboux (dérivées) : article `theoreme-de-darboux` (décembre 2026), avec les fonctions
  sans primitive et la fonction cos(1/x). L'exercice 220 du site en demande la preuve.
- Sommes de Riemann : article `sommes-de-riemann` (décembre 2026), avec la vitesse de convergence, la
  méthode pour les reconnaître et la limite de (n!)^(1/n)/n. L'exercice 239 du site s'y rattache.
- Critère d'Eisenstein : article `critere-d-eisenstein` (décembre 2026), avec le lemme de Gauss (contenu),
  les polynômes cyclotomiques d'indice premier, X⁴ + 1 et l'exponentielle tronquée. L'exercice 284 du
  site en demande la preuve.
- Diagonale de Cantor : article `diagonale-de-cantor` (décembre 2026), avec une preuve par segments
  emboîtés, le théorème de Cantor sur les parties d'un ensemble, l'existence de nombres transcendants
  et le plan privé d'une partie dénombrable. Les exercices 192 et 224 du site s'y rattachent.
- Inégalités de Hölder et de Minkowski : article `inegalites-de-holder-et-de-minkowski` (janvier 2027),
  avec l'inégalité de Young, les cas d'égalité, la comparaison des normes p et leur limite. Les
  exercices 181 et 182 du site en demandent la preuve, l'exercice 257 compare les normes 1, 2 et infinie.
- Moment d'ordre 2 : article `moment-d-ordre-2` (décembre 2026, requête orpheline), avec les
  moments des lois usuelles. Variance, Kœnig-Huygens et Cauchy-Schwarz probabiliste y vivent aussi.
- Matrice compagnon (« companion matrix », requête orpheline) : son polynôme caractéristique est
  calculé dans la démonstration de Cayley-Hamilton. Si la requête grossit, refaire cette page
  (ou sa version anglaise) plutôt qu'en créer une autre.
- Formulaires (DL, séries entières, intégrales généralisées, lois usuelles, nombres complexes) :
  dans les fiches du chapitre (voir `RETIRED` dans `backend/courses/sources.py`).

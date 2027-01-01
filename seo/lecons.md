# Leçons de la routine

Ce que les passages ont appris, du plus récent au plus ancien. Deux ou trois lignes datées par
passage ; on retire ce qui n'est plus vrai.

- 2027-01-01 — Article `inegalites-de-holder-et-de-minkowski`, pris dans la banque : Google propose
  « démonstration pdf », « intégrale », « exercices corrigés ». Aucune requête orpheline neuve. Le serveur
  des programmes (cache.media.education.gouv.fr) coupait la connexion : des copies se lisent sur
  cahier-de-prepa.fr (MPSI/MP2I 2021 : mp*2-llg, document 250) et prepas.org/index.php?document=85 (MP/MPI 2021).
- 2026-12-30 — Article `diagonale-de-cantor`, pris dans la banque : la requête tapée est « diagonale de
  cantor » (« explication », « démonstration »), presque jamais « R non dénombrable » : le nom de l'argument
  passe devant dans le titre. Au programme de MP et MPI, preuve non exigible.
  Installer le serveur : `uv sync` dans `backend` (pas de requirements.txt).
- 2026-12-28 — Article `critere-d-eisenstein` : sujet de la banque, vu une fois dans le relevé (« critère
  d'eisenstein », 81e place, sans page dédiée). Le programme MP/MPI 2021 écarte l'étude des irréductibles
  de K[X] hors de ℝ et ℂ : hors programme. « companion matrix » reste à 13 impressions, 7e place, sur
  l'exercice 259 : la page Cayley-Hamilton n'a pas été refaite.
- 2026-12-26 — Les pages par niveau sortent sur « maths mpsi », « cours math pcsi » : la requête
  demande le cours autant que les exercices. Leur titre annonce maintenant les deux, dès que le
  niveau a cinq résumés de cours. À juger fin janvier, avec les titres du même jour.
- 2026-12-26 — Les pages « Réviser » et les outils citent les exercices par leur titre exact et
  les textes par leur slug : un titre changé casse le test backend `test_the_revision_pages_only_cite_what_exists`.
- 2026-12-26 — Sept pages neuves d'un coup (révision, outils) : ne rien ajouter du même genre avant
  de voir si Google les indexe.
- 2026-12-25 — Article `sommes-de-riemann`, pris dans la banque : aucune requête orpheline neuve, mais
  beaucoup de suggestions Google (« démonstration », « exercice corrigé »). La démonstration est
  exigible en MPSI pour f lipschitzienne. Pour gagner du temps, lancer en même temps les tests
  backend (un processus par groupe d'applications : `manage.py test --parallel` plante
  avec une erreur de pickle), ceux du frontend et `verifier.py`.
- 2026-12-23 — Article `theoreme-de-darboux` : un sujet de la banque que le relevé confirme. Chercher
  chaque sujet de la banque dans toutes les requêtes du relevé, pas seulement les orphelines : le
  rapport n'affiche pas les petites (ici « théorème de darboux », « intermediate value theorem for
  derivatives »). Les mémoires anciens se lisent sur numdam.org (PDF, puis `pdftotext`) : c'est la
  source primaire pour une attribution. Titre de `theoreme-de-baire` laissé : trois jours de
  chiffres ne permettent pas de juger une page neuve.
- 2026-12-21 — Aucune requête orpheline neuve qui soit un sujet de maths : article pris dans la banque
  (`theoreme-de-la-limite-monotone`). Le programme MPSI/MP2I 2021 se lit dans
  cache.media.education.gouv.fr/file/SPE1-MEN-MESRI-4-2-2021/64/8/spe779_annexe_1373648.pdf. Les
  suggestions Google se lisent sans clé (suggestqueries.google.com, client=firefox). Dans un script
  mpmath, comparer avec une tolérance : a ≤ b échoue quand les deux suites se rejoignent.
  Pour `npm run fiches-pdf` : `apt-get update` puis `apt-get install --no-install-recommends texlive-latex-extra
  texlive-lang-french texlive-fonts-recommended lmodern pandoc poppler-utils`.
- 2026-12-18 — Article `moment-d-ordre-2` (requête orpheline). Le programme MP/MPI se lit dans
  cache.media.education.gouv.fr/file/31/21/2/ensecsup756_annexes_1417212.pdf (annexe MPI) ;
  spe777 est l'informatique. En français, écrire `]{-}1, 1[` : un test refuse `]-`. Le relecteur
  adverse a surtout repris des précisions (hypothèses σ > 0, p ∈ [0, 1], périmètre du programme).
- 2026-12-16 (2e passage) — Premier article (`theoreme-de-baire`), pris dans les requêtes orphelines.
  Le statut d'un théorème se lit dans le PDF officiel (cache.media.education.gouv.fr, annexe MP
  2021) : education.gouv.fr renvoie 403 aux robots. Les scripts de vérification demandent SymPy
  (`pip install "sympy>=1.13,<2"`), absent de l'environnement de départ.
- 2026-12-16 — Le relevé ne voit les données que si le compte de service est propriétaire de la
  propriété **de domaine** (sc-domain:ximaths.fr, validée par DNS) : la propriété préfixe d'URL
  créée à part restait vide. Le titre d'une page anglaise s'affiche suivi de « · XiMaths » :
  viser 50 caractères au plus pour rester sous 60.
- 2026-12-15 — Les textes français arrivent en brouillon : après un déploiement, ils renvoient
  une erreur 404 tant que le propriétaire ne les a pas publiés dans l'admin. Les pages anglaises
  sont en ligne dès le déploiement. Vérifier les deux (`opportunites.py urls --verifier`).
- 2026-12-15 — `sympy.summation` répond ζ(1/2) pour Σ 1/√n, qui diverge : ne jamais s'en servir
  pour prouver une convergence ou une divergence.
- 2026-12-07 — Une ligne de formule qui commence par `|` est prise pour un tableau (test
  backend) : écrire `\lvert … \rvert`.
- 2026-12-07 — Changer l'en-tête d'un texte français change son empreinte : régénérer son PDF.
- Le propriétaire ne veut pas de doublons : deux pages sur le même sujet, même sous deux angles,
  se fusionnent.

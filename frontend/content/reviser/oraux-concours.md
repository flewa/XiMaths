---
titre: Oraux de maths : les exercices classiques
titre_seo: Oraux de maths MP, PC, PSI : les exercices classiques
description: Le déroulement des oraux de maths de CCINP, Mines-Ponts et Centrale en 2027, et des exercices classiques à savoir mener au tableau, chapitre par chapitre.
ordre: 4
niveaux: MP, MPI, PC, PSI, PT
notion: espaces-vectoriels-normes
relu: 2026-12-26
---

Un oral juge autant la façon de chercher que le résultat. Voici comment se déroulent les épreuves, puis des exercices qui reviennent d'un recueil à l'autre. Aucun n'est présenté comme « tombé » à tel concours : ce sont des classiques, à savoir refaire et surtout à savoir expliquer.

## Comment se passe l'épreuve

- **CCINP, MP et MPI** : 25 à 30 minutes d'installation et de préparation, puis 25 à 30 minutes au tableau. Le sujet compte deux exercices : l'un, sur 8 points, vient de la [banque publique](https://www.concours-commun-inp.fr/fr/epreuves/les-epreuves-orales.html) du concours, l'autre, sur 12 points, est propre à l'examinateur. On commence par celui qu'on veut.
- **Mines-Ponts** : 15 minutes de préparation pour le premier exercice, puis de 50 minutes à 1 heure au tableau, avec au moins deux exercices.
- **Centrale-Supélec** : 60 minutes d'interrogation, sans temps de préparation annoncé.

En 2027, ces oraux commencent le 21 juin et s'achèvent mi-juillet, à une date qui dépend du concours et de la filière. Les durées ci-dessus viennent des règlements de la session 2027.

## Algèbre linéaire

@cours reduction, espaces-euclidiens, theoreme-spectral, decomposition-de-dunford
@exercices
- Commutant d'un endomorphisme à n valeurs propres distinctes
- Tout hyperplan de Mₙ(𝕂) contient une matrice inversible
- Deux matrices réelles semblables sur ℂ le sont sur ℝ
- Racine carrée d'une matrice symétrique positive
- Matrice de Gram et distance à un sous-espace
- Décomposition polaire d'une matrice inversible
- Matrices de trace nulle : diagonale nulle et commutateurs

## Topologie et espaces vectoriels normés

@cours espaces-vectoriels-normes, equivalence-des-normes, theoreme-du-point-fixe
@exercices
- Un compact est recouvert par un nombre fini de boules de rayon donné
- GLₙ(ℝ) est un ouvert dense de Mₙ(ℝ)
- Une forme linéaire est continue si et seulement si son noyau est fermé
- Point fixe sur un compact : d(f(x), f(y)) < d(x, y) suffit
- Théorème de Cayley-Hamilton par densité des matrices diagonalisables

## Suites et séries

@cours series-numeriques, lemme-de-cesaro, formule-de-stirling
@exercices
- Suite récurrente uₙ₊₁ = sin uₙ : équivalent
- Développement asymptotique des solutions de tan x = x
- Lemme de Cesàro et suite uₙ₊₁ = uₙ + 1/uₙ
- Lemme de Fekete pour une suite sous-additive
- Inégalité de Hardy pour les séries

## Fonctions : suites, séries, séries entières

@cours suites-series-fonctions, series-entieres, theoreme-de-weierstrass, theoreme-d-abel-radial
@exercices
- Théorème de Dini : convergence monotone vers une fonction continue
- Formule de Cauchy pour les coefficients d'une série entière
- Théorème de Weierstrass par les polynômes de Bernstein
- Un théorème taubérien : réciproque partielle du théorème d'Abel
- Fonction de Takagi : continue partout, dérivable nulle part

## Intégration

@cours integrales-generalisees, integrales-a-parametre, integrale-de-gauss
@exercices
- Lemme de Riemann-Lebesgue pour une fonction continue par morceaux sur un segment
- Intégrale de ln(sin t) sur ]0, π/2]
- Intégrale convergente et continuité uniforme : la fonction tend vers 0
- Intégrale à paramètre et arctangente
- Intégrale de Dirichlet : convergence et valeur de l'intégrale de sin x / x
- Irrationalité de π (preuve de Niven)

## Arithmétique et groupes

En MP et en MPI.

@cours theoreme-des-restes-chinois, theoreme-de-lagrange-groupes, theoreme-de-wilson
@exercices
- Théorème de Wilson : (p−1)! equiv −1 modulo p
- Sous-groupes de (ℝ, +) : monogènes ou denses
- Indicatrice d'Euler : somme des φ(d) sur les diviseurs d de n
- Un nombre premier congru à 1 modulo 4 est somme de deux carrés
- Tout sous-groupe fini du groupe multiplicatif d'un corps est cyclique

## Probabilités

@cours variables-aleatoires-discretes, loi-faible-des-grands-nombres
@exercices
- Problème du collectionneur : compléter une collection de 6 images
- Nombre moyen de lancers pour obtenir deux 6 consécutifs
- Amincissement d'une loi de Poisson
- Premier lemme de Borel-Cantelli
- Somme de variables de Rademacher : une inégalité de concentration
- Le problème du scrutin et le principe de réflexion

## Au tableau

Le jury du CCINP annonce ses critères : maîtrise des définitions et des théorèmes, technique de calcul, initiative et autonomie, clarté, rigueur, réaction aux indications. De quoi travailler, à deux, devant un tableau :

- **Énonce avant d'utiliser.** Le nom du théorème, ses hypothèses, puis pourquoi elles sont vérifiées.
- **Commence petit.** Un cas particulier, $n = 2$, une figure : dis-le, c'est une vraie démarche de recherche.
- **Parle quand tu bloques.** Le document officiel du CCINP invite à exposer sa démarche même si elle n'a pas abouti.
- **Prends l'indication au vol.** Reformule-la, puis essaie-la tout de suite.

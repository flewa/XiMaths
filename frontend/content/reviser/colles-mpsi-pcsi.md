---
titre: Exercices de colle de maths, semaine par semaine
titre_seo: Exercices de colle de maths : MPSI, PCSI, par semaine
description: Un programme de colles de maths en 25 semaines, de la MPSI à la PTSI : questions de cours à démontrer et exercices, du plus simple au plus difficile.
ordre: 2
niveaux: MPSI, MP2I, PCSI, PTSI
notion: denombrement
relu: 2026-12-26
---

L'ordre suit le programme officiel de première année, mais chaque professeur est libre du sien : cherche le chapitre de ta semaine plutôt que son numéro. Les questions de cours sont des énoncés à démontrer au tableau, sans notes.

## Semaine 1 : récurrence et sommes

- Pour tout $n \in \N^*$, $\displaystyle\sum_{k=1}^{n} k^2 = \frac{n(n + 1)(2n + 1)}{6}$.
- Pour $q \neq 1$, $\displaystyle\sum_{k=0}^{n} q^k = \frac{1 - q^{n+1}}{1 - q}$.
- La formule du binôme de Newton.

@cours calcul-algebrique, sommes-usuelles, formule-du-binome-de-newton
@exercices
- Somme des cubes des n premiers entiers, par récurrence
- Somme télescopique de 1/(k(k+1)(k+2))
- Somme des k (k parmi n)

## Semaine 2 : ensembles et applications

- La composée de deux injections est injective, celle de deux surjections est surjective.
- Pour $f : E \to F$ et $A, B \subset E$, $f(A \cap B) \subset f(A) \cap f(B)$, avec égalité si $f$ est injective.
- Il n'existe pas de surjection de $E$ sur l'ensemble de ses parties.

@cours raisonnement-ensembles
@exercices
- Injectivité d'une composée g ∘ f
- Image réciproque, image directe et intersection
- Relation d'équivalence x − y ∈ ℤ

## Semaine 3 : fonctions usuelles et trigonométrie

- Pour tout $x > 0$, $\arctan x + \arctan \dfrac{1}{x} = \dfrac{\pi}{2}$.
- La fonction $\arcsin$ est dérivable sur $]{-1}, 1[$, de dérivée $x \mapsto \dfrac{1}{\sqrt{1 - x^2}}$.
- Pour tout $x \in \R$, $\operatorname{ch}^2 x - \operatorname{sh}^2 x = 1$.

@cours fonctions-usuelles, formulaire-trigonometrie
@exercices
- Calcul de arctan(1/2) + arctan(1/3)
- Équation ch x = 2 et fonctions hyperboliques
- Équation arctan x + arctan 2x = π/4

## Semaine 4 : nombres complexes

- L'inégalité triangulaire $\lvert z + z' \rvert \leq \lvert z \rvert + \lvert z' \rvert$ et son cas d'égalité.
- Les formules d'Euler et de Moivre, à partir de l'exponentielle.

@cours nombres-complexes
@exercices
- Module du nombre complexe (1 + i√3)⁵
- Linéarisation de sin³ x par les formules d'Euler
- Somme des (k parmi n) cos(kθ)
- Cas d'égalité dans l'inégalité triangulaire pour des nombres complexes

## Semaine 5 : équations dans ℂ et racines de l'unité

- Résolution de $az^2 + bz + c = 0$ dans $\C$, avec $a \neq 0$.
- Les racines $n$-ièmes de l'unité sont les $e^{2ik\pi/n}$, $0 \leq k \leq n - 1$ ; leur somme est nulle si $n \geq 2$.

@cours nombres-complexes
@exercices
- Équation du second degré à coefficients complexes
- Solutions de l'équation z⁶ = overlinez
- Racines n-ièmes de l'unité : somme, et produit des 1 − ωᵏ
- Triangle équilatéral et nombres complexes : a + jb + j² c = 0

## Semaine 6 : primitives et calcul d'intégrales

- La formule d'intégration par parties, pour des fonctions de classe $\mathcal{C}^1$.
- Une primitive de $x \mapsto \dfrac{1}{x^2 + a^2}$, pour $a > 0$.

@cours derivees-primitives-usuelles, calcul-integral
@exercices
- Intégrale de x e²ˣ par intégration par parties
- Intégrale de 1/(x² − 1) par décomposition en éléments simples
- Intégrale de 1/(x² + x + 1) sur [0, 1]
- Intégrale de ln(1 + tan x) sur [0, π/4]

## Semaine 7 : équations différentielles

- Les solutions de $y' + a(x) y = 0$ sur un intervalle où $a$ est continue.
- La méthode de variation de la constante.

@cours equations-differentielles
@exercices
- Équation différentielle y' + 2xy = 2x
- Équation différentielle à racine double y'' + 2y' + y = 0
- Équation différentielle y'' + y = cos x : la résonance
- Raccordement des solutions de xy' − 2y = 0 sur ℝ

## Semaine 8 : nombres réels

- La caractérisation de la borne supérieure avec $\varepsilon$.
- Entre deux réels distincts, il y a un rationnel.
- $\sqrt{2}$ est irrationnel.

@cours suites-numeriques, densite-de-q-dans-r, irrationalite-de-racine-de-2
@exercices
- Borne supérieure de l'ensemble des 1/n − 1/m
- Partie entière : ⌊2x⌋ = ⌊x⌋ + ⌊x + 1/2⌋
- √2 + √3 est irrationnel

## Semaine 9 : convergence des suites

- L'unicité de la limite.
- Une suite croissante et majorée converge.
- Deux suites adjacentes convergent vers la même limite.

@cours suites-numeriques, theoreme-de-la-limite-monotone
@exercices
- Méthode de Héron pour approcher √2
- Moyenne arithmético-géométrique de deux réels
- Le nombre e est irrationnel

## Semaine 10 : suites récurrentes et suites extraites

- Si $u_{n+1} = f(u_n)$, si $(u_n)$ converge vers $\ell$ et si $f$ est continue en $\ell$, alors $f(\ell) = \ell$.
- Le théorème de Bolzano-Weierstrass (MPSI, MP2I).
- Le lemme de Cesàro (hors programme, mais classique).

@cours suites-numeriques, theoreme-de-bolzano-weierstrass, lemme-de-cesaro
@exercices
- Suite récurrente uₙ₊₁ = √(2 + uₙ) : convergence et limite
- Lemme de Cesàro et suite uₙ₊₁ = uₙ + 1/uₙ
- Lemme de la puce : les valeurs d'adhérence forment un intervalle

## Semaine 11 : limites et continuité

- Le théorème des valeurs intermédiaires, par dichotomie.
- Une fonction continue sur un segment est bornée et atteint ses bornes.
- Une fonction continue sur un segment y est uniformément continue : théorème de Heine (MPSI, MP2I).

@cours limites-continuite, theoreme-des-valeurs-intermediaires, bornes-atteintes-et-theoreme-de-heine, theoreme-de-la-bijection
@exercices
- Point fixe d'une fonction continue de [0, 1] dans lui-même
- Théorème de la corde universelle
- Une fonction continue et injective sur un intervalle est strictement monotone

## Semaine 12 : dérivation

- Le théorème de Rolle, puis l'égalité des accroissements finis.
- La formule de Leibniz pour la dérivée $n$-ième d'un produit.
- Le théorème de la limite de la dérivée.

@cours derivation, theoreme-de-rolle-et-accroissements-finis, formule-de-leibniz
@exercices
- Encadrement de ln(1 + x) par les accroissements finis
- Dérivée n-ième par la formule de Leibniz
- Si f' tend vers ℓ en +∞, alors f(x)/x aussi
- Théorème de Darboux : une dérivée vérifie la propriété des valeurs intermédiaires

## Semaine 13 : divisibilité et nombres premiers

En PCSI et en PTSI, le programme s'arrête au PGCD et aux nombres premiers. Bézout et Gauss sont au programme de MPSI et de MP2I.

- Le théorème de Bézout, puis le lemme de Gauss.
- L'ensemble des nombres premiers est infini.

@cours arithmetique, theoreme-de-bezout-et-lemme-de-gauss, nombres-premiers-infinite-et-decomposition
@exercices
- PGCD de 120 et 84 par l'algorithme d'Euclide, et relation de Bézout
- Équation diophantienne 21x + 15y = 6
- Nombre de zéros à la fin de 100! (formule de Legendre)
- PGCD de 2^a − 1 et 2^b − 1

## Semaine 14 : congruences et structures algébriques

Au programme de MPSI et de MP2I seulement.

- Le petit théorème de Fermat.
- Le noyau d'un morphisme de groupes est un sous-groupe ; le morphisme est injectif si et seulement si son noyau est réduit à l'élément neutre.

@cours arithmetique, structures-algebriques, petit-theoreme-de-fermat
@exercices
- Reste de 3¹⁰⁰ modulo 7
- n¹³ − n est divisible par 2730
- Les sous-groupes de ℤ sont les nℤ
- Une infinité de nombres premiers congrus à 3 modulo 4

## Semaine 15 : calcul matriciel et systèmes

- Pour $A, B \in \mathcal{M}_n(\K)$, $\operatorname{tr}(AB) = \operatorname{tr}(BA)$.
- Le produit de deux matrices inversibles est inversible, d'inverse $(AB)^{-1} = B^{-1} A^{-1}$.

@cours calcul-matriciel
@exercices
- Puissance n-ième d'une matrice par la formule du binôme
- Il n'existe pas de matrices A et B telles que AB − BA = Iₙ
- Les matrices qui commutent avec toutes les autres

## Semaine 16 : polynômes

- Existence et unicité de la division euclidienne dans $\K[X]$.
- Un polynôme non nul de degré $n$ a au plus $n$ racines.
- La caractérisation de la multiplicité d'une racine par les dérivées successives.

@cours polynomes
@exercices
- Polynôme ayant 1 pour racine double
- Reste de la division euclidienne de X¹⁰⁰ par X² − 3X + 2
- Polynômes de Tchebychev
- Le polynôme dérivé d'un polynôme scindé sur ℝ est scindé

## Semaine 17 : développements limités

- L'unicité du développement limité à l'ordre $n$ en un point.
- La formule de Taylor-Young, par intégration de développements limités.
- Le développement limité de $\tan$ à l'ordre $5$ en $0$.

@cours developpements-limites, limites-equivalents-usuels
@exercices
- Développement limité de tan x à l'ordre 5
- Limite de 1/sin² x − 1/x² en 0
- Limite de (cos x)^(1/x²) en 0
- Vitesse de convergence de (1 + 1/n)ⁿ vers e
- Suite récurrente uₙ₊₁ = sin uₙ : équivalent

## Semaine 18 : espaces vectoriels et applications linéaires

- Le noyau et l'image d'une application linéaire sont des sous-espaces vectoriels.
- Une application linéaire est injective si et seulement si son noyau est $\{0\}$.
- Le théorème du rang.

@cours applications-lineaires, theoreme-du-rang
@exercices
- Noyau et image d'une application linéaire de ℝ³
- Noyau, image et rang de la dérivation sur ℝₙ[X]
- Noyau et image supplémentaires : Ker u = Ker u²
- Endomorphisme nilpotent d'indice maximal

## Semaine 19 : matrices et rang

- La matrice d'une composée est le produit des matrices.
- Une matrice et sa transposée ont le même rang.

@cours calcul-matriciel, applications-lineaires
@exercices
- Rang d'une matrice selon un paramètre
- Inégalité de Sylvester sur le rang d'une composée
- Puissances de la matrice I + J, J remplie de 1

## Semaine 20 : déterminants

- Le déterminant d'une matrice triangulaire est le produit de ses coefficients diagonaux.
- Le déterminant de Vandermonde (MPSI, MP2I).

Pour contrôler un calcul : [déterminant pas à pas](/outils/determinant).

@cours determinants, determinant-de-vandermonde
@exercices
- Déterminant tridiagonal : 2 sur la diagonale, −1 à côté
- Déterminant de Vandermonde
- Volume d'un tétraèdre et distance d'un sommet à la face opposée

## Semaine 21 : intégration

- Une fonction continue et positive sur $[a, b]$, avec $a < b$, dont l'intégrale est nulle, est nulle.
- L'inégalité de Cauchy-Schwarz pour les intégrales.
- La formule de Taylor avec reste intégral (MPSI, MP2I), puis l'inégalité de Taylor-Lagrange.
- La convergence des sommes de Riemann d'une fonction continue.

@cours calcul-integral, formule-de-taylor-reste-integral, sommes-de-riemann
@exercices
- Intégrales de Wallis : relation de récurrence et valeur de W₄
- Limite de 1/n ( ((2n)!)/(n!) )^(1/n) par une somme de Riemann
- Intégrale de ln(1 + tan x) sur [0, π/4]

## Semaine 22 : séries numériques

- Si $\sum u_n$ converge, alors $u_n \to 0$ ; la réciproque est fausse.
- La nature des séries de Riemann, par comparaison avec une intégrale.

@cours series-numeriques, series-de-riemann, critere-des-series-alternees
@exercices
- Somme de la série de terme général (n + 1)/n!
- La série des inverses des nombres premiers diverge

## Semaine 23 : dénombrement

- La formule de Pascal, par le calcul et par un dénombrement.
- Un ensemble à $n$ éléments a $2^n$ parties.

@cours denombrement
@exercices
- Nombre d'anagrammes du mot MISSISSIPPI
- Nombre de chemins monotones dans une grille
- Formule de Vandermonde et somme des carrés des coefficients binomiaux
- Parties sans deux entiers consécutifs
- Dérangements : permutations sans point fixe

## Semaine 24 : probabilités sur un univers fini

- La formule des probabilités totales, puis la formule de Bayes.
- L'espérance et la variance d'une loi binomiale.
- L'inégalité de Bienaymé-Tchebychev.

@cours probabilites-univers-fini
@exercices
- Formule de Bayes : fiabilité d'un test de dépistage
- Urne de Pólya : la couleur de la deuxième boule
- Nombre de points fixes d'une permutation aléatoire

## Semaine 25 : espaces préhilbertiens et géométrie

- L'inégalité de Cauchy-Schwarz et son cas d'égalité.
- Une famille orthogonale de vecteurs non nuls est libre.

@cours espaces-prehilbertiens, geometrie-plan-espace, inegalite-de-cauchy-schwarz
@exercices
- Inégalité de Cauchy-Schwarz dans un espace préhilbertien réel
- Distance entre deux droites non coplanaires de l'espace
- Axe et angle d'une rotation de ℝ³ donnée par sa matrice

## Avant la colle

Les questions de cours d'abord : récite l'énoncé avec toutes ses hypothèses, puis écris la démonstration sur une feuille blanche. Si tu bloques, relis-la, attends une heure et recommence de zéro.

Au tableau, dis ce que tu fais. Une idée expliquée qui n'aboutit pas vaut mieux qu'un silence, et c'est souvent là que l'examinateur donne une indication.

---
titre: Réviser les écrits de maths des concours
titre_seo: Écrits de maths des concours 2027 : dates et révisions
description: Les dates des écrits de maths 2027 (X-ENS, CCINP, Centrale, Mines-Ponts, Banque PT) et, chapitre par chapitre, ce qu'il faut savoir refaire en MP, PC, PSI, PT.
ordre: 3
niveaux: MP, MPI, PC, PSI, PT
notion: reduction
relu: 2026-12-26
---

Les épreuves de maths portent sur le programme des deux années. Chaque partie ci-dessous donne ce qui doit venir sans effort le jour de l'épreuve, puis des exercices, du plus simple au plus dur. Certains chapitres ne sont pas au programme de toutes les filières : la page de chaque exercice dit à quels niveaux il convient.

## Les dates des écrits de 2027

- **X-ENS** (MP, MPI, PC, PSI) : du 12 au 16 avril.
- **CCINP** : du 19 au 22 avril. En MP et en MPI, deux épreuves de maths de 4 h, le lundi 19 et le mardi 20 à 8 h ; en PC et en PSI, une épreuve de 4 h, le lundi 19 à 8 h.
- **e3a-Polytech** : du 20 au 23 avril.
- **Centrale-Supélec** : du 26 au 29 avril. Mathématiques 1 le lundi 26 et Mathématiques 2 le jeudi 29, à 8 h, 4 h chacune.
- **Mines-Ponts** : le 30 avril, puis du 3 au 5 mai. Mathématiques 1 (3 h) le lundi 3 mai à 8 h ; Mathématiques 2 le mardi 4 mai à 13 h en MP et MPI (4 h), le mercredi 5 mai à 8 h en PC et PSI (3 h). Calculatrice interdite.
- **Banque PT** : du 26 au 30 avril, puis du 3 au 5 mai.

Ces dates viennent du [calendrier du SCEI](https://www.scei-concours.fr/calendrier.html), publié sous réserve de l'arrêté officiel, et des règlements de chaque concours : ta convocation fait foi.

## Algèbre linéaire et réduction

- Diagonaliser une matrice $3 \times 3$, passage compris, et calculer ses puissances.
- Citer les critères : $u$ est diagonalisable si et seulement si la somme des dimensions de ses sous-espaces propres vaut $\dim E$, ou encore si et seulement s'il annule un polynôme scindé à racines simples.
- Utiliser un polynôme annulateur pour un inverse, une puissance ou un spectre.
- Déterminer un commutant quand les valeurs propres sont simples.

@cours reduction, cayley-hamilton, lemme-des-noyaux, diagonalisabilite-polynome-annulateur
@exercices
- Diagonalisation d'une matrice 3 × 3 avec une valeur propre double
- Inverse d'une matrice par un polynôme annulateur
- Un projecteur est diagonalisable et son rang est sa trace
- Une matrice de rang 1 est diagonalisable si et seulement si sa trace est non nulle
- Polynôme caractéristique d'une matrice compagnon
- Diagonalisation simultanée de deux endomorphismes qui commutent

## Espaces euclidiens

- Orthonormaliser une famille, projeter sur un sous-espace, en déduire une distance.
- Appliquer le théorème spectral : une matrice symétrique **réelle** se diagonalise dans une base orthonormée.
- Caractériser les matrices symétriques positives par leurs valeurs propres.

@cours espaces-euclidiens, theoreme-spectral
@exercices
- Diagonalisation d'une matrice symétrique et trace de A¹⁰
- Meilleure approximation affine de x² dans L², par projection orthogonale
- Maximum d'une forme quadratique sur le cercle unité
- Racine carrée d'une matrice symétrique positive
- Inégalité de Hadamard sur le déterminant

## Séries numériques

- Choisir un critère : comparaison à une série de Riemann, règle de d'Alembert, séries alternées, comparaison avec une intégrale.
- Passer par un développement asymptotique quand le terme général change de signe : un équivalent ne suffit pas.
- Obtenir un équivalent d'un reste ou d'une somme partielle.

@cours series-numeriques, series-de-riemann, critere-des-series-alternees, sommation-des-relations-de-comparaison
@exercices
- Série de terme général ln(1 + (−1)ⁿ/√n)
- Constante d'Euler : convergence de Hₙ − ln n
- Nature de la série de terme général sin(π√(n² + 1))
- Transformation d'Abel : convergence de ∑ uₙ vₙ

## Suites et séries de fonctions

- Distinguer convergence simple, uniforme et normale, avec un contre-exemple pour chaque réciproque.
- Montrer que la somme est continue, puis de classe $\mathcal{C}^1$, en vérifiant la convergence uniforme sur tout segment.
- Donner un équivalent de la somme au bord de son domaine.

@cours suites-series-fonctions, continuite-limite-uniforme, derivation-suite-de-fonctions
@exercices
- Convergence simple mais non uniforme de nx e⁻ⁿˣ
- La fonction zêta de Riemann sur ]1, +∞[
- Série ∑ ((−1)ⁿ)/(n + x) : convergence uniforme mais pas normale
- Théorème de Dini : convergence monotone vers une fonction continue

## Séries entières

- Trouver un rayon de convergence, y compris pour une série lacunaire, où la règle de d'Alembert s'applique au terme entier et non au seul coefficient.
- Calculer une somme par dérivation ou intégration terme à terme sur l'intervalle **ouvert** de convergence.
- Chercher une solution développable en série entière d'une équation différentielle.

@cours series-entieres, lemme-d-abel-rayon-de-convergence
@exercices
- Rayon et somme de la série entière de terme général n² xⁿ
- Rayon de convergence d'une série entière lacunaire
- Somme de la série entière de terme général xⁿ/(n(n + 1))
- Solution développable en série entière de 4xy'' + 2y' − y = 0

## Intégrales généralisées et à paramètre

- Étudier l'intégrabilité à chaque borne séparément, par comparaison à $\dfrac{1}{t^\alpha}$.
- Écrire l'hypothèse de domination en entier : la fonction qui domine est intégrable et **ne dépend pas** du paramètre.
- Dériver sous le signe intégrale, puis retrouver l'intégrale par une équation différentielle.

@cours integrales-generalisees, integrales-a-parametre, integrale-de-gauss
@exercices
- Fonction Gamma : relation fonctionnelle et Γ(5/2)
- Intégrale de 1/(1 + x³) sur [0, +∞[
- Intégrale de Gauss par la méthode de l'intégrale à paramètre
- Intégrale ∫₀¹ (tˣ − 1)/(ln t) dt par dérivation sous l'intégrale
- Intégrale de ln x/(1 + x) sur [0, 1]

## Espaces vectoriels normés

- Montrer que deux normes sont équivalentes, ou qu'elles ne le sont pas avec une suite bien choisie.
- Utiliser la compacité en dimension finie pour qu'un minimum soit atteint.
- Montrer qu'une partie est ouverte ou fermée comme image réciproque par une application continue.

@cours espaces-vectoriels-normes, equivalence-des-normes
@exercices
- Constantes optimales entre les normes 1, 2 et infinie sur ℝⁿ
- Deux normes non équivalentes sur ℝ[X]
- La distance à un fermé est atteinte en dimension finie
- GLₙ(ℝ) est un ouvert dense de Mₙ(ℝ)

## Calcul différentiel et équations différentielles

- Chercher les extremums : points critiques, puis étude du signe à l'aide de la hessienne.
- Appliquer la règle de la chaîne sans se tromper de variables.
- Résoudre un système $X' = AX$ quand $A$ est diagonalisable.

@cours calcul-differentiel, systemes-differentiels-lineaires, theoreme-de-schwarz
@exercices
- Extremums de f(x, y) = x³ + y³ − 3xy
- La fonction xy/(x² + y²) : dérivées partielles en 0 mais pas de continuité
- Équation des ondes et changement de variables
- Système différentiel linéaire à coefficients constants

## Probabilités

- Reconnaître une loi usuelle et donner son espérance et sa variance sans les recalculer.
- Utiliser une fonction génératrice pour une somme de variables indépendantes.
- Conditionner par le premier essai avec un système complet d'événements.

@cours variables-aleatoires-discretes, loi-faible-des-grands-nombres
@exercices
- Espérance et variance d'une loi binomiale par la fonction génératrice
- Somme de deux lois de Poisson indépendantes
- Problème du collectionneur : compléter une collection de 6 images
- Nombre moyen de lancers pour obtenir deux 6 consécutifs
- Inégalité de Chernoff

## Ce qui reste de la première année

Développements limités, polynômes, rang, dénombrement : ces outils servent dans presque tous les problèmes. Reprends les formulaires au moins une fois avant avril.

@cours developpements-limites, polynomes, determinants, limites-equivalents-usuels, sommes-usuelles, formulaire-trigonometrie
@exercices
- Suite récurrente uₙ₊₁ = sin uₙ : équivalent
- Polynômes de Tchebychev
- Déterminant de Vandermonde

## Organiser les dernières semaines

1. **Jusqu'à la mi-mars**, un chapitre à la fois : la fiche, les démonstrations, deux ou trois exercices.
2. **Ensuite**, un sujet entier par semaine, en temps réel, choisi dans les concours que tu passes. Les annales et les rapports sont sur le site de chaque concours.
3. **Après chaque sujet**, note ce qui t'a arrêté. Cette liste, et elle seule, fait le programme de la semaine suivante.
4. **La dernière semaine**, les énoncés et leurs hypothèses, plus aucun problème long.

Sur la copie, nomme le théorème, vérifie ses hypothèses, encadre le résultat. Une question admise se signale en toutes lettres, et la suite reste notée.

---
titre: Réviser les partiels de maths de L1
titre_seo: Partiels de maths en L1 : cours et exercices pour réviser
description: Chapitre par chapitre, ce qu'il faut savoir refaire sans notes au partiel de maths de L1, avec les fiches de cours et des exercices du plus simple au plus dur.
ordre: 1
niveaux: L1
notion: suites-numeriques
relu: 2026-12-26
---

Chaque université a son programme : garde les chapitres vus en TD, laisse les autres. Les neuf premiers sont le plus souvent ceux du premier semestre, le dernier rassemble ceux du second.

## Logique, ensembles et applications

- Écrire la négation d'une phrase quantifiée : celle de « $\forall x \in E, \ \exists y \in F, \ P(x, y)$ » est « $\exists x \in E, \ \forall y \in F, \ \text{non } P(x, y)$ ».
- Montrer une égalité d'ensembles par double inclusion.
- Montrer que $f : E \to F$ est injective : on suppose $f(x) = f(x')$ et on arrive à $x = x'$. Surjective : on se donne $y \in F$ et on trouve $x \in E$ tel que $f(x) = y$.
- Distinguer la contraposée (« non $Q$ implique non $P$ ») du raisonnement par l'absurde (on suppose $P$ et non $Q$).

@cours raisonnement-ensembles
@exercices
- Injectivité d'une composée g ∘ f
- Image réciproque, image directe et intersection
- Relation d'équivalence x − y ∈ ℤ
- Théorème de Cantor : pas de surjection de E sur l'ensemble de ses parties

## Récurrence, sommes et binôme

- Rédiger une récurrence en entier : énoncer $\mathcal{P}(n)$, la vérifier au premier rang, montrer que $\mathcal{P}(n)$ entraîne $\mathcal{P}(n + 1)$ en disant où sert l'hypothèse, conclure.
- Connaître $\displaystyle\sum_{k=1}^{n} k = \frac{n(n + 1)}{2}$, $\displaystyle\sum_{k=1}^{n} k^2 = \frac{n(n + 1)(2n + 1)}{6}$ et, pour $q \neq 1$, $\displaystyle\sum_{k=0}^{n} q^k = \frac{1 - q^{n+1}}{1 - q}$.
- Reconnaître une somme télescopique : $\displaystyle\sum_{k=p}^{n} (a_{k+1} - a_k) = a_{n+1} - a_p$.

@cours calcul-algebrique, sommes-usuelles, formule-du-binome-de-newton
@exercices
- Somme des cubes des n premiers entiers, par récurrence
- Somme télescopique de 1/(k(k+1)(k+2))
- Formule du binôme : somme des (k parmi 5) 2ᵏ
- Somme des k (k parmi n)

## Nombres complexes

- Passer de la forme algébrique à la forme exponentielle, et choisir la bonne : l'algébrique pour les sommes, l'exponentielle pour les produits et les puissances.
- Résoudre $az^2 + bz + c = 0$ avec $a \neq 0$ et des coefficients complexes : on cherche $\delta \in \C$ tel que $\delta^2 = b^2 - 4ac$. L'écriture $\sqrt{\Delta}$ n'a pas de sens si $\Delta$ n'est pas un réel positif.
- Donner les $n$ solutions de $z^n = 1$ : les nombres $e^{2ik\pi/n}$ pour $0 \leq k \leq n - 1$.
- Linéariser $\cos^p x$ ou $\sin^p x$ avec les formules d'Euler.

@cours nombres-complexes, formulaire-trigonometrie
@exercices
- Module du nombre complexe (1 + i√3)⁵
- Équation du second degré à coefficients complexes
- Linéarisation de sin³ x par les formules d'Euler
- Racines n-ièmes de l'unité : somme, et produit des 1 − ωᵏ

## Nombres réels et suites

- Écrire la définition de $u_n \to \ell$ avec les quantificateurs : $\forall \varepsilon > 0, \ \exists N \in \N, \ \forall n \geq N, \ \lvert u_n - \ell \rvert \leq \varepsilon$.
- Prouver qu'un majorant $M$ de $A$ est sa borne supérieure : pour tout $\varepsilon > 0$, il existe $a \in A$ tel que $a > M - \varepsilon$.
- Étudier $u_{n+1} = f(u_n)$ dans cet ordre : un intervalle stable par $f$, la monotonie de la suite, la convergence, puis seulement la limite, solution de $\ell = f(\ell)$ si $f$ est continue en $\ell$.
- Choisir entre encadrement, suites monotones bornées et suites adjacentes.

@cours suites-numeriques, theoreme-de-la-limite-monotone, theoreme-de-bolzano-weierstrass
@exercices
- Suite récurrente uₙ₊₁ = √(2 + uₙ) : convergence et limite
- Suite récurrente linéaire d'ordre 2 : uₙ₊₂ = 5uₙ₊₁ − 6uₙ
- Borne supérieure de l'ensemble des 1/n − 1/m
- Méthode de Héron pour approcher √2
- Le nombre e est irrationnel

## Limites et continuité

- Lever une forme indéterminée : terme dominant en facteur, quantité conjuguée, taux d'accroissement.
- Appliquer le théorème des valeurs intermédiaires en citant la continuité **sur un intervalle**, puis obtenir l'unicité par la stricte monotonie.
- Savoir qu'une fonction continue sur un **segment** y est bornée et y atteint ses bornes, et donner un contre-exemple sur $]0, 1]$.

@cours limites-continuite, limites-equivalents-usuels, theoreme-des-valeurs-intermediaires, bornes-atteintes-et-theoreme-de-heine
@exercices
- Limite de sin(3x)/(2x) en 0
- Point fixe d'une fonction continue de [0, 1] dans lui-même
- Théorème de la corde universelle
- Une fonction continue et injective sur un intervalle est strictement monotone

## Dérivation

- Étudier la dérivabilité en un point de recollement en revenant au taux d'accroissement.
- Vérifier les hypothèses du théorème de Rolle avant de conclure : continuité sur $[a, b]$, dérivabilité sur $]a, b[$, et $f(a) = f(b)$.
- Démontrer une inégalité par l'étude d'une différence, ou par les accroissements finis.
- Connaître les dérivées de $\arcsin$, $\arccos$ et $\arctan$ avec leur domaine de validité.

@cours derivation, fonctions-usuelles, derivees-primitives-usuelles, theoreme-de-rolle-et-accroissements-finis
@exercices
- Encadrement de ln(1 + x) par les accroissements finis
- Dérivée n-ième par la formule de Leibniz
- Somme arctan x + arctan(1/x)
- Si f' tend vers ℓ en +∞, alors f(x)/x aussi

## Arithmétique

- Dérouler l'algorithme d'Euclide, puis le remonter pour obtenir une relation de Bézout. Pour contrôler tes calculs : [PGCD et Bézout pas à pas](/outils/pgcd).
- Résoudre $ax + by = c$ dans $\Z^2$ : des solutions existent si et seulement si $\operatorname{pgcd}(a, b)$ divise $c$ ; on part d'une solution particulière, puis on applique le lemme de Gauss.
- Calculer un reste en cherchant une puissance congrue à $1$ ou à $-1$.

@cours arithmetique, theoreme-de-bezout-et-lemme-de-gauss, petit-theoreme-de-fermat
@exercices
- PGCD de 120 et 84 par l'algorithme d'Euclide, et relation de Bézout
- Équation diophantienne 21x + 15y = 6
- Reste de 3¹⁰⁰ modulo 7
- √n est rationnel si et seulement si n est un carré parfait

## Systèmes linéaires et matrices

- Résoudre un système par le pivot de Gauss, en discutant selon un paramètre sans jamais diviser par une quantité qui peut s'annuler.
- Calculer un produit de matrices, un inverse, une puissance. Avec la formule du binôme, $(\lambda I_n + N)^p$ se calcule parce que $I_n$ et $N$ commutent.
- Calculer un déterminant par opérations sur les lignes ou les colonnes. Pour contrôler tes calculs : [déterminant pas à pas](/outils/determinant).

@cours calcul-matriciel, determinants
@exercices
- Puissance n-ième d'une matrice par la formule du binôme
- Rang d'une matrice selon un paramètre
- Il n'existe pas de matrices A et B telles que AB − BA = Iₙ

## Polynômes

- Poser une division euclidienne, ou trouver seulement le reste en évaluant aux racines du diviseur.
- Déterminer la multiplicité d'une racine : $a$ est racine de multiplicité $m$ de $P$ si et seulement si $P(a) = P'(a) = \dots = P^{(m-1)}(a) = 0$ et $P^{(m)}(a) \neq 0$.
- Factoriser dans $\C[X]$, puis dans $\R[X]$ en regroupant les racines conjuguées.

@cours polynomes
@exercices
- Polynôme ayant 1 pour racine double
- Reste de la division euclidienne de X¹⁰⁰ par X² − 3X + 2
- Polynômes de Tchebychev

## Au second semestre

Développements limités, intégrales, équations différentielles et algèbre linéaire. La méthode compte moins que l'entraînement : refais chaque type de calcul jusqu'à ne plus hésiter sur la première ligne.

@cours developpements-limites, calcul-integral, equations-differentielles, applications-lineaires, theoreme-du-rang
@exercices
- Développement limité de ln(1 + sin x) à l'ordre 3
- Limite de 1/sin² x − 1/x² en 0
- Intégrale de x e²ˣ par intégration par parties
- Équation différentielle à racine double y'' + 2y' + y = 0
- Noyau et image d'une application linéaire de ℝ³
- Noyau, image et rang de la dérivation sur ℝₙ[X]

## La dernière semaine

1. **Les quatre premiers jours**, deux chapitres par jour : la fiche, les démonstrations faites en cours, puis deux exercices sans notes.
2. **Le cinquième**, les TD : seulement les exercices où tu avais séché.
3. **Le sixième**, un ancien sujet en temps limité si ton université en publie, copie rédigée jusqu'au bout.
4. **La veille**, les définitions et les énoncés, hypothèses comprises. Rien de nouveau.

Le jour de l'épreuve, lis tout le sujet avant de commencer. Avant d'appliquer un théorème, écris ses hypothèses et vérifie-les une par une.

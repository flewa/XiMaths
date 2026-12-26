---
titre: PGCD et relation de Bézout, pas à pas
titre_seo: Calcul du PGCD en ligne : Euclide et Bézout pas à pas
description: Donne deux entiers : leur PGCD par l'algorithme d'Euclide, toutes les divisions écrites, les coefficients de Bézout par remontée et le PPCM. Sans compte.
ordre: 1
niveaux: L1, MPSI, MP2I, PCSI, PTSI
notion: arithmetique
relu: 2026-12-26
---

Donne deux entiers. La page écrit les divisions de l'algorithme d'Euclide, puis les remonte pour trouver $u$ et $v$ tels que $au + bv = \operatorname{pgcd}(a, b)$.

## Comment fonctionne l'algorithme d'Euclide

On divise $a$ par $b$, puis $b$ par le reste, puis ce reste par le suivant, jusqu'à un reste nul. Le PGCD est le **dernier reste non nul**.

Tout repose sur une égalité. Si $a = bq + r$, un entier divise $a$ et $b$ si et seulement s'il divise $b$ et $r$, donc

$$
\operatorname{pgcd}(a, b) = \operatorname{pgcd}(b, r).
$$

Les restes sont des entiers positifs qui décroissent strictement : l'algorithme s'arrête, et la dernière ligne donne $\operatorname{pgcd}(d, 0) = d$.

## Trouver les coefficients de Bézout

On part de l'avant-dernière division, celle dont le reste est le PGCD, et on isole ce reste. On remplace ensuite chaque reste par son expression dans la division du dessus, en regroupant à chaque ligne les deux mêmes nombres.

Trois points à surveiller :

- Ne développe pas les produits : à chaque ligne, garde visibles les deux termes que tu combines.
- Vérifie à la fin que $au + bv$ redonne le PGCD. Le calcul prend dix secondes et repère presque toutes les erreurs de signe.
- Le couple $(u, v)$ n'est pas unique. Si $(u, v)$ convient et si $d = \operatorname{pgcd}(a, b) \neq 0$, alors $\left(u + k\dfrac{b}{d}, \ v - k\dfrac{a}{d}\right)$ convient aussi pour tout $k \in \Z$.

## S'entraîner sans la machine

Au partiel et en colle, les divisions se font à la main. Cherche ces exercices, puis reviens ici contrôler tes calculs.

@cours arithmetique, theoreme-de-bezout-et-lemme-de-gauss
@exercices
- PGCD de 120 et 84 par l'algorithme d'Euclide, et relation de Bézout
- Équation diophantienne 21x + 15y = 6
- PGCD de 2^a − 1 et 2^b − 1

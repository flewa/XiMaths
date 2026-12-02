---
titre: Théorème de Bézout et lemme de Gauss
programmes: MPSI, MP2I, PCSI, L1
statut: au-programme
ordre: 31
notion: divisibilite-pgcd
---

## Énoncé

> **Théorème (Bézout).** Soit $a, b \in \Z$ non tous deux nuls, et $d = \operatorname{pgcd}(a, b)$.
>
> 1. Il existe $u, v \in \Z$ tels que $au + bv = d$ (**identité de Bézout**).
> 2. $a$ et $b$ sont premiers entre eux si et seulement s'il existe $u, v \in \Z$ tels que $au + bv = 1$.

> **Lemme de Gauss.** Si $a$ divise $bc$ et si $a$ est premier avec $b$, alors $a$ divise $c$.

## Idée

L'ensemble des combinaisons $au + bv$ est un sous-groupe de $\Z$, donc de la forme $d\Z$ ; son plus petit élément strictement positif est le pgcd. Le lemme de Gauss s'en déduit en multipliant une relation de Bézout par $c$.

## Démonstration

**Identité de Bézout.** Soit $H = \{au + bv : u, v \in \Z\}$. C'est un sous-groupe de $(\Z, +)$ : il contient $0$, et la différence de deux combinaisons est une combinaison. Il contient $a$ et $b$, dont l'un au moins n'est pas nul, donc des éléments strictement positifs. Soit $d$ le plus petit élément strictement positif de $H$, et $d = au_0 + bv_0$.

*$H = d\Z$.* On a $d\Z \subset H$ car $H$ est un sous-groupe. Réciproquement, soit $h \in H$ ; la division euclidienne donne $h = dq + r$ avec $0 \leq r < d$. Alors $r = h - dq \in H$, et $r \geq 0$ est plus petit que $d$ : par minimalité de $d$, $r = 0$, donc $d$ divise $h$.

*$d$ est le pgcd.* Comme $a, b \in H = d\Z$, $d$ est un diviseur commun de $a$ et $b$. Si $k$ divise $a$ et $b$, alors $k$ divise $au_0 + bv_0 = d$, donc $k \leq d$ en valeur absolue. Ainsi $d = \operatorname{pgcd}(a, b)$, et $au_0 + bv_0 = d$.

**Caractérisation des nombres premiers entre eux.** Si $\operatorname{pgcd}(a, b) = 1$, ce qui précède fournit $u, v$. Réciproquement, si $au + bv = 1$, tout diviseur commun à $a$ et $b$ divise $1$ : le pgcd vaut $1$.

**Lemme de Gauss.** Soit $a$ premier avec $b$ et divisant $bc$. Par Bézout, $au + bv = 1$ pour certains entiers $u, v$. En multipliant par $c$ :

$$
c = a(uc) + (bc)v.
$$

$a$ divise $a(uc)$ et $bc$, donc il divise $c$.

## Remarques

- **Calcul des coefficients.** L'algorithme d'Euclide étendu donne $u$ et $v$ : on remonte les divisions successives. Pour $120$ et $84$ : $120 = 84 + 36$, $84 = 2 \times 36 + 12$, $36 = 3 \times 12$, d'où $12 = 84 - 2 \times 36 = 84 - 2(120 - 84) = 3 \times 84 - 2 \times 120$.
- **Les coefficients ne sont pas uniques** : si $au + bv = d$, alors $a\left(u + k\dfrac{b}{d}\right) + b\left(v - k\dfrac{a}{d}\right) = d$ pour tout $k \in \Z$, et ce sont toutes les solutions.
- **Conséquences.** Si $a$ et $b$ sont premiers entre eux et divisent $n$, alors $ab$ divise $n$. Le **lemme d'Euclide** (un nombre premier qui divise un produit divise l'un des facteurs) est le cas particulier où $a$ est premier ; il donne l'unicité de la décomposition en facteurs premiers. L'équation $ax + by = c$ a des solutions entières si et seulement si $\operatorname{pgcd}(a, b)$ divise $c$.
- La même preuve vaut dans $\K[X]$, en remplaçant la valeur absolue par le degré : deux polynômes premiers entre eux vérifient une relation $AU + BV = 1$, qui sert dans le lemme des noyaux et la décomposition en éléments simples.

---
titre: Infinité des nombres premiers et décomposition en facteurs premiers
programmes: MPSI, MP2I, PCSI, L1
statut: au-programme
ordre: 26
notion: divisibilite-pgcd
---

## Énoncé

> **Théorème.**
>
> 1. Tout entier $n \geq 2$ a au moins un diviseur premier.
> 2. (**Euclide**) Il existe une infinité de nombres premiers.
> 3. (**Théorème fondamental de l'arithmétique**) Tout entier $n \geq 2$ s'écrit comme produit de nombres premiers, $n = p_1^{\alpha_1} \cdots p_r^{\alpha_r}$ avec $p_1 < \dots < p_r$ premiers et $\alpha_i \geq 1$, et cette écriture est unique.

Un nombre premier est un entier $p \geq 2$ dont les seuls diviseurs positifs sont $1$ et $p$.

## Idée

Le plus petit diviseur d'un entier, autre que $1$, est forcément premier. Pour l'infinité, on fabrique à partir d'une liste finie de nombres premiers un entier qu'aucun d'eux ne divise. Pour l'unicité de la décomposition, le lemme d'Euclide permet de « simplifier » un nombre premier commun aux deux écritures.

## Démonstration

### Étape 1 : existence d'un diviseur premier

Soit $n \geq 2$. L'ensemble

$$
D = \{ d \geq 2 : d \mid n \}
$$

est une partie non vide de $\N$ (elle contient $n$) : elle a un plus petit élément $p$. Si $p$ n'était pas premier, il aurait un diviseur $d$ avec $2 \leq d < p$, qui diviserait aussi $n$ : cela contredit la minimalité de $p$. Donc $p$ est premier.

### Étape 2 : infinité des nombres premiers

Supposons qu'il n'y en ait qu'un nombre fini, $p_1, \dots, p_k$, et posons

$$
N = p_1 p_2 \cdots p_k + 1 \geq 2.
$$

- Par l'étape 1, $N$ a un diviseur premier, qui est l'un des $p_i$.
- Ce $p_i$ divise $N$ et $p_1 \cdots p_k$, donc leur différence : $p_i \mid 1$.

C'est impossible.

### Étape 3 : existence de la décomposition

Par récurrence forte sur $n \geq 2$.

- Si $n$ est premier, il est sa propre décomposition.
- Sinon, $n = ab$ avec $2 \leq a, b < n$. L'hypothèse de récurrence fournit des décompositions de $a$ et de $b$ ; leur produit en est une de $n$.

### Étape 4 : unicité

**Lemme d'Euclide.** Si un nombre premier $p$ divise un produit $ab$, alors $p \mid a$ ou $p \mid b$.

En effet, si $p \nmid a$, alors $\operatorname{pgcd}(p, a) = 1$, car les seuls diviseurs positifs de $p$ sont $1$ et $p$. Le lemme de Gauss, qui vient de la relation de Bézout, donne $p \mid b$. Par récurrence, si $p$ divise un produit de plusieurs facteurs, il divise l'un d'eux.

**Récurrence forte sur $n$.** Soient deux décompositions en produits de nombres premiers, non nécessairement distincts :

$$
n = p_1 p_2 \cdots p_s = q_1 q_2 \cdots q_t.
$$

- $p_1$ divise $q_1 \cdots q_t$, donc il divise l'un des $q_j$ ; comme $q_j$ est premier, $p_1 = q_j$.
- On simplifie par $p_1$ :
  $$
  \frac{n}{p_1} = p_2 \cdots p_s = \prod_{i \neq j} q_i.
  $$
- Si $\dfrac{n}{p_1} = 1$, les deux produits sont réduits à $p_1$. Sinon, l'hypothèse de récurrence, appliquée à $\dfrac{n}{p_1} < n$, montre que les deux listes restantes sont les mêmes, à l'ordre près.

Les deux décompositions coïncident donc.

## Remarques

- La preuve d'Euclide ne dit pas que $p_1 \cdots p_k + 1$ est premier : $2 \cdot 3 \cdot 5 \cdot 7 \cdot 11 \cdot 13 + 1 = 30031 = 59 \times 509$.
- La même idée montre qu'il y a une infinité de nombres premiers congrus à $3$ modulo $4$, en considérant $4 p_1 \cdots p_k - 1$.
- On a bien plus fort : la série $\sum \dfrac{1}{p}$, sur les nombres premiers, diverge ; voir la démonstration [Divergence de la série des inverses des nombres premiers](/demonstrations/serie-des-inverses-des-premiers).
- L'unicité de la décomposition n'a rien d'évident : dans l'anneau $\Z[i\sqrt{5}]$, $6 = 2 \times 3 = (1 + i\sqrt{5})(1 - i\sqrt{5})$ donne deux décompositions différentes en irréductibles.

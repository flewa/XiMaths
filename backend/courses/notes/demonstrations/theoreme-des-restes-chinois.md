---
titre: Théorème des restes chinois
programmes: MP, MPI, L2
statut: au-programme
ordre: 40
notion: congruences
---

## Énoncé

> **Théorème (restes chinois).** Soient $m, n \geq 1$ deux entiers **premiers entre eux**.
>
> 1. Pour tous $a, b \in \Z$, le système $x \equiv a \ [m]$, $x \equiv b \ [n]$ a des solutions, et elles forment une seule classe modulo $mn$. Si $um + vn = 1$ est une relation de Bézout, $x_0 = a v n + b u m$ est une solution.
> 2. L'application $\theta : \Z/mn\Z \to \Z/m\Z \times \Z/n\Z$, $\overline{k} \mapsto (\overline{k}, \overline{k})$, est un isomorphisme d'anneaux.

## Idée

Résoudre le système revient à montrer que $\theta$ est surjective. Elle est injective grâce au lemme de Gauss, et les deux anneaux ont le même nombre d'éléments, $mn$ : elle est donc bijective. La relation de Bézout donne en plus la solution explicitement.

## Démonstration

### Étape 1 : $\theta$ est un morphisme d'anneaux bien défini

**Bien défini.** Comme $m$ et $n$ divisent $mn$ :

$$
k \equiv k' \ [mn] \implies k \equiv k' \ [m] \quad \text{et} \quad k \equiv k' \ [n] :
$$

l'image ne dépend pas du représentant choisi.

**Morphisme.** $\theta$ respecte la somme, le produit et l'unité, car la réduction modulo $m$ et la réduction modulo $n$ les respectent.

### Étape 2 : $\theta$ est injective

Si $\theta(\overline{k}) = (\overline{0}, \overline{0})$, alors $m \mid k$ et $n \mid k$. On écrit $k = mq$ :

- $n$ divise $mq$ et est premier avec $m$, donc $n \mid q$ (lemme de Gauss) ;
- donc $mn \mid k$, et $\overline{k} = \overline{0}$ dans $\Z/mn\Z$.

Le noyau du morphisme de groupes additifs $\theta$ est nul.

### Étape 3 : $\theta$ est bijective

Les deux ensembles ont $mn$ éléments, et une application injective entre deux ensembles finis de même cardinal est bijective. Le point 2 est démontré.

### Étape 4 : le système

Le point 1 traduit le point 2 : il existe une unique classe $\overline{x} \in \Z/mn\Z$ telle que $\theta(\overline{x}) = (\overline{a}, \overline{b})$. Autrement dit, les solutions du système existent et sont exactement les entiers d'une même classe modulo $mn$.

**La solution explicite.** De $um + vn = 1$, on tire $vn \equiv 1 \ [m]$ et $um \equiv 1 \ [n]$. Donc

$$
x_0 = a \, vn + b \, um \equiv a \times 1 + b \times 0 = a \ [m], \qquad x_0 \equiv a \times 0 + b \times 1 = b \ [n].
$$

## Remarques

- **Exemple.** Trouver $x$ tel que $x \equiv 2 \ [3]$, $x \equiv 3 \ [5]$ et $x \equiv 2 \ [7]$ (problème de Sunzi, IIIe siècle). Les deux premières conditions donnent $x \equiv 8 \ [15]$ ; avec $15 \equiv 1 \ [7]$, on cherche $x = 8 + 15j$ avec $8 + j \equiv 2 \ [7]$, soit $j \equiv 1 \ [7]$. Les solutions sont les $x \equiv 23 \ [105]$.
- **Plusieurs modules.** Par récurrence, le théorème s'étend à des entiers $n_1, \dots, n_r$ **deux à deux** premiers entre eux : $\Z/n_1 \cdots n_r\Z \simeq \Z/n_1\Z \times \dots \times \Z/n_r\Z$.
- **Indicatrice d'Euler.** Un isomorphisme d'anneaux envoie les inversibles sur les inversibles, donc $(\Z/mn\Z)^\times$ est en bijection avec $(\Z/m\Z)^\times \times (\Z/n\Z)^\times$, et l'indicatrice d'Euler vérifie $\varphi(mn) = \varphi(m) \varphi(n)$ pour $m$ et $n$ premiers entre eux. Avec $\varphi(p^k) = p^k - p^{k-1}$, on obtient $\varphi(n) = n \prod_{p \mid n} \left( 1 - \frac{1}{p} \right)$.
- **L'hypothèse compte.** Sans elle, le système peut n'avoir aucune solution : $x \equiv 0 \ [2]$ et $x \equiv 1 \ [4]$ sont incompatibles.

Voir aussi : [Théorème de Bézout et lemme de Gauss](/demonstrations/theoreme-de-bezout-et-lemme-de-gauss) et [Arithmétique dans ℤ](/rappels/arithmetique).

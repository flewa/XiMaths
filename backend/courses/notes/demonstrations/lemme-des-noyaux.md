---
titre: Lemme de décomposition des noyaux
programmes: MP, MPI, L2
statut: au-programme
ordre: 1
notion: reduction
---

## Énoncé

> **Théorème (lemme des noyaux).** Soient $E$ un $\K$-espace vectoriel, $u \in \mathcal{L}(E)$, et $P_1, \dots, P_r \in \K[X]$ deux à deux premiers entre eux, de produit $P = P_1 \cdots P_r$. Alors
>
> $$
> \operatorname{Ker} P(u) = \bigoplus_{i=1}^{r} \operatorname{Ker} P_i(u).
> $$
>
> De plus, les projecteurs associés à cette décomposition sont des polynômes en $u$.

Aucune hypothèse de dimension n'est nécessaire.

## Idée

Une relation de Bézout $U_1 P_1 + U_2 P_2 = 1$, évaluée en $u$, fabrique directement la décomposition de chaque vecteur : $x = U_2(u) P_2(u)(x) + U_1(u) P_1(u)(x)$. On traite deux facteurs, puis on conclut par récurrence.

## Démonstration

**Rappel.** L'application $Q \mapsto Q(u)$ est un morphisme d'anneaux de $\K[X]$ dans $\mathcal{L}(E)$, donc $(AB)(u) = A(u) \circ B(u)$ pour tous $A, B \in \K[X]$. Comme $AB = BA$ :

$$
A(u) \circ B(u) = (AB)(u) = (BA)(u) = B(u) \circ A(u).
$$

En particulier, deux polynômes en $u$ commutent.

### Étape 1 : cas de deux facteurs

Soient $P_1, P_2 \in \K[X]$ premiers entre eux et $P = P_1 P_2$. Par le théorème de Bézout, il existe $U_1, U_2 \in \K[X]$ tels que $U_1 P_1 + U_2 P_2 = 1$. En évaluant en $u$ :

$$
U_1(u) \circ P_1(u) + U_2(u) \circ P_2(u) = \mathrm{id}_E. \qquad (\ast)
$$

**(a) Les deux noyaux sont dans $\operatorname{Ker} P(u)$.**

$$
x \in \operatorname{Ker} P_1(u) \implies P(u)(x) = P_2(u)\big( P_1(u)(x) \big) = 0.
$$

Donc $\operatorname{Ker} P_1(u) \subset \operatorname{Ker} P(u)$ ; de même, $\operatorname{Ker} P_2(u) \subset \operatorname{Ker} P(u)$.

**(b) La somme est directe.** Soit $x \in \operatorname{Ker} P_1(u) \cap \operatorname{Ker} P_2(u)$. On applique $(\ast)$ à $x$ :

$$
x = U_1(u)\big( \underbrace{P_1(u)(x)}_{= 0} \big) + U_2(u)\big( \underbrace{P_2(u)(x)}_{= 0} \big) = 0.
$$

**(c) La somme est $\operatorname{Ker} P(u)$ tout entier.** Soit $x \in \operatorname{Ker} P(u)$. On pose

$$
x_1 = U_2(u) P_2(u)(x), \qquad x_2 = U_1(u) P_1(u)(x).
$$

- D'après $(\ast)$, $x = x_1 + x_2$.
- Les polynômes en $u$ commutent, donc
  $$
  P_1(u)(x_1) = U_2(u)\big( P_1(u) P_2(u)(x) \big) = U_2(u)\big( P(u)(x) \big) = 0,
  $$
  c'est-à-dire $x_1 \in \operatorname{Ker} P_1(u)$.
- De même, $x_2 \in \operatorname{Ker} P_2(u)$.

**Bilan.**

$$
\operatorname{Ker} P(u) = \operatorname{Ker} P_1(u) \oplus \operatorname{Ker} P_2(u),
$$

et le projecteur sur $\operatorname{Ker} P_1(u)$ parallèlement à $\operatorname{Ker} P_2(u)$ est la restriction de $U_2(u) P_2(u)$ : c'est un polynôme en $u$.

### Étape 2 : récurrence sur $r$

Le cas $r = 1$ est évident, et le cas $r = 2$ est l'étape 1. Soit $r \geq 3$ ; on suppose le résultat vrai pour $r - 1$ facteurs. Soient $P_1, \dots, P_r$ deux à deux premiers entre eux, et

$$
Q = P_2 \cdots P_r, \qquad P = P_1 Q.
$$

- $P_1$ est premier avec $Q$ : un produit de polynômes premiers avec $P_1$ est premier avec $P_1$ (conséquence du lemme de Gauss).
- L'étape 1, appliquée à $P_1$ et $Q$, donne
  $$
  \operatorname{Ker} P(u) = \operatorname{Ker} P_1(u) \oplus \operatorname{Ker} Q(u).
  $$
- L'hypothèse de récurrence, appliquée à $P_2, \dots, P_r$, donne
  $$
  \operatorname{Ker} Q(u) = \bigoplus_{i=2}^{r} \operatorname{Ker} P_i(u).
  $$

Par associativité des sommes directes :

$$
\operatorname{Ker} P(u) = \bigoplus_{i=1}^{r} \operatorname{Ker} P_i(u).
$$

Les projecteurs associés sont des composées de polynômes en $u$, donc des polynômes en $u$.

## Remarques

- Si $P$ annule $u$, alors $\operatorname{Ker} P(u) = E$ : on obtient une décomposition de tout l'espace en sous-espaces stables par $u$. C'est le point de départ de la caractérisation des endomorphismes diagonalisables et des sous-espaces caractéristiques.
- L'hypothèse « deux à deux premiers entre eux » est indispensable : pour $u = 0$ et $P_1 = P_2 = X$, on a $\operatorname{Ker} P_1(u) = \operatorname{Ker} P_2(u) = E$, et la somme n'est pas directe dès que $E \neq \{0\}$.

Voir aussi : [Théorème de Bézout et lemme de Gauss](/demonstrations/theoreme-de-bezout-et-lemme-de-gauss) et [Réduction des endomorphismes](/rappels/reduction).

---
titre: Théorème du rang
programmes: MPSI, MP2I, PCSI, PTSI, L1
statut: au-programme
ordre: 25
notion: applications-lineaires
---

## Énoncé

> **Théorème du rang.** Soit $E$ un $\K$-espace vectoriel de **dimension finie**, $F$ un $\K$-espace vectoriel et $u \in \mathcal{L}(E, F)$. Alors $\operatorname{Im} u$ est de dimension finie et
>
> $$
> \dim E = \dim \operatorname{Ker} u + \operatorname{rg} u.
> $$
>
> Plus précisément, tout supplémentaire $S$ de $\operatorname{Ker} u$ dans $E$ est isomorphe à $\operatorname{Im} u$ par la restriction de $u$.

## Idée

Ce que $u$ « écrase » est le noyau. Sur un supplémentaire du noyau, $u$ ne perd plus rien : elle y est injective, et elle atteint déjà toute l'image. Les dimensions se lisent alors sur cette décomposition.

## Démonstration

Comme $E$ est de dimension finie, $\operatorname{Ker} u$ admet un supplémentaire $S$ :

$$
E = \operatorname{Ker} u \oplus S, \qquad \text{d'où} \qquad \dim E = \dim \operatorname{Ker} u + \dim S.
$$

Soit $v : S \to \operatorname{Im} u$ la restriction de $u$ à $S$, à l'arrivée dans $\operatorname{Im} u$ ; elle est linéaire.

**$v$ est injective.** Soit $x \in S$ tel que $v(x) = 0$. Alors $u(x) = 0$, donc

$$
x \in \operatorname{Ker} u \cap S = \{0\}.
$$

**$v$ est surjective.** Soit $y \in \operatorname{Im} u$ : $y = u(x)$ avec $x \in E$. On décompose $x = k + s$, avec $k \in \operatorname{Ker} u$ et $s \in S$. Alors

$$
y = u(k) + u(s) = u(s) = v(s).
$$

**Conclusion.** $v$ est un isomorphisme de $S$ sur $\operatorname{Im} u$. En particulier, $\operatorname{Im} u$ est de dimension finie, et

$$
\operatorname{rg} u = \dim \operatorname{Im} u = \dim S = \dim E - \dim \operatorname{Ker} u.
$$

## Remarques

- **Version matricielle.** Pour $A \in \mathcal{M}_{n,p}(\K)$, $p = \dim \operatorname{Ker} A + \operatorname{rg} A$ : le nombre d'inconnues d'un système homogène $AX = 0$ est la somme du rang et de la dimension de l'espace des solutions.
- **Caractérisation des isomorphismes.** Si $\dim E = \dim F$ est finie, alors $u$ injective $\iff$ $u$ surjective $\iff$ $u$ bijective. Pour une matrice carrée, il suffit d'un inverse à gauche (ou à droite) pour qu'elle soit inversible.
- **C'est faux en dimension infinie.** Sur $\K[X]$, la dérivation $P \mapsto P'$ est surjective mais pas injective, et $P \mapsto XP$ est injective mais pas surjective.
- Le théorème du rang ne dit pas que $\operatorname{Ker} u$ et $\operatorname{Im} u$ sont supplémentaires quand $F = E$ : pour $u : (x, y) \mapsto (y, 0)$ sur $\R^2$, on a $\operatorname{Ker} u = \operatorname{Im} u = \R \times \{0\}$.

Voir aussi : [Espaces vectoriels et applications linéaires](/rappels/applications-lineaires) et [Matrices](/rappels/calcul-matriciel).

---
titre: Théorème de Wilson
programmes: MPSI, MP2I, MP, L1, L2
statut: hors-programme
ordre: 41
notion: congruences
---

## Énoncé

> **Théorème (Wilson).** Un entier $p \geq 2$ est premier si et seulement si
>
> $$
> (p - 1)! \equiv -1 \ [p].
> $$

Exemple : pour $p = 7$, $6! = 720$ et $720 + 1 = 721 = 7 \times 103$.

## Idée

Modulo un nombre premier $p$, chaque entier de $1$ à $p - 1$ a un inverse. Dans le produit $(p - 1)!$, on regroupe chaque facteur avec son inverse : ces paires valent $1$, et il ne reste que les facteurs qui sont leur propre inverse, $1$ et $p - 1$. Pour la réciproque, un diviseur strict de $p$ diviserait à la fois $(p - 1)!$ et $(p - 1)! + 1$.

## Démonstration

**Si $p$ est premier.** Pour $p = 2$, $1! = 1 \equiv -1 \ [2]$. Supposons $p \geq 3$ et notons $A = \{ 1, 2, \dots, p - 1 \}$.

*Inverses.* Pour $a \in A$, $a$ est premier avec $p$ ; une relation de Bézout $au + pv = 1$ montre qu'il existe $a' \in A$ tel que $a a' \equiv 1 \ [p]$ (le reste de $u$ modulo $p$, qui n'est pas nul). Cet $a'$ est unique dans $A$ : si $a a' \equiv a a'' \ [p]$, alors $p$ divise $a(a' - a'')$, donc $a' - a''$ par le lemme d'Euclide, et $a' = a''$ puisque $|a' - a''| < p$. De plus $(a')' = a$.

*Éléments égaux à leur inverse.* On a $a' = a$ si et seulement si $a^2 \equiv 1 \ [p]$, c'est-à-dire si $p$ divise $(a - 1)(a + 1)$, donc divise $a - 1$ ou $a + 1$. Dans $A$, cela donne $a = 1$ ou $a = p - 1$.

*Regroupement.* Les éléments de $\{ 2, \dots, p - 2 \}$ se répartissent donc en paires $\{ a, a' \}$ avec $a \neq a'$, et le produit de chaque paire est congru à $1$. Ainsi $2 \times 3 \times \cdots \times (p - 2) \equiv 1 \ [p]$, et

$$
(p - 1)! \equiv 1 \times 1 \times (p - 1) \equiv -1 \ [p].
$$

**Si $p$ n'est pas premier.** Écrivons $p = ab$ avec $1 < a < p$. Comme $a \leq p - 1$, $a$ divise $(p - 1)!$. Si l'on avait $(p - 1)! \equiv -1 \ [p]$, alors $p$, donc $a$, diviserait $(p - 1)! + 1$, et $a$ diviserait la différence $1$ : c'est impossible puisque $a > 1$.

## Remarques

- **Avec les polynômes.** Dans le corps $\Z/p\Z$, le [petit théorème de Fermat](/demonstrations/petit-theoreme-de-fermat) dit que $\overline{1}, \dots, \overline{p - 1}$ sont les $p - 1$ racines de $X^{p-1} - \overline{1}$, donc $X^{p-1} - \overline{1} = \prod_{a=1}^{p-1} (X - \overline{a})$. En comparant les coefficients constants : $-\overline{1} = (-1)^{p-1} \, \overline{(p - 1)!}$, ce qui redonne le théorème pour $p$ impair.
- **Un test de primalité inutilisable.** Le critère caractérise exactement les nombres premiers, mais calculer $(p - 1)!$ modulo $p$ demande $p - 2$ multiplications : bien plus lent que d'essayer les diviseurs jusqu'à $\sqrt{p}$.
- **Nombres composés.** Si $n > 4$ n'est pas premier, on a même $(n - 1)! \equiv 0 \ [n]$. Pour $n = 4$, $3! = 6 \equiv 2 \ [4]$.

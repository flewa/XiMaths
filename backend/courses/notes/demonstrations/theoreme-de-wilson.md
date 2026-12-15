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

### Sens direct : $p$ premier

Pour $p = 2$, $1! = 1 \equiv -1 \ [2]$. On suppose $p \geq 3$ et on note $A = \{ 1, 2, \dots, p - 1 \}$.

**Inverses.** Soit $a \in A$ ; $a$ est premier avec $p$.

- *Existence.* Une relation de Bézout $au + pv = 1$ fournit $a' \in A$ tel que $a a' \equiv 1 \ [p]$ : le reste de $u$ modulo $p$, qui n'est pas nul.
- *Unicité dans $A$.*
  $$
  a a' \equiv a a'' \ [p] \implies p \mid a(a' - a'') \implies p \mid a' - a'' \implies a' = a'',
  $$
  par le lemme d'Euclide, puis $|a' - a''| < p$.
- De plus, $(a')' = a$.

**Éléments égaux à leur inverse.**

$$
a' = a \iff a^2 \equiv 1 \ [p] \iff p \mid (a - 1)(a + 1) \iff p \mid a - 1 \ \text{ou} \ p \mid a + 1.
$$

Dans $A$, cela donne $a = 1$ ou $a = p - 1$.

**Regroupement.** Les éléments de $\{ 2, \dots, p - 2 \}$ se répartissent donc en paires $\{ a, a' \}$ avec $a \neq a'$, et le produit de chaque paire est congru à $1$. Ainsi $2 \times 3 \times \cdots \times (p - 2) \equiv 1 \ [p]$, et

$$
(p - 1)! \equiv 1 \times 1 \times (p - 1) \equiv -1 \ [p].
$$

### Réciproque : $p$ non premier

On écrit $p = ab$ avec $1 < a < p$. Comme $a \leq p - 1$, $a$ divise $(p - 1)!$. Si l'on avait $(p - 1)! \equiv -1 \ [p]$, alors

$$
a \mid p \quad \text{et} \quad p \mid (p - 1)! + 1 \implies a \mid (p - 1)! + 1.
$$

Comme $a \mid (p - 1)!$, $a$ diviserait la différence $1$ : c'est impossible puisque $a > 1$.

## Remarques

- **Avec les polynômes.** Dans le corps $\Z/p\Z$, le [petit théorème de Fermat](/demonstrations/petit-theoreme-de-fermat) dit que $\overline{1}, \dots, \overline{p - 1}$ sont les $p - 1$ racines de $X^{p-1} - \overline{1}$, donc $X^{p-1} - \overline{1} = \prod_{a=1}^{p-1} (X - \overline{a})$. En comparant les coefficients constants : $-\overline{1} = (-1)^{p-1} \, \overline{(p - 1)!}$, ce qui redonne le théorème pour $p$ impair.
- **Un test de primalité inutilisable.** Le critère caractérise exactement les nombres premiers, mais calculer $(p - 1)!$ modulo $p$ demande $p - 2$ multiplications : bien plus lent que d'essayer les diviseurs jusqu'à $\sqrt{p}$.
- **Nombres composés.** Si $n > 4$ n'est pas premier, on a même $(n - 1)! \equiv 0 \ [n]$. Pour $n = 4$, $3! = 6 \equiv 2 \ [4]$.

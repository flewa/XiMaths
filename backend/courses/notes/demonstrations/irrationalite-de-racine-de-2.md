---
titre: Irrationalité de √2
programmes: MPSI, MP2I, PCSI, PTSI, BCPST1, L1
statut: au-programme
ordre: 28
notion: nombres-reels
---

## Énoncé

> **Théorème.** Le nombre $\sqrt{2}$ est irrationnel : il n'existe pas d'entiers $p$ et $q$, avec $q \neq 0$, tels que $\sqrt{2} = \dfrac{p}{q}$.

Plus généralement, pour $n \in \N$, $\sqrt{n}$ est rationnel si et seulement si $n$ est un carré parfait.

## Idée

On suppose $\sqrt{2} = \dfrac{p}{q}$ sous forme **irréductible**. L'égalité $p^2 = 2q^2$ force $p$ à être pair, puis $q$ aussi : la fraction n'était pas irréductible.

## Démonstration

Supposons par l'absurde que $\sqrt{2} = \dfrac{p}{q}$ avec $p, q$ entiers et $q \geq 1$.

- Quitte à simplifier la fraction, $p$ et $q$ n'ont pas de diviseur commun autre que $1$.
- $p \geq 1$, puisque $\sqrt{2} > 0$.

En élevant au carré :

$$
p^2 = 2 q^2.
$$

**$p$ est pair.** Le carré d'un entier impair est impair : $(2k + 1)^2 = 4k^2 + 4k + 1$. Comme $p^2 = 2q^2$ est pair, $p$ est pair : $p = 2m$ avec $m$ entier.

**$q$ est pair.** En reportant :

$$
4m^2 = 2q^2 \implies q^2 = 2m^2,
$$

donc $q^2$ est pair, et par le même argument $q$ est pair.

**Contradiction.** $2$ divise à la fois $p$ et $q$, ce qui contredit l'irréductibilité de $\dfrac{p}{q}$. Donc $\sqrt{2}$ est irrationnel.

### Généralisation

Soit $n \in \N$. Supposons $\sqrt{n} = \dfrac{p}{q}$ avec $p, q \geq 1$ premiers entre eux. Alors

$$
p^2 = n q^2, \qquad \text{donc} \qquad q^2 \mid p^2.
$$

Comme $\operatorname{pgcd}(p, q) = 1$, on a aussi $\operatorname{pgcd}(p^2, q^2) = 1$ : un facteur premier commun à $p^2$ et $q^2$ diviserait $p$ et $q$. Donc $q^2 = 1$, $q = 1$, et $n = p^2$ est un carré parfait.

Réciproquement, si $n = p^2$, alors $\sqrt{n} = p$ est rationnel.

## Remarques

- **Autre preuve, par descente infinie.** Si $\sqrt{2} = \dfrac{p}{q}$ avec $q \geq 1$ minimal, alors $\sqrt{2} = \dfrac{2q - p}{p - q}$, et l'encadrement $1 < \sqrt{2} < 2$ donne $0 < p - q < q$ : un dénominateur plus petit, contradiction.
- La même méthode montre que $\sqrt[3]{2}$, $\sqrt{3}$ ou $\log_{10} 2$ sont irrationnels ; pour $\log_{10} 2 = \dfrac{p}{q}$, on aurait $10^p = 2^q$, impossible puisque $5$ divise le membre de gauche et pas celui de droite.
- L'irrationalité de $e$ et de $\pi$ demande d'autres idées : voir la démonstration [Irrationalité de e et de π](/demonstrations/irrationalite-de-e-et-de-pi).
- Il y a « beaucoup plus » d'irrationnels que de rationnels : $\Q$ est dénombrable, $\R \setminus \Q$ ne l'est pas, et les deux sont denses dans $\R$.

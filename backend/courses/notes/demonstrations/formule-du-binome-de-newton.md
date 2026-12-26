---
titre: Formule du binôme de Newton
programmes: MPSI, MP2I, PCSI, PTSI, BCPST1, L1
statut: au-programme
ordre: 33
notion: denombrement
titre_seo: Binôme de Newton : formule, démonstration et exemples
description: La formule du binôme de Newton et ses deux démonstrations, les développements de (a + b)³ à (a − b)ⁿ, les puissances de matrices et la version généralisée.
---

## Énoncé

> **Théorème (binôme de Newton).** Soit $A$ un anneau, par exemple $\R$, $\C$ ou $\mathcal{M}_n(\K)$, et $a, b \in A$ tels que $ab = ba$. Pour tout $n \in \N$ :
>
> $$
> (a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^k b^{n-k}.
> $$

On rappelle que $\dbinom{n}{k} = \dfrac{n!}{k!(n - k)!}$ pour $0 \leq k \leq n$, et $\dbinom{n}{k} = 0$ sinon.

Les premiers développements, à connaître :

$$
\begin{aligned}
(a + b)^3 &= a^3 + 3a^2 b + 3ab^2 + b^3, \\
(a + b)^4 &= a^4 + 4a^3 b + 6a^2 b^2 + 4ab^3 + b^4.
\end{aligned}
$$

En remplaçant $b$ par $-b$, les signes alternent :

$$
(a - b)^n = \sum_{k=0}^{n} (-1)^{n-k} \binom{n}{k} a^k b^{n-k}, \qquad (a - b)^3 = a^3 - 3a^2 b + 3ab^2 - b^3.
$$

## Idée

Deux preuves. Par récurrence, à l'aide de la **formule de Pascal** $\dbinom{n}{k - 1} + \dbinom{n}{k} = \dbinom{n + 1}{k}$. Par dénombrement : en développant le produit de $n$ facteurs $(a + b)$, chaque terme $a^k b^{n-k}$ correspond au choix des $k$ facteurs dans lesquels on prend $a$.

## Démonstration

### Étape 1 : formule de Pascal

Pour $1 \leq k \leq n$ :

$$
\begin{aligned}
\binom{n}{k - 1} + \binom{n}{k} &= \frac{n!}{(k - 1)!(n - k + 1)!} + \frac{n!}{k!(n - k)!} \\
&= \frac{n! \, \big(k + (n - k + 1)\big)}{k!(n - k + 1)!} = \frac{(n + 1)!}{k!(n + 1 - k)!} = \binom{n + 1}{k}.
\end{aligned}
$$

Elle reste vraie pour $k = 0$ et $k = n + 1$, avec la convention $\dbinom{n}{k} = 0$ hors de $[\![0, n]\!]$.

### Étape 2 : récurrence sur $n$

**Initialisation.** Pour $n = 0$, les deux membres valent $1$.

**Hérédité.** On suppose la formule vraie au rang $n$. Comme $a$ et $b$ commutent :

$$
(a + b)^{n+1} = (a + b) \sum_{k=0}^{n} \binom{n}{k} a^k b^{n-k} = \sum_{k=0}^{n} \binom{n}{k} a^{k+1} b^{n-k} + \sum_{k=0}^{n} \binom{n}{k} a^k b^{n+1-k}.
$$

On pose $j = k + 1$ dans la première somme et $j = k$ dans la seconde. Avec la convention $\dbinom{n}{-1} = \dbinom{n}{n+1} = 0$ :

$$
\begin{aligned}
(a + b)^{n+1} &= \sum_{j=1}^{n+1} \binom{n}{j - 1} a^j b^{n+1-j} + \sum_{j=0}^{n} \binom{n}{j} a^j b^{n+1-j} \\
&= \sum_{j=0}^{n+1} \left( \binom{n}{j - 1} + \binom{n}{j} \right) a^j b^{n+1-j}.
\end{aligned}
$$

Par la formule de Pascal, le coefficient vaut $\dbinom{n + 1}{j}$ : c'est la formule au rang $n + 1$.

### Preuve combinatoire, pour des nombres

On développe le produit de $n$ facteurs

$$
(a + b)(a + b) \cdots (a + b).
$$

- On obtient $2^n$ produits : un par façon de choisir, dans chaque facteur, $a$ ou $b$.
- Un produit vaut $a^k b^{n-k}$ si et seulement si on a choisi $a$ dans exactement $k$ facteurs.
- Il y a $\dbinom{n}{k}$ tels choix : c'est le nombre de parties à $k$ éléments d'un ensemble à $n$ éléments.

## Exemples

### Un coefficient dans un développement

*Quel est le coefficient de $x^3$ dans $(2x - 1)^5$ ?*

Avec $a = 2x$ et $b = -1$, le terme en $x^3$ est celui de $k = 3$ : $\dbinom{5}{3} (2x)^3 (-1)^2 = 10 \times 8x^3$. Le coefficient est $80$.

### La puissance d'une matrice

Soit $A = \begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{pmatrix}$. On écrit $A = I_3 + N$ avec

$$
N = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{pmatrix}, \qquad N^2 = \begin{pmatrix} 0 & 0 & 1 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix}, \qquad N^3 = 0.
$$

$I_3$ et $N$ **commutent**, donc la formule s'applique, et seuls les termes $k = 0, 1, 2$ restent. Pour tout $p \in \N$ :

$$
A^p = I_3 + pN + \frac{p(p - 1)}{2} N^2 = \begin{pmatrix} 1 & p & \frac{p(p-1)}{2} \\ 0 & 1 & p \\ 0 & 0 & 1 \end{pmatrix}.
$$

## Remarques

- **Sommes classiques.** Avec $a = b = 1$, $\sum_k \dbinom{n}{k} = 2^n$ ; avec $a = -1$, $b = 1$, $\sum_k (-1)^k \dbinom{n}{k} = 0$ pour $n \geq 1$. En dérivant $(1 + x)^n$ puis en prenant $x = 1$, $\sum_k k \dbinom{n}{k} = n 2^{n-1}$.
- **L'hypothèse $ab = ba$ est indispensable.** Pour des matrices, $(A + B)^2 = A^2 + AB + BA + B^2$, qui ne vaut $A^2 + 2AB + B^2$ que si $A$ et $B$ commutent.
- **Triangle de Pascal.** La formule de Pascal permet de calculer les coefficients ligne par ligne : $1$ ; $1, 1$ ; $1, 2, 1$ ; $1, 3, 3, 1$ ; $1, 4, 6, 4, 1$.
- **Formule généralisée.** Pour $\alpha \in \R$ et $x \in \, ]{-}1, 1[$,
  $$(1 + x)^\alpha = \sum_{k=0}^{+\infty} \frac{\alpha(\alpha - 1) \cdots (\alpha - k + 1)}{k!} \, x^k.$$
  C'est une [série entière](/rappels/series-entieres), qui ne se termine pas si $\alpha \notin \N$. Par exemple, $\dfrac{1}{1 + x} = 1 - x + x^2 - \cdots$ et $\sqrt{1 + x} = 1 + \dfrac{x}{2} - \dfrac{x^2}{8} + \cdots$
- **La même forme ailleurs.** La dérivée $n$-ième d'un produit a les mêmes coefficients : c'est la [formule de Leibniz](/articles/formule-de-leibniz).

Voir aussi : [Sommes et produits usuels](/rappels/sommes-usuelles) et [Dénombrement](/rappels/denombrement).

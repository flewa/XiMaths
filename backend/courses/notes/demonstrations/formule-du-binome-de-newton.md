---
titre: Formule du binôme de Newton
programmes: MPSI, MP2I, PCSI, PTSI, BCPST1, L1
statut: au-programme
ordre: 33
notion: denombrement
---

## Énoncé

> **Théorème (binôme de Newton).** Soit $A$ un anneau, par exemple $\R$, $\C$ ou $\mathcal{M}_n(\K)$, et $a, b \in A$ tels que $ab = ba$. Pour tout $n \in \N$ :
>
> $$
> (a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^k b^{n-k}.
> $$

On rappelle que $\dbinom{n}{k} = \dfrac{n!}{k!(n - k)!}$ pour $0 \leq k \leq n$, et $\dbinom{n}{k} = 0$ sinon.

## Idée

Deux preuves. Par récurrence, à l'aide de la **formule de Pascal** $\dbinom{n}{k - 1} + \dbinom{n}{k} = \dbinom{n + 1}{k}$. Par dénombrement : en développant le produit de $n$ facteurs $(a + b)$, chaque terme $a^k b^{n-k}$ correspond au choix des $k$ facteurs dans lesquels on prend $a$.

## Démonstration

**Formule de Pascal.** Pour $1 \leq k \leq n$ :

$$
\binom{n}{k - 1} + \binom{n}{k} = \frac{n!}{(k - 1)!(n - k + 1)!} + \frac{n!}{k!(n - k)!} = \frac{n! \, \big(k + (n - k + 1)\big)}{k!(n - k + 1)!} = \frac{(n + 1)!}{k!(n + 1 - k)!} = \binom{n + 1}{k}.
$$

Elle reste vraie pour $k = 0$ et $k = n + 1$ avec la convention $\dbinom{n}{k} = 0$ hors de $[\![0, n]\!]$.

**Récurrence sur $n$.** Pour $n = 0$, les deux membres valent $1$. Supposons la formule vraie au rang $n$. Comme $a$ et $b$ commutent :

$$
(a + b)^{n+1} = (a + b) \sum_{k=0}^{n} \binom{n}{k} a^k b^{n-k} = \sum_{k=0}^{n} \binom{n}{k} a^{k+1} b^{n-k} + \sum_{k=0}^{n} \binom{n}{k} a^k b^{n+1-k}.
$$

Dans la première somme, on pose $j = k + 1$ ; dans la seconde, on garde $j = k$ :

$$
(a + b)^{n+1} = \sum_{j=1}^{n+1} \binom{n}{j - 1} a^j b^{n+1-j} + \sum_{j=0}^{n} \binom{n}{j} a^j b^{n+1-j} = \sum_{j=0}^{n+1} \left( \binom{n}{j - 1} + \binom{n}{j} \right) a^j b^{n+1-j},
$$

en utilisant la convention $\dbinom{n}{-1} = \dbinom{n}{n+1} = 0$. Par la formule de Pascal, le coefficient vaut $\dbinom{n + 1}{j}$ : c'est la formule au rang $n + 1$.

**Preuve combinatoire, pour des nombres.** Dans $(a + b)(a + b) \cdots (a + b)$, avec $n$ facteurs, le développement complet donne $2^n$ produits : un par façon de choisir, dans chaque facteur, $a$ ou $b$. Le produit vaut $a^k b^{n-k}$ si et seulement si on a choisi $a$ dans exactement $k$ facteurs ; il y a $\dbinom{n}{k}$ tels choix, nombre de parties à $k$ éléments d'un ensemble à $n$ éléments.

## Remarques

- **Sommes classiques.** Avec $a = b = 1$, $\sum_k \dbinom{n}{k} = 2^n$ ; avec $a = -1$, $b = 1$, $\sum_k (-1)^k \dbinom{n}{k} = 0$ pour $n \geq 1$. En dérivant $(1 + x)^n$ puis en prenant $x = 1$, $\sum_k k \dbinom{n}{k} = n 2^{n-1}$.
- **L'hypothèse $ab = ba$ est indispensable.** Pour des matrices, $(A + B)^2 = A^2 + AB + BA + B^2$, qui ne vaut $A^2 + 2AB + B^2$ que si $A$ et $B$ commutent. Usage typique : $(I_n + N)^k$ avec $N$ nilpotente, puisque $I_n$ commute avec tout.
- **Triangle de Pascal.** La formule de Pascal permet de calculer les coefficients ligne par ligne : $1$ ; $1, 1$ ; $1, 2, 1$ ; $1, 3, 3, 1$ ; $1, 4, 6, 4, 1$.
- **Généralisation.** Pour $\alpha$ réel quelconque, $(1 + x)^\alpha = \sum_{k \geq 0} \dfrac{\alpha(\alpha - 1) \cdots (\alpha - k + 1)}{k!} x^k$ pour $|x| < 1$ : c'est une série entière, qui ne se termine pas si $\alpha \notin \N$.

---
titre: Déterminant de Vandermonde : démonstrations et applications
programmes: MPSI, MP2I, L1
ordre: 6
notion: determinants
statut: au-programme
titre_seo: Déterminant de Vandermonde : preuve et applications
description: La formule de Vandermonde, deux démonstrations (par un polynôme, par opérations sur les colonnes), puis trois applications, dont l'interpolation de Lagrange.
---

## Énoncé

Dans toute la page, $\K$ désigne $\R$ ou $\C$.

> **Théorème (déterminant de Vandermonde).** Soient $n \geq 1$ et $x_1, \dots, x_n \in \K$. On pose
>
> $$
> V(x_1, \dots, x_n) = \begin{vmatrix} 1 & x_1 & x_1^2 & \cdots & x_1^{n-1} \\ 1 & x_2 & x_2^2 & \cdots & x_2^{n-1} \\ \vdots & \vdots & \vdots & & \vdots \\ 1 & x_n & x_n^2 & \cdots & x_n^{n-1} \end{vmatrix}.
> $$
>
> Alors
>
> $$
> V(x_1, \dots, x_n) = \prod_{1 \leq i < j \leq n} (x_j - x_i).
> $$

> **Corollaire.** La matrice de Vandermonde $\big( x_i^{\, j-1} \big)_{1 \leq i, j \leq n}$ est inversible si et seulement si $x_1, \dots, x_n$ sont deux à deux distincts.

Le corollaire est immédiat : un produit est nul si et seulement si l'un de ses facteurs l'est.

Pour $n = 1$, le produit est vide et vaut $1$. Les premiers cas utiles sont

$$
V(a, b) = b - a, \qquad V(a, b, c) = (b - a)(c - a)(c - b).
$$

Le déterminant ne change pas par transposition : la même formule vaut si les puissances sont rangées en lignes.

## Idée

**Première preuve.** On fixe $x_1, \dots, x_{n-1}$ et on remplace $x_n$ par une variable $X$. Le déterminant devient un polynôme en $X$, dont on connaît $n - 1$ racines : si $X = x_i$, deux lignes sont égales.

**Seconde preuve.** On fait apparaître des zéros sur la première ligne en retranchant à chaque colonne $x_1$ fois la précédente. Les facteurs $x_i - x_1$ sortent alors de chaque ligne, et il reste un déterminant de Vandermonde plus petit.

## Démonstration

### Première preuve : par un polynôme

On raisonne par récurrence sur $n$. Pour $n = 1$, $V(x_1) = 1$.

Soit $n \geq 2$. On suppose la formule vraie pour $n - 1$ éléments quelconques de $\K$.

**Cas où deux des nombres $x_1, \dots, x_{n-1}$ sont égaux.** La matrice a deux lignes égales, donc $V(x_1, \dots, x_n) = 0$. Le produit contient un facteur nul : les deux membres sont égaux.

**Cas où $x_1, \dots, x_{n-1}$ sont deux à deux distincts.** On pose

$$
P(X) = V(x_1, \dots, x_{n-1}, X).
$$

*Degré.* On développe selon la dernière ligne, $(1, X, \dots, X^{n-1})$. Les mineurs ne contiennent pas $X$ : $P$ est donc un polynôme de degré au plus $n - 1$. Son coefficient en $X^{n-1}$ est le déterminant obtenu en supprimant la dernière ligne et la dernière colonne, affecté du signe $(-1)^{n+n} = 1$ : c'est $V(x_1, \dots, x_{n-1})$.

*Racines.* Pour $1 \leq i \leq n - 1$, $P(x_i)$ est le déterminant d'une matrice dont les lignes $i$ et $n$ sont égales, donc $P(x_i) = 0$.

Ainsi $P$ est divisible par $\displaystyle\prod_{i=1}^{n-1} (X - x_i)$, qui est unitaire de degré $n - 1$. Comme $\deg P \leq n - 1$, le quotient est une constante, égale au coefficient de $X^{n-1}$ :

$$
P(X) = V(x_1, \dots, x_{n-1}) \prod_{i=1}^{n-1} (X - x_i).
$$

On prend $X = x_n$, puis on applique l'hypothèse de récurrence :

$$
V(x_1, \dots, x_n) = \prod_{1 \leq i < j \leq n - 1} (x_j - x_i) \times \prod_{i=1}^{n-1} (x_n - x_i) = \prod_{1 \leq i < j \leq n} (x_j - x_i).
$$

### Seconde preuve : par opérations sur les colonnes

Soit $n \geq 2$. Pour $j = n$, puis $j = n - 1$, et ainsi de suite jusqu'à $j = 2$, **dans cet ordre**, on effectue l'opération

$$
C_j \leftarrow C_j - x_1 C_{j-1}.
$$

Chacune utilise une colonne qui n'a pas encore été modifiée, et aucune ne change le déterminant. Pour $j \geq 2$, le coefficient de la ligne $i$ et de la colonne $j$ devient

$$
x_i^{\, j-1} - x_1 x_i^{\, j-2} = (x_i - x_1) \, x_i^{\, j-2}.
$$

La première ligne est maintenant $(1, 0, \dots, 0)$. On développe selon cette ligne, puis on met $x_i - x_1$ en facteur dans la ligne de $x_i$, pour $2 \leq i \leq n$ :

$$
V(x_1, \dots, x_n) = \prod_{i=2}^{n} (x_i - x_1) \times V(x_2, \dots, x_n).
$$

Une récurrence sur $n$ termine la preuve : le premier produit contient les facteurs $x_j - x_i$ pour $i = 1$, et $V(x_2, \dots, x_n)$ tous ceux pour lesquels $2 \leq i < j$.

## Exemples

### Un calcul direct

$$
\begin{vmatrix} 1 & 1 & 1 \\ 1 & 2 & 4 \\ 1 & 4 & 16 \end{vmatrix} = V(1, 2, 4) = (2 - 1)(4 - 1)(4 - 2) = 6.
$$

### Un déterminant de Vandermonde caché

Soient $a, b, c \in \K$ et

$$
D = \begin{vmatrix} 1 & a & bc \\ 1 & b & ca \\ 1 & c & ab \end{vmatrix}.
$$

On pose $s = a + b + c$ et $q = ab + bc + ca$. Comme $q = bc + a(b + c) = bc + a(s - a)$, on a

$$
bc = q - sa + a^2,
$$

et de même $ca = q - sb + b^2$ et $ab = q - sc + c^2$. L'opération $C_3 \leftarrow C_3 - q \, C_1 + s \, C_2$ ne change pas le déterminant et remplace la troisième colonne par celle des carrés :

$$
D = V(a, b, c) = (b - a)(c - a)(c - b).
$$

## Applications

### Interpolation de Lagrange

> **Proposition.** Soient $x_1, \dots, x_n \in \K$ deux à deux distincts et $y_1, \dots, y_n \in \K$. Il existe un unique polynôme $P \in \K_{n-1}[X]$ tel que $P(x_i) = y_i$ pour tout $i \in \{1, \dots, n\}$.

*Preuve.* On écrit $P = a_0 + a_1 X + \dots + a_{n-1} X^{n-1}$. Les conditions $P(x_i) = y_i$ forment un système linéaire de $n$ équations d'inconnues $a_0, \dots, a_{n-1}$, dont la matrice est celle de Vandermonde. Elle est inversible, donc le système a une unique solution.

La matrice de Vandermonde est en fait la matrice de l'application linéaire

$$
\varphi : \K_{n-1}[X] \to \K^n, \qquad P \mapsto \big( P(x_1), \dots, P(x_n) \big)
$$

dans les bases canoniques. Son inverse contient donc, en colonnes, les coefficients des **polynômes de Lagrange**

$$
L_j = \prod_{\substack{1 \leq i \leq n \\ i \neq j}} \frac{X - x_i}{x_j - x_i},
$$

puisque $\varphi(L_j)$ est le $j$-ième vecteur de la base canonique de $\K^n$.

### Une famille libre d'exponentielles

*Soient $\lambda_1, \dots, \lambda_n \in \C$ deux à deux distincts. Les fonctions $f_k : t \mapsto e^{\lambda_k t}$, de $\R$ dans $\C$, forment une famille libre.*

Soient $c_1, \dots, c_n \in \C$ tels que $c_1 f_1 + \dots + c_n f_n = 0$. On dérive $j$ fois, pour $0 \leq j \leq n - 1$, puis on prend $t = 0$ :

$$
\sum_{k=1}^{n} c_k \lambda_k^{\, j} = 0 \qquad (0 \leq j \leq n - 1).
$$

La matrice de ce système est la transposée d'une matrice de Vandermonde. Les $\lambda_k$ étant distincts, elle est inversible, et $c_1 = \dots = c_n = 0$.

### Un critère de nilpotence (MP, L2)

*Soit $A \in \mathcal{M}_n(\C)$ telle que $\operatorname{tr}(A^k) = 0$ pour tout $k \in \{1, \dots, n\}$. Alors $A$ est nilpotente.*

On suppose par l'absurde que $A$ a des valeurs propres non nulles. Soient $\mu_1, \dots, \mu_r$ ces valeurs propres, deux à deux distinctes, et $m_1, \dots, m_r \geq 1$ leurs multiplicités, avec $1 \leq r \leq n$. Dans $\C$, $A$ est trigonalisable : $A^k$ est semblable à une matrice triangulaire dont la diagonale contient les puissances $k$-ièmes des valeurs propres, répétées selon leur multiplicité. Donc

$$
\sum_{i=1}^{r} m_i \, \mu_i^{\, k} = \operatorname{tr}(A^k) = 0 \qquad (1 \leq k \leq r).
$$

C'est un système linéaire en $(m_1, \dots, m_r)$, de déterminant $\mu_1 \cdots \mu_r \, V(\mu_1, \dots, \mu_r) \neq 0$. Donc $m_1 = \dots = m_r = 0$, ce qui est absurde.

La seule valeur propre de $A$ est $0$ : son polynôme caractéristique est $X^n$, et $A^n = 0$ d'après le [théorème de Cayley-Hamilton](/demonstrations/cayley-hamilton).

## Remarques

- **L'ordre des facteurs compte.** Le produit porte sur les $x_j - x_i$ avec $i < j$ : le plus grand indice d'abord. Écrire tous les facteurs dans l'autre sens multiplie le résultat par $(-1)^{n(n-1)/2}$.
- **L'ordre des opérations aussi.** Dans la seconde preuve, on commence par la **dernière** colonne. En commençant par $C_2$, on retrancherait ensuite des colonnes déjà modifiées, et le calcul ne serait plus celui qu'on a écrit.
- **Il faut toutes les puissances de $0$ à $n - 1$.** Si une puissance manque, la formule est fausse. Par exemple,
  $$\begin{vmatrix} 1 & a^2 \\ 1 & b^2 \end{vmatrix} = (b - a)(b + a),$$
  qui peut être nul alors que $a \neq b$.
- **Le corps n'y est pour rien.** Les deux preuves n'utilisent que les règles de calcul des déterminants et la division par $X - x_i$ : le théorème reste vrai sur un corps commutatif quelconque.
- **Pour contrôler un calcul numérique**, le [calcul de déterminant pas à pas](/outils/determinant) écrit chaque opération du pivot de Gauss.

Voir aussi : [Déterminants](/rappels/determinants), [Polynômes](/rappels/polynomes) et les [exercices sur les déterminants](/chapitres/determinants).

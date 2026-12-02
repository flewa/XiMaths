---
titre: Formes bilinéaires et formes quadratiques
programmes: L2, L3
ordre: 8
notion: espaces-euclidiens
---

## Cadre et notations

$E$ est un $\R$-espace vectoriel de dimension finie $n$, de base $\mathcal{B} = (e_1, \dots, e_n)$. Une **forme bilinéaire** $\varphi : E \times E \to \R$ est linéaire en chaque variable ; elle est **symétrique** si $\varphi(x, y) = \varphi(y, x)$. La **forme quadratique** associée est $q(x) = \varphi(x, x)$.

## Matrice d'une forme bilinéaire

La matrice de $\varphi$ dans $\mathcal{B}$ est $A = \big(\varphi(e_i, e_j)\big)_{i, j}$ ; si $X$ et $Y$ sont les colonnes des coordonnées de $x$ et $y$, alors $\varphi(x, y) = X^{\top} A Y$. La forme est symétrique si et seulement si $A$ l'est.

- **Changement de base** : si $P$ est la matrice de passage de $\mathcal{B}$ à $\mathcal{B}'$, la matrice dans $\mathcal{B}'$ est $P^{\top} A P$ (et non $P^{-1} A P$). Deux telles matrices sont dites **congruentes**.
- **Polarisation** : $\varphi$ symétrique se retrouve à partir de $q$ par $\varphi(x, y) = \dfrac{1}{2}\big(q(x + y) - q(x) - q(y)\big)$.
- En coordonnées, $q(x) = \sum_i a_{ii} x_i^2 + 2 \sum_{i < j} a_{ij} x_i x_j$ : le coefficient de $x_i x_j$ dans $q$ est **le double** de $a_{ij}$.

Le **rang** de $q$ est celui de $A$ ; son **noyau** est $\{x : \varphi(x, y) = 0 \text{ pour tout } y\}$, et $q$ est **non dégénérée** si son noyau est nul, c'est-à-dire si $A$ est inversible.

## Orthogonalité et réduction de Gauss

$x$ et $y$ sont **orthogonaux pour $\varphi$** si $\varphi(x, y) = 0$. Une base est **$q$-orthogonale** si la matrice de $\varphi$ y est diagonale ; alors $q(x) = \sum_i \lambda_i x_i'^2$ dans les coordonnées de cette base.

> **Théorème (réduction de Gauss).** Toute forme quadratique sur $\R^n$ s'écrit $q = \sum_{k=1}^{r} \lambda_k \ell_k^2$, où $\ell_1, \dots, \ell_r$ sont des formes linéaires indépendantes, $\lambda_k \neq 0$ et $r$ est le rang de $q$.

La méthode : s'il y a un terme $x_1^2$, on regroupe tous les termes contenant $x_1$ dans un carré ; sinon, pour un terme $x_1 x_2$, on utilise $x_1 x_2 = \dfrac{1}{4}\big((x_1 + x_2)^2 - (x_1 - x_2)^2\big)$. Exemple :

$$
x^2 + 4xy + 2y^2 = (x + 2y)^2 - 2y^2.
$$

## Signature : loi d'inertie de Sylvester

> **Théorème (Sylvester).** Dans toute décomposition de Gauss de $q$, et dans toute base $q$-orthogonale, le nombre $s$ de coefficients strictement positifs et le nombre $t$ de coefficients strictement négatifs sont les mêmes. Le couple $(s, t)$ est la **signature** de $q$, et $s + t = \operatorname{rg} q$.

Avec le théorème spectral : si $A$ est la matrice de $q$ dans une base **orthonormée** pour un produit scalaire, $A$ est diagonalisable dans une base orthonormée, et $s$ et $t$ sont les nombres de valeurs propres strictement positives et strictement négatives de $A$.

## Formes positives et définies positives

- $q$ est **positive** si $q(x) \geq 0$ pour tout $x$ ; **définie positive** si de plus $q(x) = 0 \implies x = 0$. Une forme bilinéaire symétrique définie positive est exactement un **produit scalaire**.
- $q$ est définie positive $\iff$ sa signature est $(n, 0)$ $\iff$ les valeurs propres de $A$ sont strictement positives $\iff$ tous les **mineurs principaux dominants** $\det\big((a_{ij})_{1 \leq i, j \leq k}\big)$, $1 \leq k \leq n$, sont strictement positifs (critère de Sylvester).
- Pour $q$ positive, l'**inégalité de Cauchy-Schwarz** $\varphi(x, y)^2 \leq q(x) q(y)$ reste vraie.

**Extremums.** Si $f$ est de classe $\mathcal{C}^2$ et $\nabla f(a) = 0$, la forme quadratique de la hessienne décide souvent : définie positive, minimum local strict ; définie négative, maximum local strict ; signature $(s, t)$ avec $s, t \geq 1$, point col.

## Coniques et quadriques

Dans un repère orthonormé, $q(x, y) + \text{termes de degré } 1 = c$ décrit une conique. En diagonalisant $q$ en base orthonormée, puis en complétant les carrés : signature $(2, 0)$ ou $(0, 2)$, ellipse (éventuellement vide ou réduite à un point) ; $(1, 1)$, hyperbole ou deux droites sécantes ; rang $1$, parabole ou droites parallèles.

## Pièges fréquents

- La matrice de $2xy$ est $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, pas $\begin{pmatrix} 0 & 2 \\ 0 & 0 \end{pmatrix}$ : on prend toujours la matrice **symétrique**.
- Les coefficients d'une réduction de Gauss ne sont pas les valeurs propres de $A$ ; seuls leurs **signes** comptent.
- Dans une décomposition de Gauss, les formes linéaires doivent être **indépendantes** : $2xy = (x + y)^2 - x^2 - y^2$ utilise trois formes liées, et donnerait à tort la signature $(1, 2)$ ; la bonne est $(1, 1)$, d'après $2xy = \dfrac{1}{2}\big((x + y)^2 - (x - y)^2\big)$.
- « Positive » n'entraîne pas « définie positive » : $q(x, y) = x^2$ est positive, de noyau $\{0\} \times \R$.

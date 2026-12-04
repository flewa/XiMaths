---
title: Bilinear forms and quadratic forms
kind: sheet
french: formes-quadratiques
levels: Second and third year of university (L2, L3)
description: Summary on real bilinear and quadratic forms: matrix and change of basis (congruence), polarization, Gauss reduction, Sylvester's law of inertia and signature, positive definite forms, extrema and conics.
---

## Setting and notation

$E$ is a real vector space of finite dimension $n$, with basis $\mathcal{B} = (e_1, \dots, e_n)$. A **bilinear form** $\varphi : E \times E \to \R$ is linear in each variable; it is **symmetric** if $\varphi(x, y) = \varphi(y, x)$. The associated **quadratic form** is $q(x) = \varphi(x, x)$.

## Matrix of a bilinear form

The matrix of $\varphi$ in $\mathcal{B}$ is $A = \big(\varphi(e_i, e_j)\big)_{i, j}$; if $X$ and $Y$ are the coordinate columns of $x$ and $y$, then $\varphi(x, y) = X^{\top} A Y$. The form is symmetric if and only if $A$ is.

- **Change of basis**: if $P$ is the change-of-basis matrix from $\mathcal{B}$ to $\mathcal{B}'$, the matrix in $\mathcal{B}'$ is $P^{\top} A P$ (not $P^{-1} A P$). Two such matrices are called **congruent**.
- **Polarization**: a symmetric $\varphi$ is recovered from $q$ by $\varphi(x, y) = \dfrac{1}{2}\big(q(x + y) - q(x) - q(y)\big)$.
- In coordinates, $q(x) = \sum_i a_{ii} x_i^2 + 2 \sum_{i < j} a_{ij} x_i x_j$: the coefficient of $x_i x_j$ in $q$ is **twice** $a_{ij}$.

The **rank** of $q$ is that of $A$; its **kernel** is $\{x : \varphi(x, y) = 0 \text{ for every } y\}$, and $q$ is **nondegenerate** if its kernel is zero, that is, if $A$ is invertible.

## Orthogonality and Gauss reduction

$x$ and $y$ are **orthogonal for $\varphi$** if $\varphi(x, y) = 0$. A basis is **$q$-orthogonal** if the matrix of $\varphi$ in it is diagonal; then $q(x) = \sum_i \lambda_i x_i'^2$ in the coordinates of that basis.

> **Theorem (Gauss reduction).** Every quadratic form on $\R^n$ can be written $q = \sum_{k=1}^{r} \lambda_k \ell_k^2$, where $\ell_1, \dots, \ell_r$ are linearly independent linear forms, $\lambda_k \neq 0$ and $r$ is the rank of $q$.

The method: if there is a term $x_1^2$, gather all the terms containing $x_1$ into a square; otherwise, for a term $x_1 x_2$, use $x_1 x_2 = \dfrac{1}{4}\big((x_1 + x_2)^2 - (x_1 - x_2)^2\big)$. Example:

$$
x^2 + 4xy + 2y^2 = (x + 2y)^2 - 2y^2.
$$

## Signature: Sylvester's law of inertia

> **Theorem (Sylvester).** In every Gauss decomposition of $q$, and in every $q$-orthogonal basis, the number $s$ of positive coefficients and the number $t$ of negative coefficients are the same. The pair $(s, t)$ is the **signature** of $q$, and $s + t = \operatorname{rank} q$.

With the [spectral theorem](/en/spectral-theorem-proof): if $A$ is the matrix of $q$ in a basis that is **orthonormal** for some inner product, $A$ is diagonalizable in an orthonormal basis, and $s$ and $t$ are the numbers of positive and negative eigenvalues of $A$.

## Positive and positive definite forms

- $q$ is **positive semidefinite** if $q(x) \geq 0$ for every $x$; **positive definite** if moreover $q(x) = 0 \implies x = 0$. A positive definite symmetric bilinear form is exactly an **inner product**.
- $q$ is positive definite $\iff$ its signature is $(n, 0)$ $\iff$ the eigenvalues of $A$ are positive $\iff$ all the **leading principal minors** $\det\big((a_{ij})_{1 \leq i, j \leq k}\big)$, $1 \leq k \leq n$, are positive (Sylvester's criterion).
- For a positive semidefinite $q$, the [**Cauchy–Schwarz inequality**](/en/cauchy-schwarz-inequality-proof) $\varphi(x, y)^2 \leq q(x) q(y)$ still holds.

**Extrema.** If $f$ is $\mathcal{C}^2$ and $\nabla f(a) = 0$, the quadratic form of the Hessian often decides: positive definite, strict local minimum; negative definite, strict local maximum; signature $(s, t)$ with $s, t \geq 1$, saddle point.

## Conics and quadrics

In an orthonormal frame, $q(x, y) + \text{degree-one terms} = c$ describes a conic. Diagonalizing $q$ in an orthonormal basis, then completing the squares: signature $(2, 0)$ or $(0, 2)$, ellipse (possibly empty or a single point); $(1, 1)$, hyperbola or two intersecting lines; rank $1$, parabola or parallel lines.

## Common mistakes

- The matrix of $2xy$ is $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, not $\begin{pmatrix} 0 & 2 \\ 0 & 0 \end{pmatrix}$: always take the **symmetric** matrix.
- The coefficients of a Gauss reduction are not the eigenvalues of $A$; only their **signs** matter.
- In a Gauss decomposition, the linear forms must be **independent**: $2xy = (x + y)^2 - x^2 - y^2$ uses three dependent forms, and would wrongly give the signature $(1, 2)$; the correct one is $(1, 1)$, from $2xy = \dfrac{1}{2}\big((x + y)^2 - (x - y)^2\big)$.
- "Positive semidefinite" does not imply "positive definite": $q(x, y) = x^2$ is positive semidefinite, with kernel $\{0\} \times \R$.

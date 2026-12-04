---
title: Real inner product spaces
kind: sheet
french: espaces-prehilbertiens
levels: First and second year of university (L1, L2, MPSI)
description: First-year summary on real inner product spaces: examples of inner products, norm, polarization, Cauchy–Schwarz and triangle inequality, orthogonality, Gram–Schmidt, orthonormal bases, orthogonal projection and distance to a hyperplane.
---

## Setting and notation

Throughout this sheet, $E$ is a real vector space. An **inner product** on $E$ is a map $(x, y) \mapsto \langle x, y \rangle$ from $E^2$ to $\R$ that is bilinear, symmetric ($\langle x, y \rangle = \langle y, x \rangle$), positive ($\langle x, x \rangle \geq 0$) and definite ($\langle x, x \rangle = 0 \implies x = 0$). With an inner product, $E$ is a **real inner product space**; if it is finite-dimensional, it is a **Euclidean space**. We also write $(x \mid y)$ or $x \cdot y$.

**Examples.**

- On $\R^n$: $\langle x, y \rangle = \sum_{i=1}^{n} x_i y_i = X^\top Y$ (standard inner product, or dot product).
- On $\mathcal{M}_{n,p}(\R)$: $\langle A, B \rangle = \operatorname{tr}(A^\top B) = \sum_{i,j} a_{ij} b_{ij}$.
- On $\mathcal{C}([a, b], \R)$, with $a < b$: $\langle f, g \rangle = \int_a^b f(t) g(t) \, dt$; definiteness comes from the fact that a nonnegative continuous function with zero integral is zero.

## Norm and inequalities

The associated **norm** is $\|x\| = \sqrt{\langle x, x \rangle}$, and the **distance** from $x$ to $y$ is $\|x - y\|$.

> **Proposition (identities).** For all $x, y \in E$:
>
> $$
> \|x + y\|^2 = \|x\|^2 + \|y\|^2 + 2 \langle x, y \rangle, \qquad \langle x, y \rangle = \frac{1}{4} \left( \|x + y\|^2 - \|x - y\|^2 \right).
> $$
>
> The second one is the **polarization identity**: the norm determines the inner product.

> **Theorem ([Cauchy–Schwarz inequality](/en/cauchy-schwarz-inequality-proof)).** For all $x, y \in E$: $|\langle x, y \rangle| \leq \|x\| \, \|y\|$, with equality if and only if $x$ and $y$ are collinear.

Examples: $\left( \sum_{i=1}^{n} x_i y_i \right)^2 \leq \left( \sum_{i=1}^{n} x_i^2 \right) \left( \sum_{i=1}^{n} y_i^2 \right)$ and $\left( \int_a^b f g \right)^2 \leq \int_a^b f^2 \int_a^b g^2$.

> **Theorem (triangle inequality).** For all $x, y \in E$: $\|x + y\| \leq \|x\| + \|y\|$, with equality if and only if $x$ and $y$ are collinear **with the same direction** (one is a nonnegative multiple of the other).

## Orthogonality

Two vectors $x$ and $y$ are **orthogonal** if $\langle x, y \rangle = 0$. The **orthogonal complement** of a subset $A$ is $A^\perp = \{ x \in E : \langle x, a \rangle = 0 \text{ for every } a \in A \}$; it is a vector subspace. A family $(e_i)$ is **orthogonal** if its vectors are pairwise orthogonal, **orthonormal** if moreover they have norm $1$.

> **Proposition.**
>
> 1. Every orthogonal family of nonzero vectors is linearly independent.
> 2. **Pythagoras:** if $x_1, \dots, x_p$ are pairwise orthogonal, $\left\| \sum_{i=1}^{p} x_i \right\|^2 = \sum_{i=1}^{p} \|x_i\|^2$.

> **Theorem (Gram–Schmidt).** Let $(x_1, \dots, x_p)$ be a linearly independent family of $E$. There is a unique orthonormal family $(e_1, \dots, e_p)$ such that, for every $k$, $\operatorname{span}(e_1, \dots, e_k) = \operatorname{span}(x_1, \dots, x_k)$ and $\langle e_k, x_k \rangle > 0$. It is obtained recursively:
>
> $$
> e_k = \frac{y_k}{\|y_k\|}, \qquad \text{where} \quad y_k = x_k - \sum_{i=1}^{k-1} \langle x_k, e_i \rangle \, e_i.
> $$

## Orthonormal bases

> **Theorem.** Every nonzero Euclidean space has an orthonormal basis, and every orthonormal family extends to an orthonormal basis. If $(e_1, \dots, e_n)$ is an orthonormal basis of $E$, then for all $x, y \in E$:
>
> $$
> x = \sum_{i=1}^{n} \langle x, e_i \rangle \, e_i, \qquad \langle x, y \rangle = \sum_{i=1}^{n} x_i y_i, \qquad \|x\|^2 = \sum_{i=1}^{n} x_i^2,
> $$
>
> where $x_i = \langle x, e_i \rangle$ and $y_i = \langle y, e_i \rangle$ are the coordinates of $x$ and $y$.

## Orthogonal projection

Let $F$ be a **finite-dimensional** subspace of $E$.

> **Theorem.**
>
> 1. $E = F \oplus F^\perp$: $F^\perp$ is the **orthogonal complement** of $F$. If $E$ is finite-dimensional, $\dim F^\perp = \dim E - \dim F$ and $(F^\perp)^\perp = F$.
> 2. The **orthogonal projection** $p_F(x)$ of $x$ onto $F$ (the projection onto $F$ along $F^\perp$) is, in an orthonormal basis $(e_1, \dots, e_p)$ of $F$:
>
> $$
> p_F(x) = \sum_{i=1}^{p} \langle x, e_i \rangle \, e_i.
> $$
>
> 3. $p_F(x)$ is the unique element of $F$ that attains the **distance** from $x$ to $F$: $d(x, F) = \min_{y \in F} \|x - y\| = \|x - p_F(x)\|$, and $\|x\|^2 = \|p_F(x)\|^2 + d(x, F)^2$.

**Hyperplane.** In finite dimension, if $u \neq 0$, the hyperplane $H = \operatorname{span}(u)^\perp$ has **normal vector** $u$, and

$$
p_H(x) = x - \frac{\langle x, u \rangle}{\|u\|^2} \, u, \qquad d(x, H) = \frac{|\langle x, u \rangle|}{\|u\|}.
$$

## Common mistakes

- Forgetting to check that an inner product is **definite**: $(P, Q) \mapsto \sum_{k=0}^{n} P(k) Q(k)$ is an inner product on $\R_n[X]$, but not on $\R[X]$.
- Using the formula $p_F(x) = \sum \langle x, e_i \rangle e_i$ with a basis of $F$ that is not orthonormal.
- Confusing "orthogonal" and "complementary": two orthogonal lines in $\R^3$ are not complementary subspaces.

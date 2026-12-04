---
title: Inner product spaces and Euclidean spaces
kind: sheet
french: espaces-euclidiens
levels: Second year of university (L2, MP)
description: Summary on real inner product spaces: Cauchy–Schwarz, polarization, Gram–Schmidt, orthogonal projection and distance, Riesz representation, orthogonal matrices, self-adjoint endomorphisms and the spectral theorem.
---

## Setting and notation

Throughout this sheet, $E$ is a **real vector space**. An **inner product** on $E$ is a **positive definite** symmetric bilinear form $\langle \cdot, \cdot \rangle$: $\langle x, x \rangle \geq 0$ for every $x$, with equality if and only if $x = 0$. Equipped with an inner product, $E$ is a **real inner product space**; it is **Euclidean** if moreover it is finite-dimensional. The associated norm is $\|x\| = \sqrt{\langle x, x \rangle}$.

Examples: $\langle x, y \rangle = \sum_{i=1}^{n} x_i y_i$ on $\R^n$; $\langle A, B \rangle = \operatorname{tr}(A^\top B)$ on $\mathcal{M}_n(\R)$; $\langle f, g \rangle = \int_a^b f g$ on $\mathcal{C}([a, b], \R)$, with $a < b$.

## Inequalities and identities

> **[Cauchy–Schwarz inequality](/en/cauchy-schwarz-inequality-proof).** For all $x, y \in E$: $|\langle x, y \rangle| \leq \|x\| \, \|y\|$, with equality if and only if $x$ and $y$ are collinear.

> **Identities.** For all $x, y \in E$:
>
> $$
> \|x + y\|^2 = \|x\|^2 + 2 \langle x, y \rangle + \|y\|^2, \qquad \langle x, y \rangle = \frac{1}{2} \left( \|x + y\|^2 - \|x\|^2 - \|y\|^2 \right).
> $$
>
> **Pythagoras:** $\|x + y\|^2 = \|x\|^2 + \|y\|^2$ if and only if $\langle x, y \rangle = 0$.

## Orthogonality

A family $(e_1, \dots, e_p)$ is **orthonormal** if $\langle e_i, e_j \rangle = 1$ for $i = j$ and $0$ otherwise. An orthonormal family is linearly independent.

> **Theorem (Gram–Schmidt process).** Let $(x_1, \dots, x_p)$ be a linearly independent family of $E$. There is a unique orthonormal family $(e_1, \dots, e_p)$ such that, for every $k \in \{1, \dots, p\}$, $\operatorname{span}(e_1, \dots, e_k) = \operatorname{span}(x_1, \dots, x_k)$ and $\langle e_k, x_k \rangle > 0$.

Every Euclidean space therefore has orthonormal bases. In an orthonormal basis $(e_1, \dots, e_n)$: $x = \sum_{i=1}^{n} \langle x, e_i \rangle e_i$, $\langle x, y \rangle = \sum_{i=1}^{n} x_i y_i$ and $\|x\|^2 = \sum_{i=1}^{n} x_i^2$, where $x_i$ and $y_i$ are the coordinates of $x$ and $y$.

For a subset $A$ of $E$, the **orthogonal complement** $A^\perp = \{ x \in E : \forall a \in A, \ \langle x, a \rangle = 0 \}$ is a subspace of $E$.

> **Theorem (orthogonal projection).** Let $F$ be a **finite-dimensional** subspace of $E$, with orthonormal basis $(e_1, \dots, e_p)$. Then $E = F \oplus F^\perp$. The orthogonal projection of $x \in E$ onto $F$ is
>
> $$
> p_F(x) = \sum_{i=1}^{p} \langle x, e_i \rangle e_i,
> $$
>
> and it is the unique point of $F$ that attains the distance from $x$ to $F$: $d(x, F) = \min_{y \in F} \|x - y\| = \|x - p_F(x)\|$.

If $E$ is Euclidean of dimension $n$: $\dim F^\perp = n - \dim F$ and $(F^\perp)^\perp = F$.

> **Representation theorem.** If $E$ is Euclidean, for every linear form $\varphi$ on $E$, there is a unique $a \in E$ such that $\varphi(x) = \langle a, x \rangle$ for every $x \in E$.

## Linear isometries

From now on, $E$ is Euclidean of dimension $n \geq 1$.

> **Theorem.** For $u \in \mathcal{L}(E)$, the following are equivalent:
>
> 1. $\|u(x)\| = \|x\|$ for every $x \in E$ ($u$ is a **linear isometry**, or orthogonal map);
> 2. $\langle u(x), u(y) \rangle = \langle x, y \rangle$ for all $x, y \in E$;
> 3. $u$ maps one (every) orthonormal basis to an orthonormal basis;
> 4. the matrix $M$ of $u$ in an **orthonormal** basis satisfies $M^\top M = I_n$.

The matrices $M \in \mathcal{M}_n(\R)$ with $M^\top M = I_n$ form the **orthogonal group** $O_n(\R)$; they satisfy $\det M = \pm 1$, and those with determinant $1$ form $SO_n(\R)$. The elements of $O_2(\R)$ are the matrices

$$
\begin{pmatrix} \cos \theta & -\sin \theta \\ \sin \theta & \cos \theta \end{pmatrix} \ (\text{rotations, in } SO_2(\R)), \qquad \begin{pmatrix} \cos \theta & \sin \theta \\ \sin \theta & -\cos \theta \end{pmatrix} \ (\text{reflections}), \qquad \theta \in \R.
$$

## Self-adjoint endomorphisms

> **Definition.** An endomorphism $u$ of $E$ is **self-adjoint** (or symmetric) if $\langle u(x), y \rangle = \langle x, u(y) \rangle$ for all $x, y \in E$; this holds if and only if its matrix in an **orthonormal** basis is symmetric.

> **[Spectral theorem](/en/spectral-theorem-proof).** If $u$ is a self-adjoint endomorphism of the Euclidean space $E$, there is an orthonormal basis of $E$ made of eigenvectors of $u$; its eigenspaces are pairwise orthogonal. In matrix form: for every $S \in \mathcal{S}_n(\R)$, there are $P \in O_n(\R)$ and a real diagonal $D$ such that
>
> $$
> S = P D P^\top.
> $$

A matrix $S \in \mathcal{S}_n(\R)$ is **positive semidefinite** ($S \in \mathcal{S}_n^+(\R)$) if $X^\top S X \geq 0$ for every $X \in \mathcal{M}_{n,1}(\R)$, which is equivalent to $\operatorname{Sp}(S) \subset \R_+$; it is **positive definite** ($S \in \mathcal{S}_n^{++}(\R)$) if $X^\top S X > 0$ for every $X \neq 0$, which is equivalent to $\operatorname{Sp}(S) \subset \R_+^*$.

## Common mistakes

- Reading the inner product, or the self-adjointness of an endomorphism, from coordinates in a basis that is not orthonormal.
- Applying the spectral theorem to a **complex** symmetric matrix: $\begin{pmatrix} 1 & i \\ i & -1 \end{pmatrix}$ is symmetric, nonzero, with zero square; it is not diagonalizable.
- Forgetting that $E = F \oplus F^\perp$ can fail if $F$ is infinite-dimensional.

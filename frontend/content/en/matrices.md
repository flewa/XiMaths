---
title: Matrices
kind: sheet
french: calcul-matriciel
levels: First year of university (L1, MPSI, PCSI)
description: First-year summary on matrices: matrix product, elementary matrices, binomial formula, matrix of a linear map, invertible matrices, change of basis, similar matrices, trace, rank and linear systems.
---

## Setting and notation

Throughout this sheet, $\K = \R$ or $\C$ and $n, p, q \in \N^*$. We write $\mathcal{M}_{n,p}(\K)$ for the set of matrices with $n$ rows and $p$ columns, $\mathcal{M}_n(\K) = \mathcal{M}_{n,n}(\K)$, $I_n$ for the identity matrix and $A^\top$ for the transpose of $A$.

## Matrix product

For $A = (a_{ij}) \in \mathcal{M}_{n,p}(\K)$ and $B = (b_{jk}) \in \mathcal{M}_{p,q}(\K)$, the product $AB \in \mathcal{M}_{n,q}(\K)$ has entries $(AB)_{ik} = \sum_{j=1}^{p} a_{ij} b_{jk}$. The product is associative, distributive over addition, and $(AB)^\top = B^\top A^\top$.

**Elementary matrices.** The matrix $E_{ij}$ of $\mathcal{M}_{n,p}(\K)$ has all its entries zero except the one at position $(i, j)$, which equals $1$; every matrix is a linear combination of the $E_{ij}$. With the Kronecker delta ($\delta_{jk} = 1$ if $j = k$, $0$ otherwise): $E_{ij} E_{kl} = \delta_{jk} E_{il}$. If $X$ is a column, $AX$ is a linear combination of the columns of $A$.

**The product is not commutative, and $\mathcal{M}_n(\K)$ has zero divisors** for $n \geq 2$: with $A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$, we have $A \neq 0$ and $A^2 = 0$.

> **Binomial formula.** If $A, B \in \mathcal{M}_n(\K)$ **commute** ($AB = BA$), then for every $m \in \N$:
>
> $$
> (A + B)^m = \sum_{k=0}^{m} \binom{m}{k} A^k B^{m-k}.
> $$

**Special matrices.** A square matrix is **symmetric** if $A^\top = A$, **skew-symmetric** if $A^\top = -A$; these subspaces are written $\mathcal{S}_n(\K)$ and $\mathcal{A}_n(\K)$. Products of diagonal matrices are diagonal, products of upper (resp. lower) triangular matrices are upper (resp. lower) triangular, with diagonal the product of the diagonals.

**Elementary operations.** Swapping two rows, multiplying a row by $\lambda \neq 0$, adding to a row a multiple of another: each amounts to multiplying $A$ **on the left** by an invertible matrix. On columns, it is a multiplication **on the right**. They preserve invertibility.

## Matrix of a linear map

Let $E$ and $F$ have dimensions $p$ and $n$, with bases $\mathcal{B} = (e_1, \dots, e_p)$ and $\mathcal{C}$. The matrix $\operatorname{Mat}_{\mathcal{B}, \mathcal{C}}(u) \in \mathcal{M}_{n,p}(\K)$ of $u \in \mathcal{L}(E, F)$ has as $j$-th column the coordinates of $u(e_j)$ in $\mathcal{C}$. The map $u \mapsto \operatorname{Mat}_{\mathcal{B}, \mathcal{C}}(u)$ is an isomorphism from $\mathcal{L}(E, F)$ onto $\mathcal{M}_{n,p}(\K)$, and the matrix of a composition is the product of the matrices: $\operatorname{Mat}_{\mathcal{B}, \mathcal{D}}(v \circ u) = \operatorname{Mat}_{\mathcal{C}, \mathcal{D}}(v) \operatorname{Mat}_{\mathcal{B}, \mathcal{C}}(u)$. If $X$ and $Y$ are the coordinate columns of $x$ and $u(x)$, then $Y = \operatorname{Mat}_{\mathcal{B}, \mathcal{C}}(u) X$. For $E = F$, $u \mapsto \operatorname{Mat}_{\mathcal{B}}(u)$ is also a ring isomorphism from $\mathcal{L}(E)$ onto $\mathcal{M}_n(\K)$; $u$ is an automorphism if and only if its matrix is invertible.

**Canonically associated map.** To $A \in \mathcal{M}_{n,p}(\K)$ we associate $X \mapsto AX$, from $\K^p$ to $\K^n$ (columns identified with $\K^p$ and $\K^n$). The kernel, image and rank of $A$ are those of this map: the columns of $A$ span its image, and the rows give a system of equations of its kernel.

See [vector spaces and linear maps](/en/vector-spaces-and-linear-maps) for the underlying theory.

## Invertible matrices

> **Definition.** A matrix $A \in \mathcal{M}_n(\K)$ is **invertible** if there is $B \in \mathcal{M}_n(\K)$ with $AB = BA = I_n$. This matrix $B$ is unique, written $A^{-1}$. The set of invertible matrices is written $GL_n(\K)$.

> **Theorem.** For $A \in \mathcal{M}_n(\K)$, the following are equivalent:
>
> 1. $A$ is invertible;
> 2. there is $B \in \mathcal{M}_n(\K)$ with $AB = I_n$ (or with $BA = I_n$);
> 3. for $X \in \mathcal{M}_{n,1}(\K)$, $AX = 0$ implies $X = 0$;
> 4. $\operatorname{rank} A = n$;
> 5. the columns of $A$ form a basis of $\mathcal{M}_{n,1}(\K)$;
> 6. $\det A \neq 0$ (see [permutations and determinants](/en/permutations-and-determinants)).

$A^{-1}$ is computed with elementary row operations (Gauss–Jordan method), or by solving the system $AX = Y$ with unknown $X$. A triangular matrix is invertible if and only if its diagonal entries are all nonzero, and its inverse is then triangular, of the same type.

If $A, B \in GL_n(\K)$, then $AB \in GL_n(\K)$ and $(AB)^{-1} = B^{-1} A^{-1}$; moreover $A^\top \in GL_n(\K)$ and $(A^\top)^{-1} = (A^{-1})^\top$.

## Change of basis

Let $\mathcal{B}$ and $\mathcal{B}'$ be two bases of $E$ (dimension $n$). The **change-of-basis matrix** $P = P_{\mathcal{B}}^{\mathcal{B}'}$ has as columns the coordinates of the vectors of $\mathcal{B}'$ in $\mathcal{B}$; it is invertible.

> **Proposition.** If $X$ and $X'$ are the coordinate columns of the same vector in $\mathcal{B}$ and $\mathcal{B}'$, then $X = P X'$. For $u \in \mathcal{L}(E)$, with $A = \operatorname{Mat}_{\mathcal{B}}(u)$ and $A' = \operatorname{Mat}_{\mathcal{B}'}(u)$:
>
> $$
> A' = P^{-1} A P.
> $$

Two matrices $A, A' \in \mathcal{M}_n(\K)$ are **similar** if there is $P \in GL_n(\K)$ with $A' = P^{-1} A P$: they are the matrices of the same endomorphism in two bases.

More generally, if $u \in \mathcal{L}(E, F)$, $P$ is the change-of-basis matrix from $\mathcal{B}$ to $\mathcal{B}'$ in $E$ and $Q$ the one from $\mathcal{C}$ to $\mathcal{C}'$ in $F$, then $\operatorname{Mat}_{\mathcal{B}', \mathcal{C}'}(u) = Q^{-1} \operatorname{Mat}_{\mathcal{B}, \mathcal{C}}(u) \, P$. Two matrices $A, A' \in \mathcal{M}_{n,p}(\K)$ are **equivalent** if there are $Q \in GL_n(\K)$ and $P \in GL_p(\K)$ with $A' = Q^{-1} A P$.

## Trace

The trace of $A \in \mathcal{M}_n(\K)$ is the sum of its diagonal entries. It is linear, and $\operatorname{tr}(AB) = \operatorname{tr}(BA)$ for $A \in \mathcal{M}_{n,p}(\K)$ and $B \in \mathcal{M}_{p,n}(\K)$. Two similar matrices therefore have the same trace, which defines the trace of an endomorphism: $\operatorname{tr}$ is linear on $\mathcal{L}(E)$ and $\operatorname{tr}(u \circ v) = \operatorname{tr}(v \circ u)$. The trace of a projection equals its rank.

**Warning:** $\operatorname{tr}(ABC) = \operatorname{tr}(CAB) = \operatorname{tr}(BCA)$, but in general $\operatorname{tr}(ABC) \neq \operatorname{tr}(BAC)$.

## Rank and linear systems

The **rank** of $A \in \mathcal{M}_{n,p}(\K)$ is the dimension of the space spanned by its columns. We have $\operatorname{rank} A = \operatorname{rank} A^\top$; the rank does not change when $A$ is multiplied on the left or on the right by an invertible matrix, hence neither under elementary row or column operations. A matrix has rank $r$ if and only if it is equivalent to $J_r = \begin{pmatrix} I_r & 0 \\ 0 & 0 \end{pmatrix}$: two matrices of the same size are equivalent if and only if they have the same rank. The rank of a submatrix (obtained by deleting rows and columns) is at most that of the matrix, and the rank of $A$ is the largest size of an invertible square submatrix of $A$. Elementary column operations preserve the image, row operations preserve the kernel.

> **Proposition (linear systems).** Let $A \in \mathcal{M}_{n,p}(\K)$ and $B \in \mathcal{M}_{n,1}(\K)$. The set of solutions of $AX = B$ is either empty, or of the form $X_0 + \ker A = \{ X_0 + Y : AY = 0 \}$ where $X_0$ is a particular solution. If $n = p$ and $A$ is invertible, the unique solution is $X = A^{-1} B$ (Cramer system).

Gaussian elimination transforms the system, through elementary row operations, into an equivalent row echelon system.

## Common mistakes

- Expanding $(A + B)^2$ as $A^2 + 2AB + B^2$ without checking that $A$ and $B$ commute: in general, $(A + B)^2 = A^2 + AB + BA + B^2$.
- Cancelling $AB = AC$ to $B = C$ without knowing that $A$ is invertible.
- Writing the change-of-basis matrix the wrong way round: its columns are the vectors of the **new** basis, expressed in the **old** one.

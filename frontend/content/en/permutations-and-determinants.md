---
title: Permutations and determinants
kind: sheet
french: determinants
levels: First year of university (L1, MPSI, PCSI)
description: First-year summary on the symmetric group and determinants: cycles, transpositions, signature, multilinear alternating definition, properties, cofactor expansion, adjugate matrix, Vandermonde determinant and determinant of an endomorphism.
---

## Setting and notation

Throughout this sheet, $\K = \R$ or $\C$, $n \in \N^*$, and $A = (a_{ij}) \in \mathcal{M}_n(\K)$, with columns $C_1, \dots, C_n$.

## Symmetric group

We write $\mathfrak{S}_n$ for the group of permutations (bijections) of $\{1, \dots, n\}$, under composition; it has $n!$ elements. For $p \geq 2$ distinct elements $a_1, \dots, a_p$, the **cycle** $(a_1 \ a_2 \ \dots \ a_p)$ sends $a_1$ to $a_2$, …, $a_{p-1}$ to $a_p$, $a_p$ to $a_1$, and fixes the other elements; its **support** is $\{ a_1, \dots, a_p \}$ and its length $p$. A **transposition** is a cycle of length $2$.

> **Theorem.**
>
> 1. Every permutation decomposes as a product of cycles with disjoint supports; this decomposition is unique up to order, and these cycles commute.
> 2. Every permutation is a product of transpositions.
> 3. **Signature:** there is a unique group homomorphism $\varepsilon : \mathfrak{S}_n \to \{ -1, 1 \}$ that sends every transposition to $-1$. If $\sigma$ is a product of $k$ transpositions, $\varepsilon(\sigma) = (-1)^k$, and a cycle of length $p$ has signature $(-1)^{p-1}$.

Example: $\sigma = \begin{pmatrix} 1 & 2 & 3 & 4 & 5 \\ 3 & 5 & 1 & 2 & 4 \end{pmatrix} = (1 \ 3)(2 \ 5 \ 4)$, so $\varepsilon(\sigma) = (-1) \times 1 = -1$.

## Definition and properties

> **Theorem (definition).** There is a unique map $\det : \mathcal{M}_n(\K) \to \K$ that is linear in each column, **alternating** (zero as soon as two columns are equal) and such that $\det I_n = 1$.

> **Proposition.** For all $A, B \in \mathcal{M}_n(\K)$ and $\lambda \in \K$:
>
> 1. $\det(A^\top) = \det A$; everything that holds for columns therefore holds for rows;
> 2. $\det(AB) = \det A \, \det B$;
> 3. $\det(\lambda A) = \lambda^n \det A$;
> 4. $A$ is invertible if and only if $\det A \neq 0$, and then $\det(A^{-1}) = \dfrac{1}{\det A}$.

**Elementary operations.** Swapping two columns changes the determinant into its opposite; multiplying a column by $\lambda$ multiplies it by $\lambda$; adding to a column a linear combination of the **other** columns does not change it.

**Warning:** in general, $\det(A + B) \neq \det A + \det B$.

**Explicit formula.** $\det A = \sum_{\sigma \in \mathfrak{S}_n} \varepsilon(\sigma) \prod_{j=1}^{n} a_{\sigma(j) j}$. For $n = 2$: $\det \begin{pmatrix} a & b \\ c & d \end{pmatrix} = ad - bc$. The determinant induces a group homomorphism from $GL_n(\K)$ to $\K^*$.

## Computation

> **Proposition.** The determinant of a triangular matrix is the product of its diagonal entries. More generally (block formula, not in the French first-year syllabus, seen in second year), if $A$ and $D$ are square matrices:
>
> $$
> \det \begin{pmatrix} A & B \\ 0 & D \end{pmatrix} = \det A \, \det D.
> $$

> **Theorem (cofactor expansion along a column or a row).** Let $\Delta_{ij}$ be the determinant of the matrix obtained by deleting row $i$ and column $j$ of $A$ (the **minor** of index $(i, j)$). For every $j \in \{1, \dots, n\}$ and every $i \in \{1, \dots, n\}$:
>
> $$
> \det A = \sum_{i=1}^{n} (-1)^{i+j} a_{ij} \Delta_{ij} = \sum_{j=1}^{n} (-1)^{i+j} a_{ij} \Delta_{ij}.
> $$
>
> The first sum expands along column $j$, the second along row $i$.

> **Proposition (cofactor matrix).** The **cofactor matrix** of $A$ is $\operatorname{Com}(A) = \big( (-1)^{i+j} \Delta_{ij} \big)_{1 \leq i, j \leq n}$, and its transpose is the **adjugate** of $A$. Then
>
> $$
> A \operatorname{Com}(A)^\top = \operatorname{Com}(A)^\top A = \det(A) \, I_n,
> $$
>
> and if $A$ is invertible, $A^{-1} = \dfrac{1}{\det A} \operatorname{Com}(A)^\top$.

> **Vandermonde determinant.** For $x_1, \dots, x_n \in \K$:
>
> $$
> \det \big( x_i^{\, j-1} \big)_{1 \leq i, j \leq n} = \prod_{1 \leq i < j \leq n} (x_j - x_i).
> $$
>
> It is nonzero if and only if the $x_i$ are pairwise distinct.

## Determinant of a family, of an endomorphism

Let $E$ have dimension $n$. An **alternating $n$-linear form** on $E$ is a map $f : E^n \to \K$, linear in each variable, and zero as soon as two of the vectors are equal. It is then **antisymmetric**: swapping two vectors changes $f$ into its opposite, and more generally $f(x_{\sigma(1)}, \dots, x_{\sigma(n)}) = \varepsilon(\sigma) f(x_1, \dots, x_n)$; it vanishes on every linearly dependent family.

> **Theorem.** Let $\mathcal{B}$ be a basis of $E$. There is a unique alternating $n$-linear form $\det_{\mathcal{B}}$ with $\det_{\mathcal{B}}(\mathcal{B}) = 1$, and every alternating $n$-linear form is a multiple of $\det_{\mathcal{B}}$. The number $\det_{\mathcal{B}}(x_1, \dots, x_n)$ is the determinant of the matrix of the coordinates of the $x_j$ in $\mathcal{B}$. If $\mathcal{B}'$ is another basis, $\det_{\mathcal{B}'} = \det_{\mathcal{B}'}(\mathcal{B}) \det_{\mathcal{B}}$.

The family $(x_1, \dots, x_n)$ is a basis of $E$ if and only if $\det_{\mathcal{B}}(x_1, \dots, x_n) \neq 0$. In the standard basis of $\R^2$ (resp. $\R^3$), the determinant of two (resp. three) vectors is the signed area of the parallelogram (resp. the signed volume of the parallelepiped) they span.

Two similar matrices have the same determinant; the **determinant of an endomorphism** $u$ of $E$ is that of its matrix in any basis. We have $\det(v \circ u) = \det v \, \det u$, and $u$ is bijective if and only if $\det u \neq 0$.

See also [matrices](/en/matrices) for invertibility and change of basis.

## Common mistakes

- Writing $\det(\lambda A) = \lambda \det A$: the correct factor is $\lambda^n$.
- Adding to a column a multiple of itself: this is a multiplication of the column, which changes the determinant.
- Forgetting the signs $(-1)^{i+j}$ in a cofactor expansion.

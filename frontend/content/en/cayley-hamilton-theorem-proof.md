---
title: Cayley–Hamilton theorem: statement and proof
kind: proof
french: cayley-hamilton
levels: Second year of university (L2, MP)
description: A complete proof of the Cayley–Hamilton theorem with cyclic subspaces and companion matrices, and the classic false proof to avoid.
updated: 2026-12-15
---

## Statement

> **Theorem (Cayley–Hamilton).** Let $E$ be a vector space of finite dimension $n \geq 1$ over $\K$ and $u \in \mathcal{L}(E)$, with characteristic polynomial $\chi_u = \det(X \, \mathrm{id}_E - u)$. Then $\chi_u(u) = 0$. In matrix form: for every $A \in \mathcal{M}_n(\K)$, $\chi_A(A) = 0$.

In the French MP syllabus, the statement is required but not its proof.

## Idea

It is enough to show that $\chi_u(u)(x) = 0$ for each vector $x$. Look at the smallest invariant subspace containing $x$, spanned by $x, u(x), u^2(x), \dots$: the matrix of $u$ there is a companion matrix, whose characteristic polynomial we compute, and this polynomial divides $\chi_u$.

## Proof

Let $x \in E$ be nonzero ($\chi_u(u)(0) = 0$ is obvious).

**Step 1: the cyclic subspace.** Since $E$ has dimension $n$, the family $(x, u(x), \dots, u^n(x))$ is linearly dependent. Let $p \geq 1$ be the largest integer such that $(x, u(x), \dots, u^{p-1}(x))$ is linearly independent. Then $u^p(x)$ is a linear combination of the previous vectors: there are $a_0, \dots, a_{p-1} \in \K$ such that

$$
u^p(x) + a_{p-1} u^{p-1}(x) + \dots + a_1 u(x) + a_0 x = 0. \qquad (\ast)
$$

Let $Q = X^p + a_{p-1} X^{p-1} + \dots + a_0$: relation $(\ast)$ reads $Q(u)(x) = 0$. The subspace $F = \operatorname{span}(x, u(x), \dots, u^{p-1}(x))$ is invariant under $u$: $u$ maps $u^k(x)$ to $u^{k+1}(x) \in F$ for $k < p - 1$, and $u^p(x) \in F$ by $(\ast)$.

**Step 2: the companion matrix.** In the basis $\mathcal{B}_F = (x, u(x), \dots, u^{p-1}(x))$, the endomorphism $u_F$ induced by $u$ on $F$ has matrix

$$
C = \begin{pmatrix} 0 & 0 & \cdots & 0 & -a_0 \\ 1 & 0 & \cdots & 0 & -a_1 \\ 0 & 1 & \ddots & \vdots & \vdots \\ \vdots & & \ddots & 0 & -a_{p-2} \\ 0 & \cdots & 0 & 1 & -a_{p-1} \end{pmatrix}.
$$

We show by induction on $p$ that $\det(X I_p - C) = Q$. For $p = 1$, $C = (-a_0)$ and $\det(X + a_0) = X + a_0$. For $p \geq 2$, expand $\det(X I_p - C)$ along its first row, which only contains $X$ in position $(1, 1)$ and $a_0$ in position $(1, p)$:

- the $(1, 1)$ minor is the determinant of the same shape, of size $p - 1$, associated with $a_1, \dots, a_{p-1}$; by the induction hypothesis it equals $X^{p-1} + a_{p-1} X^{p-2} + \dots + a_1$;
- the $(1, p)$ minor is the determinant of a triangular matrix of size $p - 1$ with only $-1$ on its diagonal: it equals $(-1)^{p-1}$, and its cofactor is $(-1)^{1+p} (-1)^{p-1} = 1$.

So $\det(X I_p - C) = X \left( X^{p-1} + a_{p-1} X^{p-2} + \dots + a_1 \right) + a_0 = Q$, that is $\chi_{u_F} = Q$.

**Step 3: $Q$ divides $\chi_u$.** Complete $\mathcal{B}_F$ into a basis $\mathcal{B}$ of $E$. Since $F$ is invariant under $u$, the matrix of $u$ in $\mathcal{B}$ is block upper triangular:

$$
\operatorname{Mat}_{\mathcal{B}}(u) = \begin{pmatrix} C & B \\ 0 & D \end{pmatrix}, \qquad \text{so} \qquad \chi_u = \det(X I_p - C) \det(X I_{n-p} - D) = Q \, \chi_D.
$$

**Step 4: conclusion.** Polynomials in $u$ commute, so

$$
\chi_u(u)(x) = \big( \chi_D(u) \circ Q(u) \big)(x) = \chi_D(u)\big( Q(u)(x) \big) = \chi_D(u)(0) = 0.
$$

This holds for every $x \in E$: $\chi_u(u) = 0$.

## Remarks

- **Classic trap:** "$\chi_A(A) = \det(A I_n - A) = \det(0) = 0$" is wrong. In $\chi_A(X) = \det(X I_n - A)$, one cannot substitute a matrix for $X$ inside the determinant: $\chi_A(A)$ is a matrix, $\det(0)$ a scalar.
- **Consequences.** The minimal polynomial divides $\chi_u$, so its degree is at most $n$, and the eigenvalues are exactly its roots. For $A$ invertible, $\chi_A(A) = 0$ expresses $A^{-1}$ as a polynomial in $A$: if $\chi_A = X^n + \dots + c_1 X + c_0$ with $c_0 = (-1)^n \det A \neq 0$, then $A^{-1} = -\frac{1}{c_0} \left( A^{n-1} + \dots + c_1 I_n \right)$.

See also: [Eigenvalues, diagonalization and triangularization](/en/eigenvalues-and-diagonalization) and [Kernel decomposition lemma (primary decomposition): proof](/en/kernel-decomposition-lemma-proof).

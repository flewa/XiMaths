---
title: Eigenvalues, diagonalization and triangularization
kind: sheet
french: reduction
levels: Second year of university (L2, MP)
description: Linear algebra summary: invariant subspaces, eigenvalues and eigenspaces, characteristic polynomial, criteria for diagonalization and triangularization, Cayley–Hamilton, minimal polynomial, kernel lemma and nilpotent endomorphisms.
---

## Setting and notation

Throughout this sheet, $\K = \R$ or $\C$, $E$ is a vector space over $\K$ of **finite dimension** $n \geq 1$, $u \in \mathcal{L}(E)$ and $A \in \mathcal{M}_n(\K)$. Statements about $u$ hold for $A$, seen as the endomorphism $X \mapsto AX$ of $\mathcal{M}_{n,1}(\K)$.

## Invariant subspaces

A subspace $F$ of $E$ is **invariant** (or stable) under $u$ if $u(F) \subset F$; $u$ then induces an endomorphism $u_F$ of $F$. If $F$ is invariant and $\mathcal{B}$ is a basis of $E$ obtained by extending a basis of $F$, the matrix of $u$ in $\mathcal{B}$ is block upper triangular.

If $u$ and $v$ commute, $\ker v$ and $\operatorname{Im} v$ are invariant under $u$; in particular, the eigenspaces of $v$ are invariant under $u$.

## Eigenvalues and eigenvectors

> **Definition.** A scalar $\lambda \in \K$ is an **eigenvalue** of $u$ if $\ker(u - \lambda \, \mathrm{id}_E) \neq \{0\}$. An associated **eigenvector** is a vector $x \neq 0$ with $u(x) = \lambda x$. The associated **eigenspace** is $E_\lambda(u) = \ker(u - \lambda \, \mathrm{id}_E)$. The set of eigenvalues is the **spectrum** $\operatorname{Sp}(u)$.

> **Theorem.** Eigenspaces associated with pairwise distinct eigenvalues form a direct sum. In particular, a family of eigenvectors associated with pairwise distinct eigenvalues is linearly independent, and $u$ has at most $n$ eigenvalues.

## Characteristic polynomial

> **Definition.** The **characteristic polynomial** of $A$ is $\chi_A = \det(X I_n - A)$. Two similar matrices have the same characteristic polynomial, which defines $\chi_u$.

> **Proposition.**
>
> 1. $\chi_A$ is monic of degree $n$ and $\chi_A = X^n - \operatorname{tr}(A) X^{n-1} + \dots + (-1)^n \det A$.
> 2. The eigenvalues of $u$ are exactly the roots of $\chi_u$ in $\K$.
> 3. If $\lambda$ is an eigenvalue of multiplicity $m_\lambda$ in $\chi_u$, then $1 \leq \dim E_\lambda(u) \leq m_\lambda$.

## Diagonalization

> **Definition.** The endomorphism $u$ is **diagonalizable** if there is a basis of $E$ made of eigenvectors of $u$. The matrix $A$ is diagonalizable if it is similar to a diagonal matrix.

> **Theorem.** The following are equivalent:
>
> 1. $u$ is diagonalizable;
> 2. $E = \bigoplus_{\lambda \in \operatorname{Sp}(u)} E_\lambda(u)$;
> 3. $\sum_{\lambda \in \operatorname{Sp}(u)} \dim E_\lambda(u) = n$;
> 4. $\chi_u$ splits over $\K$ and $\dim E_\lambda(u) = m_\lambda$ for every eigenvalue $\lambda$;
> 5. $u$ has an annihilating polynomial that [splits over $\K$ with simple roots](/en/diagonalizable-iff-split-polynomial-with-simple-roots).

> **Corollary.** If $\chi_u$ splits over $\K$ with simple roots ($u$ has $n$ distinct eigenvalues), then $u$ is diagonalizable, and its eigenspaces are lines.

This condition is sufficient, not necessary: $\mathrm{id}_E$ is diagonalizable and has only one eigenvalue.

## Triangularization

> **Theorem.** The endomorphism $u$ is **triangularizable** (there is a basis in which its matrix is upper triangular) if and only if $\chi_u$ splits over $\K$. In particular, every matrix in $\mathcal{M}_n(\C)$ is triangularizable.

If $\chi_u$ splits, with roots $\lambda_1, \dots, \lambda_n$ repeated according to multiplicity, then $\operatorname{tr} u = \sum_{i=1}^{n} \lambda_i$ and $\det u = \prod_{i=1}^{n} \lambda_i$.

## Polynomials of endomorphisms

For $P = \sum_{k} a_k X^k \in \K[X]$, let $P(u) = \sum_{k} a_k u^k$, with $u^0 = \mathrm{id}_E$. We have $(PQ)(u) = P(u) \circ Q(u)$. A polynomial $P$ is **annihilating** for $u$ if $P(u) = 0$.

> **Proposition.** If $P$ annihilates $u$, every eigenvalue of $u$ is a root of $P$. The converse is false: $X(X - 1)$ annihilates $\mathrm{id}_E$, and $0$ is not an eigenvalue of $\mathrm{id}_E$.

> **[Cayley–Hamilton theorem](/en/cayley-hamilton-theorem-proof).** $\chi_u(u) = 0$.

> **Definition (minimal polynomial).** The annihilating polynomials of $u$ are the multiples of a unique monic polynomial $\mu_u$, the **minimal polynomial** of $u$. Its roots in $\K$ are exactly the eigenvalues of $u$, and $\mu_u$ divides $\chi_u$.

> **[Kernel lemma](/en/kernel-decomposition-lemma-proof).** If $P_1, \dots, P_r \in \K[X]$ are pairwise coprime, then
>
> $$
> \ker \big( (P_1 P_2 \cdots P_r)(u) \big) = \bigoplus_{i=1}^{r} \ker P_i(u).
> $$

> **Proposition.** If $u$ is diagonalizable and $F$ is a subspace invariant under $u$, the induced endomorphism $u_F$ is diagonalizable.

## Nilpotent endomorphisms

The endomorphism $u$ is **nilpotent** if $u^p = 0$ for some $p \in \N$; the smallest such $p$ is its **index**, and $p \leq n$. The following are equivalent: $u$ is nilpotent; $\chi_u = X^n$; $u$ is triangularizable with a zero diagonal. A nilpotent diagonalizable endomorphism is zero.

## Common mistakes

- Forgetting that diagonalizability depends on the field: the rotation matrix $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ has no real eigenvalue, but it is diagonalizable in $\mathcal{M}_2(\C)$.
- Concluding that a matrix is not diagonalizable because it has a repeated eigenvalue.
- Confusing "root of an annihilating polynomial" with "eigenvalue".
- Writing $\chi_A(A) = \det(A I_n - A) = 0$ to "prove" Cayley–Hamilton: the substitution makes no sense.

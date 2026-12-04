---
title: Diagonalizability and annihilating polynomials with simple roots: proof
kind: proof
french: diagonalisabilite-polynome-annulateur
levels: Second year of university (L2, MP)
description: Proof that an endomorphism is diagonalizable if and only if it is annihilated by a split polynomial with simple roots, if and only if its minimal polynomial is split with simple roots.
---

## Statement

> **Theorem.** Let $E$ be a vector space of finite dimension $n \geq 1$ over $\K$ and $u \in \mathcal{L}(E)$. The following are equivalent:
>
> 1. $u$ is diagonalizable;
> 2. $u$ is annihilated by a polynomial that **splits with simple roots** over $\K$;
> 3. the minimal polynomial $\pi_u$ of $u$ splits with simple roots.

## Idea

In a basis of eigenvectors, the polynomial $\prod (X - \lambda)$ over the distinct eigenvalues kills every basis vector. Conversely, the kernel decomposition lemma splits $E$ according to the roots of the annihilating polynomial, and each piece is an eigenspace.

## Proof

**(1) ⟹ (2).** Let $\lambda_1, \dots, \lambda_p$ be the **distinct** eigenvalues of $u$ and $P = \prod_{i=1}^{p} (X - \lambda_i)$, which splits with simple roots. Let $(e_1, \dots, e_n)$ be a basis of eigenvectors, with $u(e_j) = \mu_j e_j$ and $\mu_j \in \{ \lambda_1, \dots, \lambda_p \}$. For every polynomial $Q$, $Q(u)(e_j) = Q(\mu_j) e_j$ (by induction on the powers, then by linearity). So $P(u)(e_j) = P(\mu_j) e_j = 0$ for every $j$: the endomorphism $P(u)$ vanishes on a basis, so it is zero.

**(2) ⟹ (1).** Let $P = \prod_{i=1}^{p} (X - a_i)$, with $a_1, \dots, a_p$ distinct, such that $P(u) = 0$. The polynomials $X - a_i$ are pairwise coprime (two degree-one polynomials with distinct roots have no nonconstant common divisor). The [kernel decomposition lemma](/en/kernel-decomposition-lemma-proof) gives

$$
E = \ker P(u) = \bigoplus_{i=1}^{p} \ker(u - a_i \, \mathrm{id}_E).
$$

Each nonzero $\ker(u - a_i \, \mathrm{id}_E)$ is the eigenspace of the eigenvalue $a_i$; the others are zero and can be removed from the sum. Gathering bases of these subspaces gives a basis of $E$ made of eigenvectors: $u$ is diagonalizable.

**(2) ⟺ (3).** The minimal polynomial annihilates $u$, so (3) implies (2). Conversely, $\pi_u$ divides every annihilating polynomial of $u$; if $P$ annihilates $u$ and splits with simple roots, its monic divisors are products of some of the $X - a_i$, so they split with simple roots, and so does $\pi_u$.

## Remarks

- **Induced endomorphism.** If $u$ is diagonalizable and $F$ is an invariant subspace, the endomorphism $u_F$ induced on $F$ is annihilated by the same polynomial with simple roots: it is diagonalizable. This corollary is used to simultaneously diagonalize two commuting diagonalizable endomorphisms.
- **Projections and reflections.** A projection is annihilated by $X^2 - X = X(X - 1)$, a reflection (symmetry) by $X^2 - 1 = (X - 1)(X + 1)$: both are diagonalizable.
- **Over $\R$, mind the field.** The rotation matrix $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ is annihilated by $X^2 + 1$, which splits with simple roots over $\C$ but not over $\R$: it is diagonalizable in $\mathcal{M}_2(\C)$, not in $\mathcal{M}_2(\R)$.

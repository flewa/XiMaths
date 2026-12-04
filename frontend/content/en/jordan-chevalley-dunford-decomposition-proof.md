---
title: Dunford (Jordan–Chevalley) decomposition: statement and proof
kind: proof
french: decomposition-de-dunford
levels: Second year of university (L2, MP)
description: Proof of the Dunford decomposition, also called the Jordan–Chevalley decomposition: every endomorphism with a split characteristic polynomial is uniquely the sum of a diagonalizable and a nilpotent endomorphism that commute.
---

## Statement

> **Theorem (Dunford, or Jordan–Chevalley).** Let $E$ be a vector space of finite dimension $n \geq 1$ over $\K$ and $u \in \mathcal{L}(E)$ whose characteristic polynomial splits over $\K$ (always the case if $\K = \C$). There is a unique pair $(d, \nu)$ of endomorphisms of $E$ such that
>
> $$
> u = d + \nu, \qquad d \text{ diagonalizable}, \qquad \nu \text{ nilpotent}, \qquad d \circ \nu = \nu \circ d.
> $$
>
> Moreover, $d$ and $\nu$ are polynomials in $u$.

## Idea

The Cayley–Hamilton theorem and the kernel decomposition lemma split $E$ into generalized eigenspaces $F_i = \ker(u - \lambda_i \, \mathrm{id})^{m_i}$. Define $d$ as $\lambda_i \, \mathrm{id}$ on each $F_i$; then $u - d$ is nilpotent. Uniqueness rests on a simple fact: an endomorphism that is both diagonalizable and nilpotent is zero.

## Proof

Write $\chi_u = \prod_{i=1}^{r} (X - \lambda_i)^{m_i}$, with $\lambda_1, \dots, \lambda_r$ distinct, and let $F_i = \ker(u - \lambda_i \, \mathrm{id}_E)^{m_i}$.

**Step 1: polynomial projections.** By the [Cayley–Hamilton theorem](/en/cayley-hamilton-theorem-proof), $\chi_u(u) = 0$; the polynomials $(X - \lambda_i)^{m_i}$ are pairwise coprime, so the [kernel decomposition lemma](/en/kernel-decomposition-lemma-proof) gives $E = \bigoplus_{i=1}^{r} F_i$. Let $p_i$ be the projection onto $F_i$ along $\bigoplus_{j \neq i} F_j$; by the kernel lemma, each $p_i$ is a polynomial in $u$. Each $F_i$ is invariant under $u$, as the kernel of a polynomial in $u$.

**Step 2: existence.** Let $d = \sum_{i=1}^{r} \lambda_i p_i$ and $\nu = u - d$. They are polynomials in $u$, so they commute.

- $d$ is diagonalizable: on each $F_i$ it acts as $\lambda_i \, \mathrm{id}$, and a basis adapted to $E = \bigoplus F_i$ consists of eigenvectors of $d$.
- $\nu$ is nilpotent: for $x \in F_i$, $\nu(x) = u(x) - \lambda_i x = (u - \lambda_i \, \mathrm{id})(x)$ and $\nu(x) \in F_i$. By induction, $\nu^m(x) = (u - \lambda_i \, \mathrm{id})^m(x)$, which vanishes for $m \geq m_i$. With $m = \max_i m_i$, $\nu^m$ vanishes on each $F_i$, hence on $E$.

**Step 3: uniqueness.** Let $(d', \nu')$ be another suitable pair. Since $d'$ commutes with $\nu'$, it commutes with $u = d' + \nu'$, hence with every polynomial in $u$, in particular with $d$ and $\nu$; likewise for $\nu'$. From $d + \nu = d' + \nu'$ we get

$$
d - d' = \nu' - \nu.
$$

- *$\nu' - \nu$ is nilpotent.* They commute and satisfy $\nu^n = \nu'^n = 0$ (the nilpotency index is at most $n$). By the binomial theorem, $(\nu' - \nu)^{2n} = \sum_{k=0}^{2n} \binom{2n}{k} \nu'^k (-\nu)^{2n-k} = 0$, since in each term $k \geq n$ or $2n - k \geq n$.
- *$d - d'$ is diagonalizable.* The endomorphisms $d$ and $d'$ commute. Each eigenspace $E_\lambda$ of $d$ is invariant under $d'$ (if $d(x) = \lambda x$, then $d(d'(x)) = d'(d(x)) = \lambda d'(x)$). The endomorphism induced by $d'$ on $E_\lambda$ is annihilated by the split polynomial with simple roots that annihilates $d'$, so it is diagonalizable. Gathering bases of eigenvectors of $d'$ in each $E_\lambda$ gives a basis of $E$ of common eigenvectors of $d$ and $d'$: in this basis $d - d'$ is diagonal.
- *Conclusion.* $d - d'$ is diagonalizable and nilpotent. Its eigenvalues are zero (if $(d - d')(x) = \mu x$ with $x \neq 0$, then $0 = (d - d')^{2n}(x) = \mu^{2n} x$, so $\mu = 0$), and a diagonalizable endomorphism whose only eigenvalue is $0$ is zero. So $d = d'$, then $\nu = \nu'$.

## Remarks

- **Commutation is essential.** $\begin{pmatrix} 1 & 1 \\ 0 & 2 \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & 2 \end{pmatrix} + \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ writes a matrix as the sum of a diagonal and a nilpotent matrix that **do not commute**; it is not its Dunford decomposition. This matrix has two distinct eigenvalues, so it is diagonalizable: its Dunford decomposition is $d = A$, $\nu = 0$.
- **Application to the exponential.** If $A = D + N$ (Dunford), then $e^A = e^D e^N$ because $D$ and $N$ commute, and $e^N = \sum_{k < n} \frac{N^k}{k!}$ is a finite sum: this computes the exponential of any complex matrix.

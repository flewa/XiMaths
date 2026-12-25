---
title: Gershgorin circle theorem: statement and proof
kind: proof
french: disques-de-gershgorin
levels: Second year of university (L2, MP)
description: Proof of the Gershgorin circle theorem locating the eigenvalues of a complex matrix in discs, with diagonally dominant matrices and an example.
updated: 2026-12-15
---

## Statement

> **Theorem (Gershgorin).** Let $A = (a_{ij}) \in \mathcal{M}_n(\C)$. For $i \in \{1, \dots, n\}$, let $R_i = \sum_{j \neq i} |a_{ij}|$. Every complex eigenvalue of $A$ lies in the union of the closed discs
>
> $$
> \bigcup_{i=1}^{n} \overline{D}(a_{ii}, R_i), \qquad \text{where} \quad \overline{D}(a_{ii}, R_i) = \{ z \in \C : |z - a_{ii}| \leq R_i \}.
> $$

## Idea

In the equation $AX = \lambda X$, look at the row of the largest coordinate of $X$ in absolute value: the triangle inequality is enough.

## Proof

Let $\lambda$ be an eigenvalue of $A$ and $X = (x_1, \dots, x_n)^\top \in \C^n$ an associated eigenvector, nonzero. Choose an index $i$ with $|x_i| = \max_{j} |x_j|$; since $X \neq 0$, $|x_i| > 0$.

Row $i$ of $AX = \lambda X$ reads $\sum_{j=1}^{n} a_{ij} x_j = \lambda x_i$, that is

$$
(\lambda - a_{ii}) \, x_i = \sum_{j \neq i} a_{ij} x_j.
$$

By the triangle inequality, and since $|x_j| \leq |x_i|$ for every $j$:

$$
\lvert \lambda - a_{ii} \rvert \, |x_i| \leq \sum_{j \neq i} |a_{ij}| \, |x_j| \leq \left( \sum_{j \neq i} |a_{ij}| \right) |x_i| = R_i |x_i|.
$$

Dividing by $|x_i| > 0$ gives $|\lambda - a_{ii}| \leq R_i$: $\lambda \in \overline{D}(a_{ii}, R_i)$.

## Remarks

- **Strictly diagonally dominant matrices.** If $|a_{ii}| > R_i$ for every $i$, then $0$ lies in no disc, so $0$ is not an eigenvalue: $A$ is **invertible**. This criterion is used for the matrices coming from the discretization of differential equations.
- **Column version.** $A$ and $A^\top$ have the same eigenvalues; one can also use the radii $C_j = \sum_{i \neq j} |a_{ij}|$, computed on the columns, and keep the better of the two localizations.
- **Example.** For $A = \begin{pmatrix} 4 & 1 & 0 \\ 1 & 4 & 1 \\ 0 & 1 & 4 \end{pmatrix}$, the discs are centered at $4$ with radii $1$, $2$, $1$: all eigenvalues lie in $[2, 6]$ (they are real since $A$ is real symmetric). In particular $A$ is invertible, and even positive definite. Its eigenvalues are $4$ and $4 \pm \sqrt{2}$.

See also: [Eigenvalues, diagonalization and triangularization](/en/eigenvalues-and-diagonalization) and [Matrices](/en/matrices).

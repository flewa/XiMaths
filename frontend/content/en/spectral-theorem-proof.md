---
title: Spectral theorem for real symmetric matrices: proof
kind: proof
french: theoreme-spectral
levels: Second year of university (L2, MP)
description: Proof of the real spectral theorem: a self-adjoint endomorphism of a Euclidean space has an orthonormal basis of eigenvectors, and every real symmetric matrix is orthogonally diagonalizable.
---

## Statement

> **Spectral theorem.** Let $E$ be a Euclidean space of dimension $n \geq 1$ and $u \in \mathcal{L}(E)$. The endomorphism $u$ is **self-adjoint** (that is, $\langle u(x), y \rangle = \langle x, u(y) \rangle$ for all $x, y \in E$) if and only if there is an orthonormal basis of $E$ made of eigenvectors of $u$.
>
> In matrix form: a matrix $A \in \mathcal{M}_n(\R)$ is symmetric if and only if there are $P \in O_n(\R)$ and a real diagonal matrix $D$ such that $A = P D P^\top$.

## Idea

Three ingredients: a real symmetric matrix has a **real** eigenvalue; the orthogonal complement of a subspace invariant under a self-adjoint $u$ is again invariant; conclude by induction on the dimension, removing one eigenline at a time.

## Proof

**Converse direction.** If $\mathcal{B}$ is an orthonormal basis of eigenvectors, the matrix of $u$ in $\mathcal{B}$ is diagonal, hence symmetric. In an orthonormal basis, $u$ is self-adjoint if and only if its matrix is symmetric: $u$ is self-adjoint.

**Direct direction, step 1: a real eigenvalue.** Let $A \in \mathcal{S}_n(\R)$ be the matrix of $u$ in an orthonormal basis. The polynomial $\chi_A$ has a complex root $\lambda$ ([fundamental theorem of algebra](/en/fundamental-theorem-of-algebra-proof)); let $Z \in \C^n$ be nonzero with $AZ = \lambda Z$. The number $s = \overline{Z}^\top A Z$ satisfies

$$
s = \lambda \, \overline{Z}^\top Z = \lambda \sum_{k=1}^{n} |z_k|^2, \qquad \overline{s} = Z^\top A \overline{Z} = \big( Z^\top A \overline{Z} \big)^\top = \overline{Z}^\top A^\top Z = s,
$$

using that $A$ is real, that a scalar equals its transpose, and that $A^\top = A$. So $s$ is real, and $\lambda = \dfrac{s}{\sum |z_k|^2}$ is real. Since $\lambda$ is a real root of $\chi_A = \chi_u$, it is an eigenvalue of $u$.

**Step 2: orthogonal complement of an invariant subspace.** Let $F$ be a subspace invariant under $u$. For $x \in F^\perp$ and $y \in F$, we have $u(y) \in F$, so $\langle u(x), y \rangle = \langle x, u(y) \rangle = 0$. Thus $u(x) \in F^\perp$: $F^\perp$ is invariant under $u$.

**Step 3: induction on $n$.** For $n = 1$, any unit vector works. Assume the result in dimension $n - 1$, and let $u$ be self-adjoint on $E$ of dimension $n \geq 2$. By step 1, $u$ has a real eigenvalue $\lambda$; let $e_1$ be an associated eigenvector of norm $1$. The line $D = \operatorname{span}(e_1)$ is invariant under $u$, so $H = D^\perp$, of dimension $n - 1$, is too (step 2). The endomorphism $u_H$ induced on $H$ is self-adjoint for the inner product restricted to $H$. By the induction hypothesis, $H$ has an orthonormal basis $(e_2, \dots, e_n)$ of eigenvectors of $u_H$, hence of $u$. Then $(e_1, e_2, \dots, e_n)$ is an orthonormal basis of $E$ made of eigenvectors of $u$.

**Matrix form.** If $A$ is symmetric, the canonically associated endomorphism is self-adjoint for the standard inner product of $\R^n$; the change-of-basis matrix $P$ from the standard basis to an orthonormal basis of eigenvectors is orthogonal, and $A = P D P^{-1} = P D P^\top$.

## Remarks

- **Orthogonal eigenspaces.** If $u(x) = \lambda x$ and $u(y) = \mu y$ with $\lambda \neq \mu$, then $\lambda \langle x, y \rangle = \langle u(x), y \rangle = \langle x, u(y) \rangle = \mu \langle x, y \rangle$, so $\langle x, y \rangle = 0$. The theorem therefore also says that $E$ is the orthogonal direct sum of the eigenspaces of $u$.
- **Being real is essential.** The complex symmetric matrix $\begin{pmatrix} 1 & i \\ i & -1 \end{pmatrix}$ is nonzero and nilpotent (its square is zero): it is not diagonalizable.
- **Application.** A real symmetric matrix is positive semidefinite if and only if its eigenvalues are nonnegative: in an orthonormal basis of eigenvectors, $X^\top A X = \sum \lambda_k y_k^2$.

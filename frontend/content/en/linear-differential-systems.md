---
title: Linear differential systems and second-order equations
kind: sheet
french: systemes-differentiels-lineaires
levels: Second year of university (L2, MP)
description: Summary on linear differential systems X' = AX + B: existence and uniqueness, matrix exponential, Wronskian and variation of parameters.
updated: 2026-12-15
---

## Setting and notation

Throughout this sheet, $\K = \R$ or $\C$, $n \geq 1$, $I$ is an interval, and $A : I \to \mathcal{M}_n(\K)$, $B : I \to \mathcal{M}_{n,1}(\K)$ are **continuous**. We study the system $(S) : X' = A(t) X + B(t)$, and the homogeneous system $(S_0) : X' = A(t) X$. A solution is a differentiable function $X : I \to \mathcal{M}_{n,1}(\K)$ that satisfies the system at every point of $I$.

## Linear Cauchy–Lipschitz theorem and structure

> **Linear Cauchy–Lipschitz theorem.** For all $t_0 \in I$ and $X_0 \in \mathcal{M}_{n,1}(\K)$, there is a unique solution $X$ of $(S)$ **defined on the whole of $I$** such that $X(t_0) = X_0$.

> **Theorem (structure).**
>
> 1. The set $\mathcal{S}_0$ of solutions of $(S_0)$ on $I$ is a vector subspace of dimension $n$; for every $t_0 \in I$, the map $X \mapsto X(t_0)$ is an isomorphism from $\mathcal{S}_0$ onto $\mathcal{M}_{n,1}(\K)$.
> 2. The solutions of $(S)$ on $I$ are the $X_p + X_0$, where $X_p$ is a particular solution of $(S)$ and $X_0$ ranges over $\mathcal{S}_0$.

## Systems with constant coefficients

In this section, $A \in \mathcal{M}_n(\K)$ is a constant matrix.

> **Definition (matrix exponential).** For $M \in \mathcal{M}_n(\K)$, the series $\sum \frac{M^k}{k!}$ converges; its sum is written $e^M$ or $\exp(M)$.

> **Proposition.**
>
> 1. If $M$ and $N$ commute, then $e^{M + N} = e^M e^N$; in particular $e^M$ is invertible, with inverse $e^{-M}$.
> 2. For $P \in GL_n(\K)$, $e^{P M P^{-1}} = P e^M P^{-1}$; for $D = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$, $e^D = \operatorname{diag}(e^{\lambda_1}, \dots, e^{\lambda_n})$.
> 3. The function $t \mapsto e^{tA}$ is $\mathcal{C}^1$ on $\R$, with derivative $t \mapsto A e^{tA} = e^{tA} A$.

> **Theorem.** The solution of $X' = AX$ on $\R$ with $X(t_0) = X_0$ is $t \mapsto e^{(t - t_0) A} X_0$.

**In practice, if $A$ is diagonalizable**: let $(V_1, \dots, V_n)$ be a basis of eigenvectors, associated with the eigenvalues $\lambda_1, \dots, \lambda_n$. The solutions of $X' = AX$ are the functions $t \mapsto \sum_{i=1}^{n} c_i e^{\lambda_i t} V_i$, $(c_1, \dots, c_n) \in \K^n$. If $A$ is only triangularizable, set $X = PY$ with $P^{-1} A P$ triangular, and solve the triangular system in $Y$ starting from the last row.

## Second-order scalar equations

Let $a, b, c : I \to \K$ be continuous, and $(E) : y'' + a(t) y' + b(t) y = c(t)$, with homogeneous equation $(E_0)$. Setting $X = \begin{pmatrix} y \\ y' \end{pmatrix}$, $(E)$ becomes a system of size $2$; hence:

> **Theorem.**
>
> 1. For all $t_0 \in I$ and $(y_0, y_1) \in \K^2$, there is a unique solution of $(E)$ on $I$ with $y(t_0) = y_0$ and $y'(t_0) = y_1$.
> 2. The solutions of $(E_0)$ on $I$ form a vector space of dimension $2$; those of $(E)$ are the $y_p + y_0$, with $y_p$ a particular solution and $y_0$ a solution of $(E_0)$.

> **Wronskian.** For two solutions $y_1, y_2$ of $(E_0)$, let $W = y_1 y_2' - y_1' y_2$. Then $W' = -a W$ on $I$; so $W$ is either identically zero or never vanishes on $I$. The pair $(y_1, y_2)$ is a basis of the solution space of $(E_0)$ if and only if $W(t_0) \neq 0$ for some (every) $t_0 \in I$.

**Variation of parameters.** If $(y_1, y_2)$ is a basis of solutions of $(E_0)$, look for a solution of $(E)$ of the form $y = \lambda_1 y_1 + \lambda_2 y_2$, with $\lambda_1, \lambda_2$ differentiable and

$$
\lambda_1' y_1 + \lambda_2' y_2 = 0 \qquad \text{and} \qquad \lambda_1' y_1' + \lambda_2' y_2' = c.
$$

The determinant of this system in $(\lambda_1', \lambda_2')$ is the Wronskian, which does not vanish.

**A known solution.** If $y_1$ is a solution of $(E_0)$ that does not vanish on an interval $J \subset I$, look for solutions of the form $y = z y_1$: the resulting equation is first order in $z'$.

**Power series solutions.** Look for $y(t) = \sum a_n t^n$, get a recurrence relation on the $a_n$, determine the radius of convergence $R$, then check that the sum is a solution on $(-R, R) \cap I$.

## Common mistakes

- Applying the linear Cauchy–Lipschitz theorem to $\alpha(t) y'' + \beta(t) y' + \gamma(t) y = \delta(t)$ on an interval where $\alpha$ vanishes: the equation must first be put in normalized form.
- Writing $e^{A + B} = e^A e^B$ for matrices that do not commute.
- Concluding that two solutions form a basis because they are not proportional at one point: a nonzero Wronskian is needed.

See also: [Linear differential equations of first and second order](/en/linear-differential-equations) and [Nonlinear ODEs: Picard–Lindelöf and maximal solutions](/en/cauchy-lipschitz-theorem-maximal-solutions).

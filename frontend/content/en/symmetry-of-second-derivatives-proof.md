---
title: Clairaut–Schwarz theorem: symmetry of second derivatives
kind: proof
french: theoreme-de-schwarz
levels: Second year of university (L2, MP)
description: Proof that mixed partial derivatives of a C² function are equal, with the mean value theorem on a second difference and the classic counterexample.
updated: 2026-12-15
---

## Statement

> **Theorem (Schwarz, also called Clairaut's theorem).** Let $U$ be an open subset of $\R^2$ and $f : U \to \R$ of class $\mathcal{C}^2$. Then, at every point of $U$,
>
> $$
> \frac{\partial^2 f}{\partial x \, \partial y} = \frac{\partial^2 f}{\partial y \, \partial x}.
> $$

In the French MP syllabus, the statement is required but not its proof. The result holds for $f : U \subset \R^n \to \R$ of class $\mathcal{C}^2$ and any two variables, since the others are fixed.

## Idea

Consider the "second difference" $\Delta(h, k) = f(a + h, b + k) - f(a + h, b) - f(a, b + k) + f(a, b)$. It is symmetric in $x$ and $y$. Applying the mean value theorem twice, once starting with $x$, once with $y$, it can be written as $hk$ times either mixed derivative, evaluated at points close to $(a, b)$. Then let $(h, k)$ tend to $(0, 0)$.

## Proof

Write $\partial_x f = \frac{\partial f}{\partial x}$, and $\partial_y \partial_x f = \frac{\partial^2 f}{\partial y \, \partial x}$ for the derivative with respect to $y$ of $\partial_x f$. Let $(a, b) \in U$ and $r > 0$ such that the open ball with center $(a, b)$ and radius $r$ is contained in $U$. For $0 < |h| < \frac{r}{2}$ and $0 < |k| < \frac{r}{2}$, the points $(a + sh, b + tk)$, $s, t \in [0, 1]$, lie in this ball, at distance at most $\sqrt{h^2 + k^2} < r$ from $(a, b)$. Let

$$
\Delta(h, k) = f(a + h, b + k) - f(a + h, b) - f(a, b + k) + f(a, b).
$$

**Starting with $x$.** Let $\phi(s) = f(s, b + k) - f(s, b)$, defined and differentiable for $s$ between $a$ and $a + h$. We have $\Delta(h, k) = \phi(a + h) - \phi(a)$, and the mean value theorem gives $\theta \in (0, 1)$ such that

$$
\Delta(h, k) = h \, \phi'(a + \theta h) = h \big( \partial_x f(a + \theta h, b + k) - \partial_x f(a + \theta h, b) \big).
$$

Apply the mean value theorem again to $y \mapsto \partial_x f(a + \theta h, y)$, between $b$ and $b + k$: there is $\theta' \in (0, 1)$ such that

$$
\Delta(h, k) = h k \; \partial_y \partial_x f(a + \theta h, b + \theta' k).
$$

**Starting with $y$.** Likewise, with $\psi(t) = f(a + h, t) - f(a, t)$, we have $\Delta(h, k) = \psi(b + k) - \psi(b)$, and two applications of the mean value theorem give $\theta'', \theta''' \in (0, 1)$ such that

$$
\Delta(h, k) = h k \; \partial_x \partial_y f(a + \theta''' h, b + \theta'' k).
$$

**Taking the limit.** Equating the two expressions and dividing by $hk \neq 0$:

$$
\partial_y \partial_x f(a + \theta h, b + \theta' k) = \partial_x \partial_y f(a + \theta''' h, b + \theta'' k).
$$

As $(h, k) \to (0, 0)$, both points tend to $(a, b)$, since the $\theta$'s lie in $(0, 1)$. The mixed derivatives are continuous, since $f$ is of class $\mathcal{C}^2$: in the limit, $\partial_y \partial_x f(a, b) = \partial_x \partial_y f(a, b)$.

## Remarks

- **The continuity assumption matters.** For $f(x, y) = \dfrac{xy (x^2 - y^2)}{x^2 + y^2}$ and $f(0, 0) = 0$, we find $\partial_x f(0, y) = -y$ and $\partial_y f(x, 0) = x$, so $\partial_y \partial_x f(0, 0) = -1$ and $\partial_x \partial_y f(0, 0) = 1$. The second derivatives exist but are not continuous at $(0, 0)$.
- **Hessian matrix.** For $f$ of class $\mathcal{C}^2$ on an open subset of $\R^n$, the theorem says that the Hessian matrix $\left( \frac{\partial^2 f}{\partial x_i \, \partial x_j} \right)$ is symmetric: the spectral theorem applies, which is used to study critical points.
- **Necessary condition.** If a vector field $(P, Q)$ of class $\mathcal{C}^1$ is the gradient of a function $f$, then $f$ is of class $\mathcal{C}^2$ and the theorem gives $\frac{\partial P}{\partial y} = \frac{\partial Q}{\partial x}$. A field that does not satisfy this equality is therefore not a gradient.

See also: [Differential calculus in several variables](/en/differential-calculus-several-variables) and [Functions of two variables](/en/functions-of-two-variables).

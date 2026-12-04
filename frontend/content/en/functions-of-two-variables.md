---
title: Functions of two variables
kind: sheet
french: fonctions-deux-variables
levels: First and second year of university (L1, L2, MPSI)
description: Summary on real functions of two variables: open sets, continuity, partial derivatives, C1 functions, first-order expansion, tangent plane, gradient, chain rule, critical points and local extrema.
---

## Setting and notation

$\R^2$ is equipped with the Euclidean norm $\|(x, y)\| = \sqrt{x^2 + y^2}$. The **open ball** with center $a$ and radius $r > 0$ is $B(a, r) = \{ m \in \R^2 : \|m - a\| < r \}$. A subset $U$ of $\R^2$ is **open** if, for every $a \in U$, there is $r > 0$ with $B(a, r) \subset U$. Throughout this sheet, $U$ is an open subset of $\R^2$ and $f : U \to \R$. The graph of $f$ is the surface with equation $z = f(x, y)$.

**Continuity.** The function $f$ is continuous at $a \in U$ if $f(m) \to f(a)$ as $\|m - a\| \to 0$. Sums, products, quotients and compositions of continuous functions are continuous.

## Partial derivatives

> **Definition.** Let $(x_0, y_0) \in U$. The **partial derivative** of $f$ with respect to $x$ at $(x_0, y_0)$, if it exists, is
>
> $$
> \frac{\partial f}{\partial x}(x_0, y_0) = \lim_{t \to 0} \frac{f(x_0 + t, y_0) - f(x_0, y_0)}{t},
> $$
>
> that is, the derivative at $x_0$ of $x \mapsto f(x, y_0)$; likewise for $\dfrac{\partial f}{\partial y}$. The function $f$ is of **class $\mathcal{C}^1$** on $U$ if both partial derivatives exist and are continuous on $U$.

Existence of partial derivatives does not imply continuity: $f(x, y) = \dfrac{xy}{x^2 + y^2}$, extended by $f(0, 0) = 0$, has zero partial derivatives at $(0, 0)$, but $f(t, t) = \frac{1}{2}$ for $t \neq 0$, so $f$ is not continuous at $(0, 0)$.

> **Theorem (first-order expansion).** If $f$ is of class $\mathcal{C}^1$ on $U$ and $(x_0, y_0) \in U$, then, as $(h, k) \to (0, 0)$,
>
> $$
> f(x_0 + h, y_0 + k) = f(x_0, y_0) + \frac{\partial f}{\partial x}(x_0, y_0) \, h + \frac{\partial f}{\partial y}(x_0, y_0) \, k + o\big( \|(h, k)\| \big).
> $$

The **tangent plane** to the surface $z = f(x, y)$ at the point $(x_0, y_0, f(x_0, y_0))$ has equation $z - z_0 = \frac{\partial f}{\partial x}(x_0, y_0)(x - x_0) + \frac{\partial f}{\partial y}(x_0, y_0)(y - y_0)$, where $z_0 = f(x_0, y_0)$.

## Gradient and chain rule

For $f$ of class $\mathcal{C}^1$, the **gradient** at $a = (x_0, y_0)$ is the vector $\nabla f(a) = \left( \dfrac{\partial f}{\partial x}(a), \dfrac{\partial f}{\partial y}(a) \right)$. The first-order expansion reads $f(a + v) = f(a) + \langle \nabla f(a), v \rangle + o(\|v\|)$, and the **directional derivative** along the vector $u$ is

$$
\lim_{t \to 0} \frac{f(a + t u) - f(a)}{t} = \langle \nabla f(a), u \rangle.
$$

If $\nabla f(a) \neq 0$, among unit vectors $u$, this derivative is largest for $u = \dfrac{\nabla f(a)}{\|\nabla f(a)\|}$: the gradient points in the direction in which $f$ increases fastest.

> **Theorem (chain rule).** Let $f$ be of class $\mathcal{C}^1$ on $U$ and $x, y : I \to \R$ of class $\mathcal{C}^1$ on an interval $I$, with $(x(t), y(t)) \in U$ for every $t$. Then $g : t \mapsto f\big( x(t), y(t) \big)$ is of class $\mathcal{C}^1$ and
>
> $$
> g'(t) = \frac{\partial f}{\partial x}\big( x(t), y(t) \big) \, x'(t) + \frac{\partial f}{\partial y}\big( x(t), y(t) \big) \, y'(t) = \big\langle \nabla f(\gamma(t)), \gamma'(t) \big\rangle,
> $$
>
> where $\gamma(t) = (x(t), y(t))$.

Consequence: the gradient is orthogonal to the **level curves** of $f$. Likewise, if $\varphi$ and $\psi$ are of class $\mathcal{C}^1$ and $g(u, v) = f\big( \varphi(u, v), \psi(u, v) \big)$, then

$$
\frac{\partial g}{\partial u} = \frac{\partial f}{\partial x} \, \frac{\partial \varphi}{\partial u} + \frac{\partial f}{\partial y} \, \frac{\partial \psi}{\partial u},
$$

where the derivatives of $f$ are taken at $\big( \varphi(u, v), \psi(u, v) \big)$; likewise for $\dfrac{\partial g}{\partial v}$. Example: in polar coordinates, $g(r, \theta) = f(r \cos \theta, r \sin \theta)$ satisfies $\dfrac{\partial g}{\partial r} = \cos \theta \, \dfrac{\partial f}{\partial x} + \sin \theta \, \dfrac{\partial f}{\partial y}$.

## Extrema

The function $f$ has a **local maximum** at $a$ if there is $r > 0$ with $f(m) \leq f(a)$ for every $m \in U \cap B(a, r)$; a **global** maximum if $f(m) \leq f(a)$ for every $m \in U$. Likewise for minima. A **critical point** of $f$ is a point where $\nabla f$ vanishes.

> **Theorem.** If $f$ is of class $\mathcal{C}^1$ on the open set $U$ and has a local extremum at $a \in U$, then $a$ is a critical point: $\nabla f(a) = 0$.

The converse is false: $(x, y) \mapsto x^2 - y^2$ has a critical point at $(0, 0)$ without an extremum there (saddle point). To conclude, study the sign of $f(a + v) - f(a)$ near $a$.

For more variables, the differential and second-order conditions: [Differential calculus in several variables](/en/differential-calculus-several-variables).

## Common mistakes

- Deducing continuity from the existence of partial derivatives.
- Looking for extrema only among critical points when $f$ is defined on a set that is not open: an extremum can be reached on the boundary.
- Forgetting, in the chain rule, that the partial derivatives of $f$ are evaluated at the point $\big( x(t), y(t) \big)$ and not at $t$.

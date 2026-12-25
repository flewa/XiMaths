---
title: Differential calculus in several variables
kind: sheet
french: calcul-differentiel
levels: Second year of university (L2, MP)
description: Multivariable calculus summary: partial derivatives, differential, chain rule and Jacobian, gradient, Schwarz's theorem, Hessian and extrema.
updated: 2026-12-15
---

## Setting and notation

Throughout this sheet, $U$ is an **open** subset of $\R^n$, $f : U \to \R^p$ and $a \in U$. $\R^n$ has its usual Euclidean structure; $(e_1, \dots, e_n)$ is its standard basis, and for $h \in \R^n$ we write $h = (h_1, \dots, h_n)$. The statements extend to finite-dimensional normed vector spaces.

## Partial derivatives and the differential

> **Definition.**
>
> 1. For $v \in \R^n$, the **directional derivative of $f$ at $a$ along $v$** is, if it exists, $D_v f(a) = \lim_{t \to 0} \dfrac{f(a + t v) - f(a)}{t}$. The **partial derivatives** are $\dfrac{\partial f}{\partial x_i}(a) = D_{e_i} f(a)$.
> 2. The function $f$ is **differentiable at $a$** if there is a linear map $L : \R^n \to \R^p$ such that, as $h \to 0$,
>
> $$
> f(a + h) = f(a) + L(h) + o(\|h\|).
> $$
>
> This map is then unique: it is the **differential** of $f$ at $a$, written $df(a)$.

> **Proposition.** If $f$ is differentiable at $a$, then $f$ is continuous at $a$, has a directional derivative along every vector $v$, and
>
> $$
> D_v f(a) = df(a)(v), \qquad df(a)(h) = \sum_{i=1}^{n} h_i \frac{\partial f}{\partial x_i}(a).
> $$

The converse is false: the function defined on $\R^2$ by $f(x, y) = \dfrac{xy}{x^2 + y^2}$ if $(x, y) \neq (0, 0)$ and $f(0, 0) = 0$ has two zero partial derivatives at $(0, 0)$, without being continuous there (it equals $\frac{1}{2}$ on the line $y = x$ minus the origin).

> **Definition and theorem ($\mathcal{C}^1$ functions).** The function $f$ is **of class $\mathcal{C}^1$** on $U$ if its partial derivatives exist and are continuous on $U$. A $\mathcal{C}^1$ function on $U$ is differentiable at every point of $U$.

## Chain rule

> **Theorem.** Let $f : U \to \R^p$ be differentiable at $a$, $V$ an open subset of $\R^p$ containing $f(U)$, and $g : V \to \R^q$ differentiable at $f(a)$. Then $g \circ f$ is differentiable at $a$ and
>
> $$
> d(g \circ f)(a) = dg\big( f(a) \big) \circ df(a).
> $$
>
> Jacobian matrices multiply: $J_{g \circ f}(a) = J_g\big( f(a) \big) \, J_f(a)$.

Along a curve: if $\gamma : I \to U$ is differentiable on an interval $I$ and $f : U \to \R$ is differentiable, then $(f \circ \gamma)'(t) = df\big( \gamma(t) \big)\big( \gamma'(t) \big) = \sum_{i=1}^{n} \gamma_i'(t) \, \dfrac{\partial f}{\partial x_i}\big( \gamma(t) \big)$.

## Gradient and critical points

In this section, $f : U \to \R$. If $f$ is differentiable at $a$, its **gradient** $\nabla f(a)$ is the unique vector such that $df(a)(h) = \langle \nabla f(a), h \rangle$ for every $h \in \R^n$; in the standard basis, $\nabla f(a) = \left( \frac{\partial f}{\partial x_1}(a), \dots, \frac{\partial f}{\partial x_n}(a) \right)$. A **critical point** is a point $a$ such that $\nabla f(a) = 0$.

> **Theorem (necessary condition for a local extremum).** If $f$ is differentiable at $a$ and has a local extremum at $a$, and $a$ belongs to the **open** set $U$, then $\nabla f(a) = 0$.

The converse is false: $(x, y) \mapsto x^2 - y^2$ has a critical point at $(0, 0)$, which is not an extremum (saddle point). On a set that is not open, an extremum can be attained on the boundary at a non-critical point.

## Second order

> **Schwarz's theorem.** If $f$ is $\mathcal{C}^2$ on $U$, then for all $i, j \in \{1, \dots, n\}$: $\dfrac{\partial^2 f}{\partial x_i \partial x_j} = \dfrac{\partial^2 f}{\partial x_j \partial x_i}$.

For $f : U \to \R$ of class $\mathcal{C}^2$, the **Hessian matrix** $H_f(a) = \left( \frac{\partial^2 f}{\partial x_i \partial x_j}(a) \right)_{1 \leq i, j \leq n}$ is therefore real symmetric, and (second-order Taylor–Young formula):

$$
f(a + h) = f(a) + \langle \nabla f(a), h \rangle + \frac{1}{2} h^\top H_f(a) h + o(\|h\|^2).
$$

> **Theorem.** Let $f : U \to \R$ be $\mathcal{C}^2$ and $a$ a critical point of $f$.
>
> 1. If $H_f(a) \in \mathcal{S}_n^{++}(\R)$ (all eigenvalues positive), $f$ has a strict local minimum at $a$.
> 2. If all the eigenvalues of $H_f(a)$ are negative, $f$ has a strict local maximum at $a$.
> 3. If $H_f(a)$ has a positive eigenvalue and a negative eigenvalue, $f$ has no local extremum at $a$.
> 4. In the other cases (a zero eigenvalue), no conclusion can be drawn without further study.

For $n = 2$, with $r = \frac{\partial^2 f}{\partial x^2}(a)$, $s = \frac{\partial^2 f}{\partial x \partial y}(a)$ and $t = \frac{\partial^2 f}{\partial y^2}(a)$: if $rt - s^2 > 0$, there is a strict local extremum (a minimum if $r > 0$, a maximum if $r < 0$); if $rt - s^2 < 0$, there is no extremum; if $rt - s^2 = 0$, no conclusion.

## Common mistakes

- Concluding differentiability (or continuity) because the partial derivatives exist.
- Looking for the extrema of a function on a closed set only among its critical points: the boundary must be studied too.
- Concluding "local minimum" at a critical point where the Hessian is only positive semidefinite (with a zero eigenvalue): $(x, y) \mapsto x^2 - y^4$ has a positive semidefinite Hessian at $(0, 0)$ without having a minimum there.

See also: [Clairaut–Schwarz theorem: symmetry of second derivatives](/en/symmetry-of-second-derivatives-proof) and [Functions of two variables](/en/functions-of-two-variables).

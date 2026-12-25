---
title: Linear differential equations of first and second order
kind: sheet
french: equations-differentielles
levels: First year of university (L1, MPSI, PCSI)
description: Summary on linear ODEs of first and second order: variation of the constant, characteristic equation and particular solutions for common right-hand sides.
updated: 2026-12-15
---

## Setting and notation

Throughout this sheet, $\K = \R$ or $\C$, $I$ is an interval, and the functions $a, b, f : I \to \K$ are **continuous**. A **solution** on $I$ of a differential equation is a function that is differentiable (twice differentiable for order 2) on $I$ and satisfies the equation at every point of $I$.

## First-order equations

Consider the equation $(E) : y' + a(x) y = b(x)$ and the associated homogeneous equation $(H) : y' + a(x) y = 0$.

> **Theorem.** Let $A$ be an antiderivative of $a$ on $I$.
>
> 1. The solutions of $(H)$ on $I$ are the functions $x \mapsto \lambda e^{-A(x)}$, $\lambda \in \K$.
> 2. If $y_p$ is a solution of $(E)$ on $I$, the solutions of $(E)$ on $I$ are the functions $y_p + y_h$, where $y_h$ ranges over the solutions of $(H)$.
> 3. **Initial value problem:** for all $x_0 \in I$ and $y_0 \in \K$, there is a unique solution $y$ of $(E)$ on $I$ with $y(x_0) = y_0$.

**Variation of the constant.** The function $y : x \mapsto \lambda(x) e^{-A(x)}$, with $\lambda$ differentiable on $I$, solves $(E)$ if and only if $\lambda'(x) = b(x) e^{A(x)}$ for every $x \in I$.

**Superposition principle.** If $y_1$ solves $y' + a y = b_1$ and $y_2$ solves $y' + a y = b_2$, then $\lambda y_1 + \mu y_2$ solves $y' + a y = \lambda b_1 + \mu b_2$.

**Non-normalized equation** (outside the French first-year syllabus, but frequent in exercises). For $\alpha(x) y' + \beta(x) y = \gamma(x)$, solve on each interval where $\alpha$ does not vanish, dividing by $\alpha$. At the points where $\alpha$ vanishes, study separately how solutions **join**: there may be no solution on the whole interval, or infinitely many.

## Second-order equations with constant coefficients

Let $p, q \in \K$ and $(E) : y'' + p y' + q y = f(x)$, with homogeneous equation $(H) : y'' + p y' + q y = 0$. The **characteristic equation** is $r^2 + p r + q = 0$.

> **Theorem (complex solutions).** Assume $\K = \C$.
>
> 1. If the characteristic equation has two distinct roots $r_1$ and $r_2$, the solutions of $(H)$ on $\R$ are the functions $x \mapsto \lambda e^{r_1 x} + \mu e^{r_2 x}$, $(\lambda, \mu) \in \C^2$.
> 2. If it has a double root $r$, they are the functions $x \mapsto (\lambda + \mu x) e^{r x}$, $(\lambda, \mu) \in \C^2$.

> **Theorem (real solutions).** Assume $p, q \in \R$ and look for real-valued solutions. Let $\Delta = p^2 - 4q$.
>
> 1. If $\Delta > 0$, with real roots $r_1 \neq r_2$: $x \mapsto \lambda e^{r_1 x} + \mu e^{r_2 x}$, $(\lambda, \mu) \in \R^2$.
> 2. If $\Delta = 0$, with double root $r$: $x \mapsto (\lambda + \mu x) e^{r x}$, $(\lambda, \mu) \in \R^2$.
> 3. If $\Delta < 0$, with roots $\alpha \pm i\omega$, $\alpha \in \R$ and $\omega > 0$: $x \mapsto e^{\alpha x} \big( \lambda \cos(\omega x) + \mu \sin(\omega x) \big)$, $(\lambda, \mu) \in \R^2$.

> **Theorem.** The solutions of $(E)$ on $I$ are the $y_p + y_h$, where $y_p$ is a particular solution of $(E)$ on $I$ and $y_h$ ranges over the solutions of $(H)$. For all $x_0 \in I$ and $(y_0, y_1) \in \K^2$, there is a unique solution $y$ of $(E)$ on $I$ with $y(x_0) = y_0$ and $y'(x_0) = y_1$.

**Right-hand side $f(x) = A e^{m x}$** ($A, m \in \C$). There is a particular solution of the form $x \mapsto B x^k e^{m x}$ with $B \in \C$, where $k = 0$ if $m$ is not a root of the characteristic equation, $k = 1$ if $m$ is a simple root, $k = 2$ if $m$ is a double root. For $f(x) = A \cos(\omega x)$ or $A \sin(\omega x)$ with real $p, q, A, \omega$, solve with $A e^{i\omega x}$ then take the real or imaginary part.

**Polynomial right-hand side** of degree $d$. There is a polynomial particular solution: of degree $d$ if $q \neq 0$, of degree $d + 1$ if $q = 0$ and $p \neq 0$, of degree $d + 2$ if $p = q = 0$. Find it by identifying coefficients.

**Dimension.** The solutions of $y' + a(x) y = 0$ form a vector space of dimension $1$, those of $y'' + p y' + q y = 0$ a vector space of dimension $2$.

## Common mistakes

- Solving $\alpha(x) y' + \beta(x) y = \gamma(x)$ without restricting to an interval where $\alpha$ does not vanish.
- Writing real solutions with complex constants, or the other way round.
- Forgetting the factor $x^k$ when the coefficient $m$ of the right-hand side is a root of the characteristic equation.
- Fitting the constants of an initial value problem on the homogeneous solution alone, before adding the particular solution.

See also: [Linear differential systems and second-order equations](/en/linear-differential-systems) and [Nonlinear ODEs: Picard–Lindelöf and maximal solutions](/en/cauchy-lipschitz-theorem-maximal-solutions).

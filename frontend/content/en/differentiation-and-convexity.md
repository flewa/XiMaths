---
title: Differentiation and convexity
kind: sheet
french: derivation
levels: First year of university (L1, MPSI, PCSI)
description: First-year summary on differentiation: rules, inverse functions, extrema, Rolle and the mean value theorem, Leibniz formula, convexity and Jensen.
updated: 2026-12-23
---

## Setting and notation

Throughout this sheet, $I$ is an interval, $f : I \to \R$ and $a \in I$. Unless stated otherwise, $a < b$ denote two real numbers.

## Derivative at a point

> **Definition.** The function $f$ is **differentiable at $a$** if the difference quotient $\dfrac{f(x) - f(a)}{x - a}$ has a finite limit as $x$ tends to $a$ with $x \in I \setminus \{a\}$. This limit is written $f'(a)$.

Equivalently, $f$ is differentiable at $a$ if and only if there is $\ell \in \R$ with $f(a + h) = f(a) + \ell h + o(h)$ as $h \to 0$; then $\ell = f'(a)$.

Differentiable at $a$ $\implies$ continuous at $a$. The converse is false: $x \mapsto |x|$ is continuous at $0$ and not differentiable there.

> **Proposition (rules).** If $f$ and $g$ are differentiable at $a$, then $f + g$, $fg$ and, if $g(a) \neq 0$, $\frac{f}{g}$ are differentiable at $a$, with $(fg)'(a) = f'(a) g(a) + f(a) g'(a)$ and $\left( \frac{f}{g} \right)'(a) = \frac{f'(a) g(a) - f(a) g'(a)}{g(a)^2}$.
>
> If $f$ is differentiable at $a$ and $g$, defined on an interval containing $f(I)$, is differentiable at $f(a)$, then $g \circ f$ is differentiable at $a$ and $(g \circ f)'(a) = f'(a) \, g'\big( f(a) \big)$.

> **Theorem (derivative of the inverse).** Let $f$ be continuous and strictly monotone on $I$, and $b = f(a)$. If $f$ is differentiable at $a$ and $f'(a) \neq 0$, then $f^{-1}$ is differentiable at $b$ and
>
> $$
> (f^{-1})'(b) = \frac{1}{f'\big( f^{-1}(b) \big)}.
> $$
>
> If $f'(a) = 0$, the function $f^{-1}$ is not differentiable at $b$: its graph has a vertical tangent there.

## Extrema and Rolle's theorem

> **Proposition (necessary condition for a local extremum).** If $f$ has a local extremum at a point $a$ in the **interior** of $I$ and $f$ is differentiable at $a$, then $f'(a) = 0$.

Both assumptions matter, and the converse is false:

- $x \mapsto x^3$ has zero derivative at $0$ without an extremum there;
- $x \mapsto x$ on $[0, 1]$ has a minimum at $0$, an endpoint of the interval, where its derivative is $1$.

> **Theorem (Rolle).** If $f$ is continuous on $[a, b]$, differentiable on $(a, b)$, and $f(a) = f(b)$, there is $c \in (a, b)$ with $f'(c) = 0$.

> **Theorem (mean value theorem).** If $f$ is continuous on $[a, b]$ and differentiable on $(a, b)$, there is $c \in (a, b)$ such that
>
> $$
> f(b) - f(a) = f'(c) (b - a).
> $$

> **Theorem (mean value inequality).** If $f$ is differentiable on $I$ and there is $k \in \R_+$ with $|f'(x)| \leq k$ for every $x \in I$, then $f$ is $k$-Lipschitz on $I$.

## Monotonicity

> **Theorem.** Let $f$ be differentiable on the interval $I$.
>
> 1. $f$ is increasing on $I$ if and only if $f' \geq 0$ on $I$.
> 2. $f$ is constant on $I$ if and only if $f' = 0$ on $I$.
> 3. If $f' \geq 0$ on $I$ and $f'$ vanishes only at finitely many points, then $f$ is strictly increasing on $I$.

The assumption "$I$ is an interval" is essential: the function equal to $0$ on $(-\infty, 0)$ and to $1$ on $(0, +\infty)$ has zero derivative without being constant on $\R^*$.

> **Theorem (limit of the derivative).** Let $f$ be continuous on $I$ and differentiable on $I \setminus \{a\}$. If $f'(x)$ tends to $\ell \in \R$ as $x \to a$, $x \neq a$, then $f$ is differentiable at $a$ and $f'(a) = \ell$. If $f'(x)$ tends to $+\infty$ or $-\infty$, then $f$ is not differentiable at $a$.

## Higher derivatives

For $n \in \N$, $f$ is of **class $\mathcal{C}^n$** on $I$ if it is $n$ times differentiable on $I$ and $f^{(n)}$ is continuous on $I$; it is of class $\mathcal{C}^\infty$ if it is of class $\mathcal{C}^n$ for every $n$.

Sums, products, quotients (with nonzero denominator), compositions and inverses (with nonzero derivative) of functions of class $\mathcal{C}^n$ are of class $\mathcal{C}^n$.

> **Leibniz formula.** If $f$ and $g$ are $n$ times differentiable on $I$, then so is $fg$, and
>
> $$
> (fg)^{(n)} = \sum_{k=0}^{n} \binom{n}{k} f^{(k)} g^{(n-k)}.
> $$

The derivatives of the standard functions: [derivatives and integrals table](/en/derivatives-and-integrals-table).

## Convexity

> **Definition.** The function $f$ is **convex** on $I$ if, for all $x, y \in I$ and every $\lambda \in [0, 1]$,
>
> $$
> f\big( \lambda x + (1 - \lambda) y \big) \leq \lambda f(x) + (1 - \lambda) f(y).
> $$

Geometrically, the graph of $f$ lies below each of its **chords**: between $x$ and $y$, it lies below the segment joining $(x, f(x))$ to $(y, f(y))$, and above the line through them outside $[x, y]$. The function $f$ is **concave** if $-f$ is convex.

> **Jensen's inequality.** If $f$ is convex on $I$, then for all $x_1, \dots, x_n \in I$ and all nonnegative real numbers $\lambda_1, \dots, \lambda_n$ with sum $1$:
>
> $$
> f\left( \sum_{i=1}^{n} \lambda_i x_i \right) \leq \sum_{i=1}^{n} \lambda_i f(x_i).
> $$

> **Proposition (increasing slopes).** The function $f$ is convex on $I$ if and only if, for every $a \in I$, the function $x \mapsto \dfrac{f(x) - f(a)}{x - a}$ is increasing on $I \setminus \{a\}$.

> **Theorem.**
>
> 1. If $f$ is differentiable on $I$: $f$ is convex on $I$ if and only if $f'$ is increasing on $I$. The graph of a differentiable convex function then lies above each of its tangents.
> 2. If $f$ is twice differentiable on $I$: $f$ is convex on $I$ if and only if $f'' \geq 0$ on $I$.

Example: $\ln$ is concave on $(0, +\infty)$, and Jensen's inequality gives the AM-GM inequality $\sqrt[n]{x_1 \cdots x_n} \leq \dfrac{x_1 + \dots + x_n}{n}$ for real numbers $x_i > 0$ (more in [classic inequalities](/en/classic-inequalities)).

## Complex-valued functions

For $f : I \to \C$, we say that $f$ is differentiable if $\operatorname{Re} f$ and $\operatorname{Im} f$ are, and $f' = (\operatorname{Re} f)' + i (\operatorname{Im} f)'$. The mean value inequality still holds for $f$ of class $\mathcal{C}^1$ on $I$: if $|f'| \leq k$ on $I$, then $|f(y) - f(x)| \leq k |y - x|$ for all $x, y \in I$.

**Rolle's theorem and the mean value theorem are false for complex-valued functions:** $t \mapsto e^{it}$ takes the same value at $0$ and at $2\pi$, and its derivative $t \mapsto i e^{it}$ never vanishes.

## Common mistakes

- Looking for extrema only among the points where $f'$ vanishes: the endpoints of the interval and the points where $f$ is not differentiable must also be checked.
- Deducing "$f$ strictly increasing" from "$f' \geq 0$": one needs, for instance, that $f'$ vanishes only at finitely many points.
- Applying the limit-of-the-derivative theorem without checking that $f$ is continuous at $a$.

See also: [Rolle's theorem and the mean value theorem: proofs](/en/mean-value-theorem-proof) and [Darboux's theorem for derivatives: two proofs](/en/darboux-theorem-derivatives-proof).

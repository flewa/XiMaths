---
title: Improper integrals
kind: sheet
french: integrales-generalisees
levels: Second year of university (L2, MP)
description: Summary on improper integrals: convergence at each endpoint, reference integrals, comparison tests, absolute convergence and change of variables.
updated: 2026-12-15
---

## Setting and notation

Throughout this sheet, $\K = \R$ or $\C$, $I$ is an interval, and the functions are **piecewise continuous** on $I$ (that is, on every closed bounded interval contained in $I$), with values in $\K$. We write $a < b$ for the endpoints of $I$, with $a \in \R \cup \{-\infty\}$ and $b \in \R \cup \{+\infty\}$.

## Convergent integrals

> **Definition.**
>
> 1. For $f$ piecewise continuous on $[a, b)$, the integral $\int_a^b f$ **converges** if $x \mapsto \int_a^x f$ has a finite limit as $x \to b^-$; this limit is written $\int_a^b f$. Similar definition on $(a, b]$.
> 2. On $(a, b)$, the integral $\int_a^b f$ converges if, for some $c \in (a, b)$, the integrals $\int_a^c f$ and $\int_c^b f$ both converge; we then set $\int_a^b f = \int_a^c f + \int_c^b f$, which does not depend on $c$.

The two endpoints are studied **separately**: $\int_{-A}^{A} t \, dt = 0$ for every $A > 0$, but $\int_{-\infty}^{+\infty} t \, dt$ diverges.

> **Proposition (reference integrals).**
>
> 1. $\int_1^{+\infty} \dfrac{dt}{t^\alpha}$ converges if and only if $\alpha > 1$.
> 2. $\int_0^1 \dfrac{dt}{t^\alpha}$ converges if and only if $\alpha < 1$.
> 3. For $\alpha \in \R$, $\int_0^{+\infty} e^{-\alpha t} \, dt$ converges if and only if $\alpha > 0$.
> 4. $\int_0^1 \ln t \, dt$ converges and equals $-1$.

## Nonnegative functions

> **Proposition.** If $f \geq 0$ on $[a, b)$, the integral $\int_a^b f$ converges if and only if $x \mapsto \int_a^x f$ is bounded above on $[a, b)$.

> **Theorem (comparison).** Let $f, g$ be nonnegative on $[a, b)$.
>
> 1. If $f \leq g$ on $[a, b)$ and $\int_a^b g$ converges, then $\int_a^b f$ converges.
> 2. If $f(x) = O\big( g(x) \big)$ as $x \to b$ and $\int_a^b g$ converges, then $\int_a^b f$ converges.
> 3. If $f(x) \sim g(x)$ as $x \to b$, the integrals $\int_a^b f$ and $\int_a^b g$ both converge or both diverge.

## Integrable functions

> **Definition.** The function $f$ is **integrable** on $I$ if the integral of $|f|$ over $I$ converges.

> **Proposition.** If $f$ is integrable on $I$, its integral over $I$ converges and $\left| \int_I f \right| \leq \int_I |f|$. If $|f| \leq g$ on $I$ with $g$ integrable on $I$, then $f$ is integrable on $I$.

The converse is false: the integral $\int_1^{+\infty} \frac{\sin t}{t} \, dt$ converges, but $t \mapsto \frac{\sin t}{t}$ is not integrable on $[1, +\infty)$.

> **Proposition (strict positivity).** If $f$ is **continuous**, nonnegative and integrable on $I$, and $\int_I f = 0$, then $f$ is zero on $I$.

## Computation

> **Integration by parts.** Let $u, v$ be $\mathcal{C}^1$ on $(a, b)$. If the product $uv$ has finite limits at $a$ and at $b$, then the integrals $\int_a^b u' v$ and $\int_a^b u v'$ both converge or both diverge, and if they converge:
>
> $$
> \int_a^b u'(t) v(t) \, dt = \big[ u v \big]_a^b - \int_a^b u(t) v'(t) \, dt, \qquad \text{where } \big[ u v \big]_a^b = \lim_{b^-} uv - \lim_{a^+} uv.
> $$

> **Change of variable.** Let $\varphi : (\alpha, \beta) \to (a, b)$ be a $\mathcal{C}^1$, **strictly increasing** bijection, and $f$ continuous on $(a, b)$. The integrals $\int_a^b f(x) \, dx$ and $\int_\alpha^\beta f\big( \varphi(t) \big) \varphi'(t) \, dt$ both converge or both diverge and, if they converge, are equal. If $\varphi$ is strictly decreasing, the same conclusion holds with $\int_\beta^\alpha$.

## Common mistakes

- Believing that $f(t) \to 0$ as $t \to +\infty$ if $\int_0^{+\infty} f$ converges: this is false, even for $f$ continuous and nonnegative (narrower and narrower "spikes").
- Computing $\lim_{A \to +\infty} \int_{-A}^{A} f$ instead of studying the two endpoints separately.
- Integrating by parts when one of the terms diverges: do it on a closed interval $[x, y]$, then take the limit.
- Using an asymptotic equivalent for a function whose sign is not constant.

See also: [p-series and harmonic series: convergence proof](/en/p-series-and-harmonic-series-proof) and [Gaussian integral: proof that ∫ e^(−x²) dx = √π](/en/gaussian-integral-proof).

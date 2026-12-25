---
title: Integration on a closed interval
kind: sheet
french: calcul-integral
levels: First year of university (L1, MPSI, PCSI)
description: First-year summary on integration: properties of the integral, Riemann sums, fundamental theorem of calculus, integration by parts and substitution.
updated: 2026-12-25
---

## Setting and notation

Throughout this sheet, $a < b$ are two real numbers and $I$ is an interval. A function $f : [a, b] \to \R$ is **piecewise continuous** if there is a subdivision $a = x_0 < x_1 < \dots < x_p = b$ such that, for every $i \in \{1, \dots, p\}$, the restriction of $f$ to $(x_{i-1}, x_i)$ is continuous and has finite limits at $x_{i-1}$ and at $x_i$.

Piecewise continuous functions on $[a, b]$ form a vector space and a ring. Their integral $\int_a^b f$ is defined (the French syllabus does not impose a construction; one uses the uniform continuity of continuous functions on a closed bounded interval, Heine's theorem, see [limits and continuity](/en/limits-and-continuity)) and is interpreted as a signed area. We set $\int_b^a f = -\int_a^b f$ and $\int_a^a f = 0$.

## Properties of the integral

> **Proposition.** Let $f, g$ be piecewise continuous on $[a, b]$ and $\lambda, \mu \in \R$.
>
> 1. **Linearity:** $\int_a^b (\lambda f + \mu g) = \lambda \int_a^b f + \mu \int_a^b g$.
> 2. **Chasles' relation:** for $c \in [a, b]$, $\int_a^b f = \int_a^c f + \int_c^b f$.
> 3. **Positivity and monotonicity:** if $f \geq 0$ on $[a, b]$, then $\int_a^b f \geq 0$; if $f \leq g$ on $[a, b]$, then $\int_a^b f \leq \int_a^b g$.
> 4. **Triangle inequality:** $\left| \int_a^b f \right| \leq \int_a^b |f|$.

These inequalities assume the bounds are **in increasing order** ($a < b$).

> **Theorem (strict positivity).** If $f$ is **continuous** on $[a, b]$, nonnegative, and $\int_a^b f = 0$, then $f$ is zero on $[a, b]$.

Continuity is necessary: the function that is zero except at one point, where it equals $1$, is nonnegative, piecewise continuous, with zero integral.

**Parity, periodicity, mean value.** For $f$ piecewise continuous on $[-a, a]$: if $f$ is even, $\int_{-a}^{a} f = 2 \int_0^a f$; if $f$ is odd, $\int_{-a}^{a} f = 0$. If $f$ is $T$-periodic, $\int_{c}^{c+T} f = \int_0^T f$ for every $c \in \R$. The **mean value** of $f$ on $[a, b]$ is $\dfrac{1}{b - a} \int_a^b f$.

> **Cauchy–Schwarz inequality.** For $f, g$ piecewise continuous on $[a, b]$:
>
> $$
> \left( \int_a^b f g \right)^2 \leq \left( \int_a^b f^2 \right) \left( \int_a^b g^2 \right).
> $$

> **Theorem (Riemann sums).** If $f$ is piecewise continuous on $[a, b]$, then
>
> $$
> \frac{b - a}{n} \sum_{k=0}^{n-1} f\left( a + k \, \frac{b - a}{n} \right) \xrightarrow[n \to +\infty]{} \int_a^b f,
> $$
>
> and likewise with the sum for $k$ from $1$ to $n$.

## Integral and antiderivatives

> **Fundamental theorem of calculus.** Let $f$ be **continuous** on the interval $I$ and $x_0 \in I$. The function $F : x \mapsto \int_{x_0}^{x} f(t) \, dt$ is of class $\mathcal{C}^1$ on $I$, and $F' = f$: it is the unique antiderivative of $f$ on $I$ that vanishes at $x_0$. For every antiderivative $G$ of $f$ on $I$ and all $\alpha, \beta \in I$:
>
> $$
> \int_\alpha^\beta f(t) \, dt = G(\beta) - G(\alpha).
> $$

In particular, every continuous function on an interval has antiderivatives, and two antiderivatives differ by a constant.

> **Integration by parts.** If $u$ and $v$ are of class $\mathcal{C}^1$ on $[a, b]$:
>
> $$
> \int_a^b u'(t) v(t) \, dt = \big[ u v \big]_a^b - \int_a^b u(t) v'(t) \, dt.
> $$

> **Substitution.** Let $\varphi : [\alpha, \beta] \to I$ be of class $\mathcal{C}^1$ and $f$ continuous on $I$. Then
>
> $$
> \int_{\varphi(\alpha)}^{\varphi(\beta)} f(x) \, dx = \int_\alpha^\beta f\big( \varphi(t) \big) \, \varphi'(t) \, dt.
> $$
>
> The function $\varphi$ need not be bijective.

## Taylor formulas

> **Taylor formula with integral remainder.** If $f$ is of class $\mathcal{C}^{n+1}$ on $I$ and $x_0, x \in I$:
>
> $$
> f(x) = \sum_{k=0}^{n} \frac{f^{(k)}(x_0)}{k!} (x - x_0)^k + \int_{x_0}^{x} \frac{(x - t)^n}{n!} f^{(n+1)}(t) \, dt.
> $$

> **Taylor–Lagrange inequality.** Under the same assumptions, if $|f^{(n+1)}| \leq M$ on the closed interval with endpoints $x_0$ and $x$, then
>
> $$
> \left| f(x) - \sum_{k=0}^{n} \frac{f^{(k)}(x_0)}{k!} (x - x_0)^k \right| \leq \frac{M \, |x - x_0|^{n+1}}{(n+1)!}.
> $$

## Complex-valued functions

For $f : [a, b] \to \C$ piecewise continuous, $\int_a^b f = \int_a^b \operatorname{Re} f + i \int_a^b \operatorname{Im} f$. Linearity, Chasles' relation, the fundamental theorem, integration by parts, substitution and the inequality $\left| \int_a^b f \right| \leq \int_a^b |f|$ still hold; monotonicity makes no sense.

## Standard antiderivatives

On every interval where the expression is defined, with $\alpha \in \R \setminus \{-1\}$ and $\lambda \in \C^*$:

$$
\int x^\alpha \, dx = \frac{x^{\alpha+1}}{\alpha + 1}, \qquad \int \frac{dx}{x} = \ln|x|, \qquad \int e^{\lambda x} \, dx = \frac{e^{\lambda x}}{\lambda},
$$

$$
\int \frac{dx}{1 + x^2} = \arctan x, \qquad \int \frac{dx}{\sqrt{1 - x^2}} = \arcsin x \ \text{ on } (-1, 1), \qquad \int \tan x \, dx = -\ln|\cos x|,
$$

$$
\int \frac{dx}{\cos^2 x} = \tan x, \qquad \int \cosh x \, dx = \sinh x, \qquad \int \sinh x \, dx = \cosh x.
$$

Each equality gives **one** antiderivative; the others differ from it by a constant, on each interval. The full table: [derivatives and integrals table](/en/derivatives-and-integrals-table).

**Methods.**

- $x \mapsto e^{ax} \cos(bx)$ and $x \mapsto e^{ax} \sin(bx)$ ($a, b$ real, $(a, b) \neq (0, 0)$): these are the real and imaginary parts of $x \mapsto e^{(a + ib)x}$, which has antiderivative $x \mapsto \dfrac{e^{(a + ib)x}}{a + ib}$.
- $x \mapsto \dfrac{1}{ax^2 + bx + c}$ with $a \neq 0$: if the quadratic has two distinct real roots $r_1, r_2$, decompose $\dfrac{1}{a(x - r_1)(x - r_2)} = \dfrac{1}{a(r_1 - r_2)} \left( \dfrac{1}{x - r_1} - \dfrac{1}{x - r_2} \right)$ to get logarithms; if it has a double root $r$, an antiderivative is $x \mapsto -\dfrac{1}{a(x - r)}$; if it has no real root, write it in canonical form $a \big( (x + \alpha)^2 + \beta^2 \big)$ with $\beta > 0$, and an antiderivative is $x \mapsto \dfrac{1}{a\beta} \arctan\left( \dfrac{x + \alpha}{\beta} \right)$.
- Recognize derivatives of compositions: $\dfrac{u'}{u}$ has antiderivative $\ln|u|$, $u' e^u$ has antiderivative $e^u$, $u' u^\alpha$ ($\alpha \neq -1$) has antiderivative $\dfrac{u^{\alpha + 1}}{\alpha + 1}$.

## Common mistakes

- Writing $\int_a^b f \leq \int_a^b g$ with $a > b$.
- Forgetting to change the bounds in a substitution.
- Writing $\int \frac{dx}{x} = \ln|x| + C$ on $\R^*$ with a single constant: $\R^*$ is not an interval, and the constant can differ on $(-\infty, 0)$ and on $(0, +\infty)$.

See also: [Riemann sums: proof of convergence and limits](/en/riemann-sums-convergence-proof).

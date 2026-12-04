---
title: Asymptotic analysis and Taylor expansions
kind: sheet
french: developpements-limites
levels: First year of university (L1, MPSI, PCSI)
description: First-year summary on asymptotic analysis: little-o, big-O and equivalents, growth rates, Taylor expansions, Taylor–Young formula, standard expansions at 0, applications to tangents, asymptotes and extrema, asymptotic expansions and Stirling's formula.
---

## Setting and notation

Throughout this sheet, $I$ is an interval, $a$ is a point of $I$ or an endpoint of $I$ (possibly $\pm\infty$), and $f, g, h : I \to \R$. A **neighborhood** of $a$ is an interval of the form $(a - \delta, a + \delta)$ with $\delta > 0$ if $a \in \R$, of the form $(A, +\infty)$ if $a = +\infty$, and $(-\infty, A)$ if $a = -\infty$.

The standard equivalents are collected in the [standard limits and asymptotic equivalents](/en/standard-limits-and-asymptotic-equivalents) sheet.

## Comparison relations

> **Definition.** Assume that $g$ does not vanish on $V \cap I \setminus \{a\}$ for some neighborhood $V$ of $a$.
>
> 1. $f$ is **negligible** compared with $g$ at $a$, written $f = o(g)$, if $\dfrac{f(x)}{g(x)} \to 0$ as $x \to a$, $x \neq a$.
> 2. $f$ is **dominated** by $g$ at $a$, written $f = O(g)$, if $\dfrac{f}{g}$ is bounded on $V' \cap I \setminus \{a\}$ for some neighborhood $V'$ of $a$.
> 3. $f$ is **equivalent** to $g$ at $a$, written $f \sim g$, if $\dfrac{f(x)}{g(x)} \to 1$ as $x \to a$, $x \neq a$.

The general definitions, with no assumption on the zeros of $g$, read $f = \varepsilon g$, $f = \beta g$, $f = (1 + \varepsilon) g$ near $a$, with $\varepsilon \to 0$ and $\beta$ bounded. The same notions exist for sequences, as $n \to +\infty$.

> **Proposition (properties of equivalence).**
>
> 1. $\sim$ is an equivalence relation; if $f \sim g$, then $f$ and $g$ have the same sign near $a$, and if $g$ has a limit at $a$, so does $f$, with the same value.
> 2. If $f_1 \sim g_1$ and $f_2 \sim g_2$, then $f_1 f_2 \sim g_1 g_2$ and, if the quotients are defined, $\dfrac{f_1}{f_2} \sim \dfrac{g_1}{g_2}$.
> 3. If $f \sim g$ and $f, g > 0$ near $a$, then $f^\alpha \sim g^\alpha$ for every fixed $\alpha \in \R$.
> 4. If $f \sim g$, with $f, g > 0$ near $a$, and $g$ tends to $\ell \in [0, +\infty] \setminus \{1\}$, then $\ln f \sim \ln g$.

**Equivalent by squeezing.** If $f \leq g \leq h$ near $a$ and $f \sim h$, then $g \sim f$.

**Equivalents cannot be added, and a function cannot be applied to an equivalent:** $x + 1 \sim x$ and $-x \sim -x$ at $+\infty$, but $(x + 1) + (-x) = 1$ is not equivalent to $0$; $x^2 + x \sim x^2$ at $+\infty$, but $\dfrac{e^{x^2 + x}}{e^{x^2}} = e^x \to +\infty$. Writing $f \sim 0$ only makes sense if $f$ is zero near $a$: do not write it.

> **Theorem (growth rates).** For all $\alpha, \beta > 0$:
>
> $$
> (\ln x)^\beta = o(x^\alpha) \ \text{and} \ x^\alpha = o(e^{\beta x}) \ \text{at } +\infty, \qquad |\ln x|^\beta = o\left( \frac{1}{x^\alpha} \right) \ \text{at } 0^+.
> $$
>
> For sequences: $n^\alpha = o(q^n)$ for every $q > 1$, $q^n = o(n!)$ for every $q \in \R$, and $n! = o(n^n)$.

## Taylor expansions

In this section, $a \in \R$ and $n \in \N$.

> **Definition.** The function $f$ has a **Taylor expansion of order $n$ at $a$** (a *développement limité*, in French) if there are real numbers $c_0, \dots, c_n$ such that, as $x \to a$,
>
> $$
> f(x) = \sum_{k=0}^{n} c_k (x - a)^k + o\big( (x - a)^n \big).
> $$
>
> These coefficients are then unique; $\sum_{k=0}^{n} c_k (x - a)^k$ is the **polynomial part** of the expansion.

If $f$ has an expansion of order $n$ at $0$ and is even (resp. odd), the coefficients of odd (resp. even) index of its polynomial part are zero.

> **Theorem (Taylor–Young).** If $f$ is of class $\mathcal{C}^n$ on $I$ and $a \in I$, then
>
> $$
> f(x) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!} (x - a)^k + o\big( (x - a)^n \big) \quad \text{as } x \to a.
> $$

> **Proposition (integration).** If $f$ is differentiable on $I$, $a \in I$, and $f'(x) = \sum_{k=0}^{n} c_k (x - a)^k + o\big( (x - a)^n \big)$, then
>
> $$
> f(x) = f(a) + \sum_{k=0}^{n} \frac{c_k}{k+1} (x - a)^{k+1} + o\big( (x - a)^{n+1} \big).
> $$

**A Taylor expansion cannot be differentiated without justification**: the existence of an expansion of order $n$ of $f$ at $a$ gives no expansion of $f'$. If $f$ is differentiable on $I$ and $f'$ has an expansion of order $n - 1$ at $a$ (this is the case if $f$ is of class $\mathcal{C}^n$ on $I$), then, by integration and uniqueness, the polynomial part of the expansion of $f'$ is the derivative of that of $f$.

Sums, products and compositions of expansions are computed by truncating at the right order; for a composition $g \circ f$, one needs $f(x) \to 0$ as $x \to 0$ to use the expansion of $g$ at $0$.

## Standard expansions at $0$

For every $n \in \N$, as $x \to 0$:

$$
e^x = \sum_{k=0}^{n} \frac{x^k}{k!} + o(x^n), \qquad \frac{1}{1 - x} = \sum_{k=0}^{n} x^k + o(x^n), \qquad \ln(1 + x) = \sum_{k=1}^{n} \frac{(-1)^{k-1}}{k} x^k + o(x^n),
$$

$$
\cos x = \sum_{k=0}^{n} \frac{(-1)^k x^{2k}}{(2k)!} + o(x^{2n+1}), \qquad \sin x = \sum_{k=0}^{n} \frac{(-1)^k x^{2k+1}}{(2k+1)!} + o(x^{2n+2}),
$$

$$
\cosh x = \sum_{k=0}^{n} \frac{x^{2k}}{(2k)!} + o(x^{2n+1}), \qquad \sinh x = \sum_{k=0}^{n} \frac{x^{2k+1}}{(2k+1)!} + o(x^{2n+2}),
$$

$$
\arctan x = \sum_{k=0}^{n} \frac{(-1)^k x^{2k+1}}{2k+1} + o(x^{2n+2}), \qquad \tan x = x + \frac{x^3}{3} + \frac{2x^5}{15} + o(x^6),
$$

and, for every $\alpha \in \R$,

$$
(1 + x)^\alpha = 1 + \sum_{k=1}^{n} \frac{\alpha (\alpha - 1) \cdots (\alpha - k + 1)}{k!} x^k + o(x^n).
$$

## Applications

- **Equivalent:** if $f(x) = c_p (x - a)^p + o\big( (x - a)^p \big)$ with $c_p \neq 0$, then $f(x) \sim c_p (x - a)^p$.
- **Position of a curve relative to its tangent:** if $f(x) = c_0 + c_1 (x - a) + c_p (x - a)^p + o\big( (x - a)^p \big)$ with $p \geq 2$ and $c_p \neq 0$, the sign of $c_p (x - a)^p$ gives the local position of the graph relative to the tangent at $a$.
- **Asymptote at $+\infty$:** set $x = \frac{1}{h}$ and look for $f(x) = \alpha x + \beta + \frac{\gamma}{x^p} + o\left( \frac{1}{x^p} \right)$ with $\gamma \neq 0$.
- **Local extremum:** let $f$ be of class $\mathcal{C}^2$ on $I$ and $a$ an interior point of $I$. If $f$ has a local minimum at $a$, then $f'(a) = 0$ and $f''(a) \geq 0$ (necessary condition). If $f'(a) = 0$ and $f''(a) > 0$, then $f$ has a strict local minimum at $a$ (sufficient condition). Likewise for a maximum, with the inequalities reversed.

## Asymptotic expansions

Sequences and functions are also expanded on a scale of smaller and smaller terms. Example: for $n \geq 1$, the equation $\tan x = x$ has a unique solution $x_n$ in $\left( n\pi - \frac{\pi}{2}, n\pi + \frac{\pi}{2} \right)$, and

$$
x_n = n\pi + \frac{\pi}{2} - \frac{1}{n\pi} + o\left( \frac{1}{n} \right).
$$

> **[Stirling's formula](/en/stirling-formula-proof).** As $n \to +\infty$,
>
> $$
> n! \sim \sqrt{2\pi n} \left( \frac{n}{e} \right)^n, \qquad \text{that is} \quad \ln(n!) = n \ln n - n + \frac{1}{2} \ln n + \ln \sqrt{2\pi} + o(1).
> $$

## Common mistakes

- Adding or composing equivalents.
- Truncating too early: in a product or a composition, each factor must be expanded to a high enough order for the neglected terms to really be $o$ of the target order.
- Forgetting that $o\big( (x - a)^n \big)$ denotes a function, not a number: $o(x^2) - o(x^2)$ is not zero, it is an $o(x^2)$.

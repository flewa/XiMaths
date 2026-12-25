---
title: Elementary functions
kind: sheet
french: fonctions-usuelles
levels: First year of university (L1, MPSI)
description: Summary on elementary functions: logarithm, exponential and powers, growth rates, arcsin, arccos, arctan and their derivatives, hyperbolic functions.
updated: 2026-12-15
---

## Setting and notation

Functions are defined on a subset of $\R$. A function $f$ is **bounded** if and only if $|f|$ is bounded above. The graph of $x \mapsto f(x + a)$ is obtained from that of $f$ by the translation of vector $(-a, 0)$; that of $x \mapsto f(x) + b$ by the translation of vector $(0, b)$. An even (resp. odd) function has a graph symmetric about the $y$-axis (resp. the origin): it is studied on $\R_+$.

## Logarithm, exponential, powers

The **natural logarithm** $\ln$ is the antiderivative of $x \mapsto \frac{1}{x}$ on $(0, +\infty)$ that vanishes at $1$. It is strictly increasing, $\ln(xy) = \ln x + \ln y$, and $\ln$ tends to $-\infty$ at $0$ and to $+\infty$ at $+\infty$. The **exponential** $\exp : \R \to (0, +\infty)$ is its inverse bijection: $\exp' = \exp$ and $e^{a + b} = e^a e^b$.

For $a > 0$ and $a \neq 1$, the logarithm to base $a$ is $\log_a x = \dfrac{\ln x}{\ln a}$; in particular $\log_{10}$ (common) and $\log_2$.

**Powers.** For $x > 0$ and $\alpha \in \R$, $x^\alpha = e^{\alpha \ln x}$. The function $x \mapsto x^\alpha$ is differentiable on $(0, +\infty)$, with derivative $x \mapsto \alpha x^{\alpha - 1}$; for $\alpha > 0$, it extends by continuity at $0$ with $0^\alpha = 0$. Only integer powers are also defined on $(-\infty, 0)$. For $x, y > 0$ and $\alpha, \beta \in \R$:

$$
(xy)^\alpha = x^\alpha y^\alpha, \qquad x^{\alpha + \beta} = x^\alpha x^\beta, \qquad (x^\alpha)^\beta = x^{\alpha\beta}.
$$

> **Theorem (growth rates).** For all $\alpha, \beta, \gamma > 0$:
>
> $$
> \frac{(\ln x)^\beta}{x^\alpha} \xrightarrow[x \to +\infty]{} 0, \qquad \frac{x^\alpha}{e^{\gamma x}} \xrightarrow[x \to +\infty]{} 0, \qquad x^\alpha |\ln x|^\beta \xrightarrow[x \to 0^+]{} 0.
> $$

> **Proposition (convexity inequalities).** For every $x \in \R$, $e^x \geq 1 + x$; for every $x > -1$, $\ln(1 + x) \leq x$. Both equalities hold only at $x = 0$.

## Inverse trigonometric functions

> **Definition.**
>
> 1. The restriction of $\sin$ to $\left[ -\frac{\pi}{2}, \frac{\pi}{2} \right]$ is a bijection onto $[-1, 1]$; its inverse is $\arcsin : [-1, 1] \to \left[ -\frac{\pi}{2}, \frac{\pi}{2} \right]$.
> 2. The restriction of $\cos$ to $[0, \pi]$ is a bijection onto $[-1, 1]$; its inverse is $\arccos : [-1, 1] \to [0, \pi]$.
> 3. The restriction of $\tan$ to $\left( -\frac{\pi}{2}, \frac{\pi}{2} \right)$ is a bijection onto $\R$; its inverse is $\arctan : \R \to \left( -\frac{\pi}{2}, \frac{\pi}{2} \right)$.

> **Proposition.** $\arcsin$ is odd and strictly increasing, $\arccos$ strictly decreasing, $\arctan$ odd and strictly increasing, with limits $\pm \frac{\pi}{2}$ at $\pm\infty$. They are differentiable, except $\arcsin$ and $\arccos$ at $\pm 1$ (vertical tangents):
>
> $$
> \arcsin' x = \frac{1}{\sqrt{1 - x^2}}, \qquad \arccos' x = -\frac{1}{\sqrt{1 - x^2}} \quad \text{on } (-1, 1), \qquad \arctan' x = \frac{1}{1 + x^2} \quad \text{on } \R.
> $$
>
> For every $x \in [-1, 1]$, $\arcsin x + \arccos x = \frac{\pi}{2}$.

These derivatives come from the formula for the derivative of an inverse function: for instance, for $x \in (-1, 1)$, $\arcsin' x = \dfrac{1}{\cos(\arcsin x)}$ and $\cos(\arcsin x) = \sqrt{1 - x^2}$ since this cosine is nonnegative.

## Hyperbolic functions

For $x \in \R$: $\cosh x = \dfrac{e^x + e^{-x}}{2}$, $\sinh x = \dfrac{e^x - e^{-x}}{2}$ and $\tanh x = \dfrac{\sinh x}{\cosh x}$.

> **Proposition.**
>
> 1. $\cosh$ is even, $\sinh$ and $\tanh$ are odd; $\cosh x \geq 1$ for every $x$.
> 2. $\cosh' = \sinh$, $\sinh' = \cosh$ and $\tanh' = 1 - \tanh^2 = \dfrac{1}{\cosh^2}$; $\sinh$ and $\tanh$ are strictly increasing, and $\tanh$ is a bijection from $\R$ onto $(-1, 1)$.
> 3. For every $x \in \R$: $\cosh^2 x - \sinh^2 x = 1$.

Inverse hyperbolic functions are not in the French first-year syllabus.

## Complex-valued functions

A function $f : I \to \C$ is differentiable if $\operatorname{Re} f$ and $\operatorname{Im} f$ are, and $f' = (\operatorname{Re} f)' + i (\operatorname{Im} f)'$. Sums, products and quotients are differentiated as in the real case. If $\varphi : I \to \C$ is differentiable, then so is $\exp \circ \varphi$ and

$$
\big( e^{\varphi} \big)' = \varphi' \, e^{\varphi} ; \qquad \text{in particular} \quad \frac{d}{dx} e^{\lambda x} = \lambda e^{\lambda x} \quad (\lambda \in \C).
$$

## Common mistakes

- Writing $\arcsin(\sin x) = x$ for every $x$: this only holds for $x \in \left[ -\frac{\pi}{2}, \frac{\pi}{2} \right]$; on the other hand $\sin(\arcsin x) = x$ for every $x \in [-1, 1]$.
- Writing $x^\alpha$ for $x < 0$ and non-integer $\alpha$.
- Believing that $\arccos$ is odd: $\arccos(-x) = \pi - \arccos x$.
- Writing $\cosh^2 - \sinh^2 = -1$ or confusing it with $\cos^2 + \sin^2 = 1$.

See also: [Table of derivatives and antiderivatives](/en/derivatives-and-integrals-table) and [Standard limits and asymptotic equivalents](/en/standard-limits-and-asymptotic-equivalents).

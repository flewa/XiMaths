---
title: Taylor's formula with integral remainder: proof
kind: proof
french: formule-de-taylor-reste-integral
levels: First year of university (L1, MPSI)
description: Proof of Taylor's formula with integral remainder by induction and integration by parts, the Taylor–Lagrange inequality and the exponential series.
updated: 2026-12-15
---

## Statement

> **Theorem (Taylor's formula with integral remainder).** Let $n \in \N$, $I$ an interval and $f : I \to \R$ of class $\mathcal{C}^{n+1}$. For all $a, b \in I$:
>
> $$
> f(b) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!} (b - a)^k + \int_a^b \frac{(b - t)^n}{n!} f^{(n+1)}(t) \, \mathrm{d}t.
> $$

> **Corollary (Taylor–Lagrange inequality).** If moreover $\left|f^{(n+1)}\right| \leq M$ on the interval with endpoints $a$ and $b$, then
>
> $$
> \left| f(b) - \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!} (b - a)^k \right| \leq \frac{M |b - a|^{n+1}}{(n + 1)!}.
> $$

## Idea

For $n = 0$, the formula is the fundamental theorem of calculus: $f(b) = f(a) + \int_a^b f'(t) \, \mathrm{d}t$. Going from order $n - 1$ to order $n$ is one integration by parts on the remainder, which extracts one more term of the Taylor polynomial.

## Proof

We argue by induction on $n$. Write $R_n = \displaystyle \int_a^b \frac{(b - t)^n}{n!} f^{(n+1)}(t) \, \mathrm{d}t$.

**Base case.** For $n = 0$ and $f$ of class $\mathcal{C}^1$, $f$ is an antiderivative of the continuous function $f'$, so $f(b) - f(a) = \int_a^b f'(t) \, \mathrm{d}t = R_0$.

**Inductive step.** Let $n \geq 1$ and $f$ of class $\mathcal{C}^{n+1}$; in particular $f$ is of class $\mathcal{C}^n$, and the induction hypothesis gives

$$
f(b) = \sum_{k=0}^{n-1} \frac{f^{(k)}(a)}{k!} (b - a)^k + \int_a^b \frac{(b - t)^{n-1}}{(n - 1)!} f^{(n)}(t) \, \mathrm{d}t.
$$

Integrate the remainder by parts, with $u(t) = -\dfrac{(b - t)^n}{n!}$, whose derivative is $\dfrac{(b - t)^{n-1}}{(n - 1)!}$, and $v = f^{(n)}$, of class $\mathcal{C}^1$:

$$
\int_a^b \frac{(b - t)^{n-1}}{(n - 1)!} f^{(n)}(t) \, \mathrm{d}t = \left[ -\frac{(b - t)^n}{n!} f^{(n)}(t) \right]_a^b + \int_a^b \frac{(b - t)^n}{n!} f^{(n+1)}(t) \, \mathrm{d}t = \frac{(b - a)^n}{n!} f^{(n)}(a) + R_n.
$$

Substituting gives the formula at order $n$.

**Taylor–Lagrange inequality.** Assume $a \leq b$, the other case being symmetric. For $t \in [a, b]$, $(b - t)^n \geq 0$, so

$$
\lvert R_n \rvert \leq \int_a^b \frac{(b - t)^n}{n!} M \, \mathrm{d}t = M \left[ -\frac{(b - t)^{n+1}}{(n + 1)!} \right]_a^b = \frac{M (b - a)^{n+1}}{(n + 1)!}.
$$

## Remarks

- **Application: the exponential series.** For $f = \exp$, $a = 0$ and $b = x$, we have $\left|f^{(n+1)}\right| \leq e^{|x|}$ between $0$ and $x$, so $\left| e^x - \sum_{k=0}^{n} \dfrac{x^k}{k!} \right| \leq \dfrac{e^{|x|} |x|^{n+1}}{(n + 1)!} \to 0$. Hence $e^x = \sum_{k=0}^{+\infty} \dfrac{x^k}{k!}$ for every real $x$; likewise for $\cos$ and $\sin$, with $M = 1$.
- **Taylor–Young** only gives $f(b) = \sum_{k \leq n} \dfrac{f^{(k)}(a)}{k!}(b - a)^k + o\big((b - a)^n\big)$ as $b \to a$: a local result, used for Taylor expansions. Taylor–Lagrange and the integral remainder are **global**: they bound the error for every $b$.
- The $\mathcal{C}^{n+1}$ hypothesis is needed to write the integral remainder; for the Taylor–Lagrange inequality, it is enough that $f$ be $n + 1$ times differentiable with $f^{(n+1)}$ bounded.
- The formula also holds for complex-valued or vector-valued functions, unlike the Lagrange form of the remainder with an intermediate point $c$.

See also: [Asymptotic analysis and Taylor expansions](/en/asymptotic-analysis-taylor-expansions) and [Rolle's theorem and the mean value theorem: proofs](/en/mean-value-theorem-proof).

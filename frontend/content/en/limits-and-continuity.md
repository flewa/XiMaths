---
title: Limits and continuity
kind: sheet
french: limites-continuite
levels: First year of university (L1, MPSI, PCSI)
description: First-year summary on limits and continuity of real functions: epsilon-delta definition, sequential characterization, monotone limit theorem, intermediate value theorem, extreme value theorem, inverse function on an interval, uniform continuity and Heine's theorem.
---

## Setting and notation

Throughout this sheet, $I$ is an interval, $f : I \to \R$, and $a$ is a point of $I$ or an endpoint of $I$ (possibly $\pm\infty$). We write $\overline{\R} = \R \cup \{ -\infty, +\infty \}$.

## Limit at a point

> **Definition.** Let $a \in \R$ be a point of $I$ or a real endpoint of $I$, and $\ell \in \R$. We say that $f$ **tends to $\ell$ at $a$** if
>
> $$
> \forall \varepsilon > 0, \ \exists \delta > 0, \ \forall x \in I, \ |x - a| \leq \delta \implies |f(x) - \ell| \leq \varepsilon.
> $$
>
> This real number $\ell$ is then unique. If $a \in I$ and $f$ has a limit $\ell$ at $a$, then $\ell = f(a)$.

If $f$ has a finite limit at $a$, it is bounded near $a$. Limits are compatible with linear combinations, products, quotients (with nonzero limit) and compositions, and with non-strict inequalities; there are also the squeeze theorem (finite limit), and the comparison theorems for a limit $+\infty$ (lower bound) or $-\infty$ (upper bound).

The other cases are written in the same way: for instance, $f$ tends to $\ell$ at $+\infty$ if $\forall \varepsilon > 0, \ \exists A \in \R, \ \forall x \in I, \ x \geq A \implies |f(x) - \ell| \leq \varepsilon$. The **right-hand limit** at $a$ is the limit at $a$ of the restriction of $f$ to $I \cap (a, +\infty)$.

> **Theorem (sequential characterization).** Let $\ell \in \overline{\R}$. The function $f$ tends to $\ell$ at $a$ if and only if, for every sequence $(x_n)$ of elements of $I$ that tends to $a$, the sequence $\big( f(x_n) \big)$ tends to $\ell$.

Typical use: to show that $f$ has no limit at $a$, exhibit two sequences $(x_n)$ and $(y_n)$ that tend to $a$ and such that $\big( f(x_n) \big)$ and $\big( f(y_n) \big)$ have different limits.

> **Theorem (monotone limit).** Let $a < b$ in $\overline{\R}$ and $f : (a, b) \to \R$ increasing. Then $f$ has a limit in $\overline{\R}$ at $b$, equal to $\sup_{(a, b)} f$; this limit is finite if and only if $f$ is bounded above. Likewise at $a$, with the infimum.

## Continuity

> **Definition.** The function $f$ is **continuous at $a \in I$** if $f(x) \to f(a)$ as $x \to a$. It is **continuous on $I$** if it is continuous at every point of $I$.

Sums, products, quotients (whose denominator does not vanish) and compositions of continuous functions are continuous.

**Continuous extension.** If $a \notin I$ is a real endpoint of $I$ and $f$ has a finite limit $\ell$ at $a$, the function defined on $I \cup \{a\}$ by $f$ on $I$ and $\ell$ at $a$ is continuous at $a$.

## The main theorems

> **Intermediate value theorem.** If $f$ is continuous on the interval $I$, then $f(I)$ is an interval. In particular, if $a, b \in I$ with $a < b$ and $f(a) f(b) \leq 0$, there is $c \in [a, b]$ with $f(c) = 0$.

> **Extreme value theorem.** Let $a < b$ be two real numbers. Every continuous function on the closed interval $[a, b]$ is bounded and attains its bounds: $f([a, b])$ is a closed bounded interval.

> **Proposition.** A continuous injective function on an interval is strictly monotone.

> **Inverse function theorem (continuous version).** If $f$ is continuous and strictly monotone on the interval $I$, then $J = f(I)$ is an interval, $f$ is a bijection from $I$ onto $J$, and its inverse $f^{-1} : J \to I$ is continuous and strictly monotone, in the same direction as $f$.

## Complex-valued functions

For $f : I \to \C$, the definitions of limit and continuity are written with the modulus: $f(x) \to \ell$ if $|f(x) - \ell| \to 0$. This holds if and only if $\operatorname{Re} f$ and $\operatorname{Im} f$ tend to $\operatorname{Re} \ell$ and $\operatorname{Im} \ell$; likewise for continuity.

## Uniform continuity

This notion is used to build the integral (see [integration on a closed interval](/en/integration-on-a-closed-interval)).

> **Definition.** The function $f$ is **uniformly continuous** on $I$ if
>
> $$
> \forall \varepsilon > 0, \ \exists \delta > 0, \ \forall x, y \in I, \ |x - y| \leq \delta \implies |f(x) - f(y)| \leq \varepsilon.
> $$
>
> It is **$k$-Lipschitz** ($k \in \R_+$) if $|f(x) - f(y)| \leq k |x - y|$ for all $x, y \in I$.

Lipschitz $\implies$ uniformly continuous $\implies$ continuous. The converses are false: $x \mapsto \sqrt{x}$ is uniformly continuous on $[0, 1]$ without being Lipschitz, $x \mapsto x^2$ is continuous on $\R$ without being uniformly continuous there.

> **Theorem (Heine).** Every continuous function on a closed bounded interval is uniformly continuous on it.

## Common mistakes

- Applying the intermediate value theorem on a union of intervals: $x \mapsto \frac{1}{x}$ is continuous on $\R^*$, takes the values $-1$ and $1$, and never vanishes.
- Applying the extreme value theorem outside a closed bounded interval: $x \mapsto \frac{1}{x}$ is continuous on $(0, 1]$ and unbounded there; $x \mapsto x$ is bounded on $(0, 1)$ and does not attain its bounds there.
- Forgetting that the inverse function is continuous only because $f$ is defined on an **interval**.

---
title: Dominated convergence and integrals depending on a parameter
kind: sheet
french: integrales-a-parametre
levels: Second year of university (L2, MP)
description: Summary on dominated convergence: term-by-term integration, continuity and differentiation under the integral sign, and the Gamma function.
updated: 2026-12-15
---

## Setting and notation

Throughout this sheet, $\K = \R$ or $\C$ and $I$ is an interval of $\R$. A function is **piecewise continuous on $I$** if it is so on every closed bounded interval contained in $I$, and **integrable on $I$** if the integral of its absolute value (or modulus) over $I$ converges.

## Dominated convergence

> **Dominated convergence theorem.** Let $(f_n)$ be a sequence of piecewise continuous functions from $I$ to $\K$. Assume:
>
> 1. $(f_n)$ converges pointwise on $I$ to a function $f$ that is piecewise continuous on $I$;
> 2. **(domination)** there is $\varphi : I \to \R_+$, piecewise continuous and integrable on $I$, such that $|f_n(t)| \leq \varphi(t)$ for every $n \in \N$ and every $t \in I$.
>
> Then the $f_n$ and $f$ are integrable on $I$, and
>
> $$
> \int_I f_n \xrightarrow[n \to +\infty]{} \int_I f.
> $$

The function $\varphi$ depends only on $t$: you need a bound on $|f_n(t)|$ that holds **for all $n$ at once**.

> **Term-by-term integration theorem.** Let $(f_n)$ be a sequence of functions that are piecewise continuous and integrable on $I$. Assume that $\sum f_n$ converges pointwise on $I$ to a function $S$ that is piecewise continuous on $I$, and that the numerical series $\sum \int_I |f_n|$ converges. Then $S$ is integrable on $I$ and
>
> $$
> \int_I \sum_{n=0}^{+\infty} f_n = \sum_{n=0}^{+\infty} \int_I f_n.
> $$

If $\sum \int_I |f_n|$ diverges, dominated convergence can often be applied to the sequence of partial sums.

## Continuity of an integral depending on a parameter

Let $A$ be a subset of $\R$ (often an interval), $f : A \times I \to \K$, and $g(x) = \int_I f(x, t) \, dt$ when this integral converges.

> **Theorem (continuity).** Assume:
>
> 1. for every $t \in I$, the function $x \mapsto f(x, t)$ is continuous on $A$;
> 2. for every $x \in A$, the function $t \mapsto f(x, t)$ is piecewise continuous on $I$;
> 3. **(domination)** there is $\varphi : I \to \R_+$, piecewise continuous and integrable on $I$, such that $|f(x, t)| \leq \varphi(t)$ for every $(x, t) \in A \times I$.
>
> Then $g$ is defined and continuous on $A$.

If $A$ is an interval, it is enough for the domination to hold on every closed bounded interval $[c, d] \subset A$, with a function $\varphi_{[c, d]}$ that may depend on the interval: this is **local domination**.

## Differentiation under the integral sign

In this section, $J$ is an interval of $\R$ and $f : J \times I \to \K$.

> **Theorem (Leibniz rule).** Assume:
>
> 1. for every $x \in J$, the function $t \mapsto f(x, t)$ is piecewise continuous and integrable on $I$;
> 2. the partial derivative $\dfrac{\partial f}{\partial x}$ exists on $J \times I$; for every $x \in J$, $t \mapsto \dfrac{\partial f}{\partial x}(x, t)$ is piecewise continuous on $I$; for every $t \in I$, $x \mapsto \dfrac{\partial f}{\partial x}(x, t)$ is continuous on $J$;
> 3. **(domination)** there is $\varphi : I \to \R_+$, piecewise continuous and integrable on $I$, such that $\left| \dfrac{\partial f}{\partial x}(x, t) \right| \leq \varphi(t)$ for every $(x, t) \in J \times I$.
>
> Then $g : x \mapsto \int_I f(x, t) \, dt$ is $\mathcal{C}^1$ on $J$ and, for every $x \in J$,
>
> $$
> g'(x) = \int_I \frac{\partial f}{\partial x}(x, t) \, dt.
> $$

Local domination (on every closed bounded subinterval of $J$) is again enough.

**Class $\mathcal{C}^k$** ($k \geq 1$). Assume that, for every $j \in \{0, \dots, k\}$, the partial derivative $\frac{\partial^j f}{\partial x^j}$ exists on $J \times I$, is continuous in $x$ and piecewise continuous in $t$; that $t \mapsto \frac{\partial^j f}{\partial x^j}(x, t)$ is integrable on $I$ for every $x \in J$ and every $j \in \{0, \dots, k-1\}$; and that $\frac{\partial^k f}{\partial x^k}$ satisfies the domination hypothesis, possibly local. Then $g$ is $\mathcal{C}^k$ on $J$ and $g^{(j)}(x) = \int_I \frac{\partial^j f}{\partial x^j}(x, t) \, dt$ for $j \in \{0, \dots, k\}$.

## Example: the Gamma function

For $x > 0$, the integral $\Gamma(x) = \int_0^{+\infty} t^{x-1} e^{-t} \, dt$ converges. The function $\Gamma$ is $\mathcal{C}^\infty$ on $(0, +\infty)$ (domination on each closed interval $[c, d] \subset (0, +\infty)$), and

$$
\Gamma(x + 1) = x \, \Gamma(x) \quad \text{for every } x > 0, \qquad \Gamma(n + 1) = n! \quad \text{for every } n \in \N.
$$

## Common mistakes

- Bounding $|f(x, t)|$ by a function that still depends on $x$: that is not a domination.
- Dominating $f$ instead of $\frac{\partial f}{\partial x}$ when differentiating.
- Looking for a domination on all of $J$ when it only exists on closed bounded subintervals: local domination is enough, and it is often the only one possible (for instance for $\Gamma$ near $0$).

See also: [Gaussian integral: proof that ∫ e^(−x²) dx = √π](/en/gaussian-integral-proof) and [Lebesgue integral and convergence theorems](/en/lebesgue-integral-convergence-theorems).

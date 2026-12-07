---
title: p-series and harmonic series: proof of convergence and divergence
kind: proof
french: series-de-riemann
levels: First and second year of university (L1, L2, MPSI, MP)
description: Proof that the p-series sum of 1/n^p converges if and only if p > 1, by comparison with an integral, with the divergence of the harmonic series, the equivalent H(n) ~ ln n and the Euler–Mascheroni constant.
---

## Statement

> **Theorem.** Let $\alpha \in \R$. The series $\displaystyle \sum_{n \geq 1} \frac{1}{n^\alpha}$ (a $p$-series, or Riemann series) converges if and only if $\alpha > 1$.
>
> In particular, the **harmonic series** $\sum \frac{1}{n}$ diverges, and its partial sums $H_n = \sum_{k=1}^{n} \frac{1}{k}$ satisfy $H_n \sim \ln n$.

## Idea

For $\alpha > 0$, the function $t \mapsto \frac{1}{t^\alpha}$ is decreasing: each term $\frac{1}{k^\alpha}$ is bracketed by the integral of this function over $[k, k+1]$ and over $[k-1, k]$. The partial sums are thus compared with integrals we can compute: this is the **integral test**.

## Proof

**Case $\alpha \leq 0$.** The general term $\frac{1}{n^\alpha} = n^{-\alpha}$ equals $1$ or tends to $+\infty$: it does not tend to $0$, and the series diverges.

**Bracketing, for $\alpha > 0$.** The function $f : t \mapsto t^{-\alpha}$ is decreasing on $(0, +\infty)$. For $k \geq 1$ and $t \in [k, k+1]$, $f(k+1) \leq f(t) \leq f(k)$; integrating over $[k, k+1]$:

$$
\frac{1}{(k+1)^\alpha} \leq \int_k^{k+1} \frac{dt}{t^\alpha} \leq \frac{1}{k^\alpha}.
$$

Sum the second inequality for $k$ from $1$ to $n$, and the first for $k$ from $1$ to $n - 1$. With $S_n = \sum_{k=1}^{n} \frac{1}{k^\alpha}$:

$$
\int_1^{n+1} \frac{dt}{t^\alpha} \leq S_n \leq 1 + \int_1^{n} \frac{dt}{t^\alpha}. \qquad (1)
$$

**Case $0 < \alpha \leq 1$.** If $\alpha = 1$, the lower bound is $\ln(n+1)$; if $\alpha < 1$, it is $\frac{(n+1)^{1-\alpha} - 1}{1 - \alpha}$. In both cases it tends to $+\infty$, so $S_n \to +\infty$: the series diverges.

**Case $\alpha > 1$.** The upper bound is $1 + \frac{1 - n^{1-\alpha}}{\alpha - 1} \leq 1 + \frac{1}{\alpha - 1}$. The sequence $(S_n)$ is increasing (the terms are positive) and bounded above, so it converges: the series converges.

**Equivalent of $H_n$.** For $\alpha = 1$, the bracketing $(1)$ reads $\ln(n+1) \leq H_n \leq 1 + \ln n$. Dividing by $\ln n$ for $n \geq 2$, both bounds tend to $1$, since $\ln(n+1) = \ln n + \ln\left( 1 + \frac{1}{n} \right)$. Hence $H_n \sim \ln n$.

## Remarks

- **Without integrals.** The divergence of the harmonic series can also be seen by grouping terms: $H_{2n} - H_n = \sum_{k=n+1}^{2n} \frac{1}{k} \geq n \times \frac{1}{2n} = \frac{1}{2}$. If $(H_n)$ converged to $H$, we would have $H_{2n} - H_n \to H - H = 0$, which is impossible.
- **Euler–Mascheroni constant.** The sequence $a_n = H_n - \ln n$ is decreasing, since $a_{n+1} - a_n = \frac{1}{n+1} - \ln\left( 1 + \frac{1}{n} \right) \leq 0$ (using $\ln(1 + x) \geq \frac{x}{1 + x}$ for $x > -1$), and positive by $(1)$. So it converges to a real number $\gamma \approx 0.5772$, and $H_n = \ln n + \gamma + o(1)$.
- **Remainder.** For $\alpha > 1$, the same bracketing applied to the remainders gives $\sum_{k=n+1}^{+\infty} \frac{1}{k^\alpha} \sim \frac{1}{(\alpha - 1) n^{\alpha - 1}}$.
- **Use.** $p$-series are the standard yardstick: a positive series is compared with $\sum \frac{1}{n^\alpha}$ through an equivalent or a bound. For instance, $\sum \frac{1}{n^2 + n}$ converges and $\sum \frac{1}{\sqrt{n}}$ diverges. The exact value of $\sum \frac{1}{n^2}$ is the [Basel problem](/en/basel-problem-proof).

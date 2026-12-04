---
title: Weierstrass approximation theorem: proof with Bernstein polynomials
kind: proof
french: theoreme-de-weierstrass
levels: Second year of university (L2, MP)
description: Bernstein's proof of the Weierstrass approximation theorem: every continuous function on a closed interval is a uniform limit of explicit polynomials, via a binomial variance estimate.
---

## Statement

> **Theorem (Weierstrass).** Every continuous function on a closed interval $[a, b]$, with values in $\K$, is the uniform limit on $[a, b]$ of a sequence of polynomial functions with coefficients in $\K$.

In the French MP syllabus, the statement is required but not its proof. Here is Bernstein's proof, which gives explicit polynomials.

## Idea

On $[0, 1]$, approximate $f$ by the **Bernstein polynomial**

$$
B_n(f)(x) = \sum_{k=0}^{n} f\left( \frac{k}{n} \right) \binom{n}{k} x^k (1 - x)^{n-k},
$$

which is the expectation of $f(S_n / n)$ when $S_n$ has the binomial distribution $\mathcal{B}(n, x)$. Since $S_n / n$ concentrates around $x$ (its variance is $\frac{x(1-x)}{n}$), this expectation is close to $f(x)$.

## Proof

**Reduction to $[0, 1]$.** If $f$ is continuous on $[a, b]$, the function $g : t \mapsto f\big( a + t(b - a) \big)$ is continuous on $[0, 1]$. If polynomials $Q_n$ converge uniformly to $g$ on $[0, 1]$, the functions $x \mapsto Q_n\left( \frac{x - a}{b - a} \right)$ are polynomial and converge uniformly to $f$ on $[a, b]$. We therefore assume $[a, b] = [0, 1]$.

**Step 1: three identities.** Let $p_{n,k}(x) = \binom{n}{k} x^k (1 - x)^{n-k}$. For $x \in [0, 1]$:

$$
\sum_{k=0}^{n} p_{n,k}(x) = 1, \qquad \sum_{k=0}^{n} k \, p_{n,k}(x) = nx, \qquad \sum_{k=0}^{n} (k - nx)^2 p_{n,k}(x) = n x (1 - x).
$$

The first one is the [binomial theorem](/en/binomial-theorem-proof) for $\big( x + (1 - x) \big)^n$. The other two say that a random variable $S_n$ with distribution $\mathcal{B}(n, x)$ has expectation $nx$ and variance $nx(1 - x)$. They can also be checked without probability, using $k \binom{n}{k} = n \binom{n-1}{k-1}$ and $k(k-1) \binom{n}{k} = n(n-1) \binom{n-2}{k-2}$, which give $\sum k \, p_{n,k}(x) = nx$ and $\sum k(k-1) p_{n,k}(x) = n(n-1)x^2$. Hence $\sum (k - nx)^2 p_{n,k}(x) = n(n-1)x^2 + nx - 2nx \cdot nx + n^2 x^2 = nx(1 - x)$.

**Step 2: the estimate.** Let $\varepsilon > 0$. The function $f$ is continuous on the closed interval $[0, 1]$, so it is bounded by some real $M$ and uniformly continuous ([Heine's theorem](/en/extreme-value-theorem-and-heine-theorem-proof)): there is $\delta > 0$ such that $|s - t| \leq \delta$ implies $|f(s) - f(t)| \leq \varepsilon$. For $x \in [0, 1]$, the first identity gives

$$
\lvert B_n(f)(x) - f(x) \rvert = \left| \sum_{k=0}^{n} \left( f\left( \tfrac{k}{n} \right) - f(x) \right) p_{n,k}(x) \right| \leq \sum_{k=0}^{n} \left| f\left( \tfrac{k}{n} \right) - f(x) \right| p_{n,k}(x).
$$

Split the sum in two:

- for the $k$ with $\left| \frac{k}{n} - x \right| \leq \delta$, each term is at most $\varepsilon \, p_{n,k}(x)$, and their sum is at most $\varepsilon$;
- for the others, $\left| f\left( \frac{k}{n} \right) - f(x) \right| \leq 2M$ and $1 < \dfrac{(k - nx)^2}{n^2 \delta^2}$, so, by the third identity, their sum is at most

$$
2M \sum_{k=0}^{n} \frac{(k - nx)^2}{n^2 \delta^2} \, p_{n,k}(x) = \frac{2M \, x(1 - x)}{n \delta^2} \leq \frac{M}{2 n \delta^2}.
$$

Hence $\sup_{x \in [0, 1]} |B_n(f)(x) - f(x)| \leq \varepsilon + \dfrac{M}{2n\delta^2}$, which is less than $2\varepsilon$ as soon as $n \geq \dfrac{M}{2\varepsilon\delta^2}$. The polynomials $B_n(f)$ therefore converge uniformly to $f$ on $[0, 1]$.

## Remarks

- The key point is **uniform** continuity: $\delta$ does not depend on $x$, so neither does the bound.
- **On an unbounded interval, this is false:** a uniform limit of polynomials on $\R$ is a polynomial (the difference of two polynomials that is bounded on $\R$ is constant), so $\exp$, for example, is not a uniform limit of polynomials on $\R$.
- A classic consequence: if $f$ is continuous on $[0, 1]$ and $\int_0^1 f(t) t^n \, dt = 0$ for every $n \in \N$, then $f = 0$. Approximate $\overline{f}$ by polynomials $P_k$; then $\int_0^1 |f|^2 = \lim \int_0^1 f \, P_k = 0$.

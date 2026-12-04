---
title: Abel's theorem on the radial limit of a power series: proof
kind: proof
french: theoreme-d-abel-radial
levels: Second year of university (L2, MP)
description: Proof of Abel's theorem: if a power series converges at the endpoint of its interval of convergence, its sum tends to the value of the series there. Applications to ln 2 and π/4.
---

## Statement

> **Theorem (Abel, radial limit).** Let $\sum a_n x^n$ be a power series with radius of convergence $R \in (0, +\infty)$ and sum $f$ on $(-R, R)$. If the numerical series $\sum a_n R^n$ converges, then
>
> $$
> f(x) = \sum_{n=0}^{+\infty} a_n x^n \xrightarrow[x \to R^-]{} \sum_{n=0}^{+\infty} a_n R^n.
> $$

In the French MP syllabus, the statement is required but not its proof.

## Idea

Write $a_n$ as the difference of two consecutive tails of the series $\sum a_n R^n$ (Abel summation, the discrete analogue of integration by parts). The sum $f(x)$ is then expressed with these tails, which tend to $0$, multiplied by the small factor $1 - x$.

## Proof

**Reduction to $R = 1$.** With $b_n = a_n R^n$, the series $\sum b_n y^n$ has radius $1$, $\sum b_n$ converges, and $f(x) = \sum b_n \left( \frac{x}{R} \right)^n$. We therefore assume $R = 1$ and $\sum a_n$ convergent, with sum $S$.

**Abel summation.** For $n \geq 0$, let $r_n = \sum_{k=n+1}^{+\infty} a_k$ be the tail of order $n$, and set $r_{-1} = S$. Then $a_n = r_{n-1} - r_n$ for every $n \geq 0$, and $r_n \to 0$. For $x \in [0, 1)$ and $N \in \N$:

$$
\sum_{n=0}^{N} a_n x^n = \sum_{n=0}^{N} r_{n-1} x^n - \sum_{n=0}^{N} r_n x^n = S + \sum_{n=0}^{N-1} r_n x^{n+1} - \sum_{n=0}^{N} r_n x^n = S - (1 - x) \sum_{n=0}^{N-1} r_n x^n - r_N x^N,
$$

by shifting the index in the first sum. The sequence $(r_n)$ is bounded and $x \in [0, 1)$, so $\sum r_n x^n$ converges and $r_N x^N \to 0$. Letting $N \to +\infty$:

$$
f(x) - S = -(1 - x) \sum_{n=0}^{+\infty} r_n x^n.
$$

**Estimate.** Let $\varepsilon > 0$, and $N$ such that $|r_n| \leq \varepsilon$ for every $n \geq N$. For $x \in [0, 1)$:

$$
\lvert f(x) - S \rvert \leq (1 - x) \sum_{n=0}^{N-1} |r_n| + (1 - x) \sum_{n=N}^{+\infty} \varepsilon \, x^n \leq (1 - x) \sum_{n=0}^{N-1} |r_n| + \varepsilon,
$$

since $(1 - x) \sum_{n \geq N} x^n = x^N \leq 1$. The first term is $1 - x$ times a constant: it is less than $\varepsilon$ for $x$ close enough to $1$. Then $|f(x) - S| \leq 2\varepsilon$. Hence $f(x) \to S$ as $x \to 1^-$.

## Remarks

- **Applications.** The series $\sum \frac{(-1)^{n+1}}{n}$ converges (alternating series test), and $\ln(1 + x) = \sum_{n \geq 1} \frac{(-1)^{n+1}}{n} x^n$ on $(-1, 1)$; by the theorem, $\sum_{n=1}^{+\infty} \frac{(-1)^{n+1}}{n} = \ln 2$. Likewise, $\arctan x = \sum_{n \geq 0} \frac{(-1)^n}{2n+1} x^{2n+1}$ gives $\sum_{n=0}^{+\infty} \frac{(-1)^n}{2n+1} = \frac{\pi}{4}$.
- **The converse is false.** For $a_n = (-1)^n$, $f(x) = \frac{1}{1 + x} \to \frac{1}{2}$ as $x \to 1^-$, while $\sum (-1)^n$ diverges. An additional hypothesis is needed, for instance $a_n = o\left( \frac{1}{n} \right)$ (Tauber's theorem).
- For the radius of convergence itself, see [Abel's lemma](/en/abel-lemma-radius-of-convergence).

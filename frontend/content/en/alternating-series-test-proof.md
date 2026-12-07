---
title: Alternating series test (Leibniz criterion): proof and error bound
kind: proof
french: critere-des-series-alternees
levels: First and second year of university (L1, L2, MP)
description: Proof of the alternating series test with adjacent sequences, with the bound on the remainder, the alternating harmonic series and a counterexample showing that the decreasing assumption is needed.
---

## Statement

> **Theorem (alternating series test, or Leibniz criterion).** Let $(a_n)_{n \geq 0}$ be a real sequence that is **decreasing** with **limit zero**. Then the series $\sum (-1)^n a_n$ converges. Moreover, writing $S$ for its sum and $R_n = \sum_{k=n+1}^{+\infty} (-1)^k a_k$ for its remainder of order $n$:
>
> 1. $S$ lies between any two consecutive partial sums;
> 2. $R_n$ has the sign of its first term $(-1)^{n+1} a_{n+1}$, and $|R_n| \leq a_{n+1}$.

A decreasing sequence with limit zero is nonnegative: the terms $(-1)^n a_n$ do alternate in sign.

## Idea

The partial sums go back and forth by shorter and shorter steps. Those of even index go down, those of odd index go up, and the gap between two consecutive sums tends to $0$: they are two adjacent sequences, which bracket the sum.

## Proof

Let $S_n = \sum_{k=0}^{n} (-1)^k a_k$.

**Two adjacent sequences.** For every $n \in \N$:

$$
S_{2n+2} - S_{2n} = a_{2n+2} - a_{2n+1} \leq 0, \qquad S_{2n+3} - S_{2n+1} = a_{2n+2} - a_{2n+3} \geq 0,
$$

since $(a_n)$ is decreasing. So $(S_{2n})$ is decreasing and $(S_{2n+1})$ increasing. Finally $S_{2n+1} - S_{2n} = -a_{2n+1} \to 0$. The two sequences are adjacent: they converge to the same limit $S$, with

$$
S_{2n+1} \leq S \leq S_{2n} \quad \text{for every } n \in \N. \qquad (1)
$$

Since the subsequences $(S_{2n})$ and $(S_{2n+1})$ have the same limit, the sequence $(S_n)$ converges to $S$: the series converges and its sum is $S$.

**Bound on the remainder.** We have $R_n = S - S_n$. If $n$ is even, $(1)$ gives $S_{n+1} \leq S \leq S_n$, so $-a_{n+1} = S_{n+1} - S_n \leq R_n \leq 0$. If $n$ is odd, $(1)$ gives $S_n \leq S \leq S_{n+1}$, so $0 \leq R_n \leq S_{n+1} - S_n = a_{n+1}$. In both cases, $R_n$ has the sign of $(-1)^{n+1}$ and $|R_n| \leq a_{n+1}$.

## Remarks

- **Example.** The alternating harmonic series $\sum_{n \geq 1} \frac{(-1)^{n-1}}{n}$ converges, while $\sum \frac{1}{n}$ diverges (see [p-series](/en/p-series-and-harmonic-series-proof)). Its sum is $\ln 2$, and the bound on the remainder says that $\sum_{k=1}^{n} \frac{(-1)^{k-1}}{k}$ approximates $\ln 2$ to within $\frac{1}{n+1}$.
- **The decreasing assumption is needed.** For $n \geq 2$, $u_n = \dfrac{(-1)^n}{\sqrt{n} + (-1)^n}$ alternates in sign and tends to $0$, but $|u_n|$ is not decreasing. An expansion gives $u_n = \dfrac{(-1)^n}{\sqrt{n}} - \dfrac{1}{n} + O\left( \dfrac{1}{n^{3/2}} \right)$: as the sum of a convergent series, a divergent series and an absolutely convergent series, $\sum u_n$ diverges.
- **Use.** The test often proves a convergence that is not absolute, as for $\sum \frac{(-1)^n}{\sqrt{n}}$ or $\sum \frac{(-1)^n}{\ln n}$. It is enough that $(a_n)$ be decreasing **from some index on**.

---
title: Summation of asymptotic relations for series: proof
kind: proof
french: sommation-des-relations-de-comparaison
levels: Second year of university (L2, MP)
description: Proof of the summation theorem for o, O and equivalents between series: tails when they converge, partial sums when they diverge, and Cesàro.
updated: 2026-12-15
---

## Statement

> **Theorem.** Let $(u_n)$ be a complex sequence and $(v_n)$ a sequence of **nonnegative real numbers** such that $u_n = o(v_n)$.
>
> 1. **Convergent case.** If $\sum v_n$ converges, then $\sum u_n$ converges absolutely and the tails satisfy
>
> $$
> \sum_{k=n+1}^{+\infty} u_k = o\left( \sum_{k=n+1}^{+\infty} v_k \right).
> $$
>
> 2. **Divergent case.** If $\sum v_n$ diverges, then the partial sums satisfy
>
> $$
> \sum_{k=0}^{n} u_k = o\left( \sum_{k=0}^{n} v_k \right).
> $$
>
> The same statements hold with $O$ instead of $o$, and with $\sim$ (for nonnegative real $u_n$): if $u_n \sim v_n$, the two series have the same nature, and the tails (convergent case) or the partial sums (divergent case) are equivalent.

## Idea

From some index $N$ on, $|u_k| \leq \varepsilon v_k$. In the convergent case, sum this inequality over a tail. In the divergent case, the terms of index less than $N$ form a constant, which the sum $\sum v_k$, tending to $+\infty$, eventually overwhelms.

## Proof

Let $\varepsilon > 0$. Since $u_n = o(v_n)$, there is $N \in \N$ such that $|u_k| \leq \varepsilon v_k$ for every $k \geq N$.

**Convergent case.** The series $\sum v_k$ converges, so $\sum |u_k|$ converges by comparison of series with nonnegative terms: $\sum u_k$ converges absolutely. For $n \geq N$, summing the inequality from $k = n + 1$ to $+\infty$:

$$
\left| \sum_{k=n+1}^{+\infty} u_k \right| \leq \sum_{k=n+1}^{+\infty} |u_k| \leq \varepsilon \sum_{k=n+1}^{+\infty} v_k.
$$

This is the definition of the tails being negligible.

**Divergent case.** Let $V_n = \sum_{k=0}^{n} v_k$; since $v_k \geq 0$ and $\sum v_k$ diverges, $V_n \to +\infty$. For $n \geq N$:

$$
\left| \sum_{k=0}^{n} u_k \right| \leq \underbrace{\left| \sum_{k=0}^{N-1} u_k \right|}_{= C} + \sum_{k=N}^{n} \varepsilon \, v_k \leq C + \varepsilon V_n.
$$

The constant $C$ does not depend on $n$; since $V_n \to +\infty$, there is $N' \geq N$ such that $C \leq \varepsilon V_n$ for $n \geq N'$. Then $\left| \sum_{k=0}^{n} u_k \right| \leq 2\varepsilon V_n$ for $n \geq N'$.

**Equivalents.** If $u_n \sim v_n$, then $u_n - v_n = o(v_n)$. The two series have the same nature (comparison of series with nonnegative terms, since $u_n$ and $v_n$ are nonnegative from some index on). In the convergent case, $\sum_{k>n} u_k - \sum_{k>n} v_k = \sum_{k>n} (u_k - v_k) = o\left( \sum_{k>n} v_k \right)$: the tails are equivalent. Likewise for the partial sums in the divergent case. The $O$ version is proved like the $o$ version, replacing $\varepsilon$ by a fixed constant.

## Remarks

- **Cesàro's theorem.** If $u_n \to \ell \in \C$, then $\frac{1}{n} \sum_{k=1}^{n} u_k \to \ell$. Indeed $u_n - \ell = o(1)$, and $\sum 1$ diverges: $\sum_{k=1}^{n} (u_k - \ell) = o(n)$.
- **Example.** $\frac{1}{k} \sim \ln(k + 1) - \ln k$, the general term of a divergent series with nonnegative terms whose partial sums are $\ln(n + 1)$. Hence $\sum_{k=1}^{n} \frac{1}{k} \sim \ln(n + 1) \sim \ln n$.
- **The sign of $v_n$ matters.** For $u_n = \frac{(-1)^n}{\sqrt{n}} + \frac{1}{n}$ and $v_n = \frac{(-1)^n}{\sqrt{n}}$, we have $u_n \sim v_n$, but $\sum v_n$ converges while $\sum u_n$ diverges.

See also: [Cesàro lemma (Cesàro mean): proof](/en/cesaro-lemma-proof) and [Infinite series and summable families](/en/infinite-series-and-summable-families).

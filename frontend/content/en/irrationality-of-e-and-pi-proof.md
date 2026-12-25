---
title: e and π are irrational: proofs
kind: proof
french: irrationalite-de-e-et-de-pi
levels: Second year of university (L2, MP)
description: Proof that e is irrational using its series, and Niven's 1947 proof that π is irrational, each producing an integer strictly between 0 and 1.
updated: 2026-12-15
---

## Statement

> **Theorem.** The numbers $e$ and $\pi$ are irrational.

## Idea

In both cases, assume the number is rational and build from this expression an **integer strictly between $0$ and $1$**. For $e$, the integer comes from the series $\sum \frac{1}{k!}$; for $\pi$ (Niven's proof, 1947), from a well-chosen integral that is both an integer and tiny.

## Proof for $e$

We know that $e = \sum_{k=0}^{+\infty} \frac{1}{k!}$. Assume $e = \frac{p}{q}$ with $p, q$ positive integers. Let

$$
A = q! \left( e - \sum_{k=0}^{q} \frac{1}{k!} \right) = q! \, \frac{p}{q} - \sum_{k=0}^{q} \frac{q!}{k!}.
$$

*$A$ is an integer*: $q! \, \frac{p}{q} = (q - 1)! \, p$ and each $\frac{q!}{k!}$, for $k \leq q$, is an integer.

*$0 < A < 1$*: $A = \sum_{k=q+1}^{+\infty} \frac{q!}{k!} > 0$, and for $k \geq q + 1$, $\frac{q!}{k!} = \frac{1}{(q+1)(q+2) \cdots k} \leq \frac{1}{(q+1)^{k-q}}$, so

$$
A \leq \sum_{j=1}^{+\infty} \frac{1}{(q+1)^j} = \frac{1}{q} \leq 1,
$$

the inequality $\frac{q!}{k!} \leq \frac{1}{(q+1)^{k-q}}$ being strict for $k \geq q + 2$; so $A < 1$. An integer strictly between $0$ and $1$: a contradiction.

## Proof for $\pi$

Assume $\pi = \frac{a}{b}$ with $a, b$ positive integers. For $n \geq 1$, let

$$
f_n(x) = \frac{x^n (a - bx)^n}{n!}, \qquad I_n = \int_0^\pi f_n(x) \sin x \, dx.
$$

**Step 1: the derivatives of $f_n$ at $0$ and $\pi$ are integers.** The polynomial $n! \, f_n$ has integer coefficients and its terms have degrees between $n$ and $2n$: $f_n(x) = \frac{1}{n!} \sum_{j=n}^{2n} c_j x^j$ with $c_j \in \Z$. So $f_n^{(j)}(0) = 0$ for $j < n$ or $j > 2n$, and $f_n^{(j)}(0) = \frac{j!}{n!} c_j \in \Z$ for $n \leq j \leq 2n$. Moreover, since $a = b\pi$, $a - b(\pi - x) = bx$, so $f_n(\pi - x) = \frac{(\pi - x)^n (bx)^n}{n!} = \frac{x^n (a - bx)^n}{n!} = f_n(x)$. Differentiating $j$ times, $f_n^{(j)}(\pi) = (-1)^j f_n^{(j)}(0) \in \Z$.

**Step 2: $I_n$ is an integer.** Let $F = f_n - f_n'' + f_n^{(4)} - \dots + (-1)^n f_n^{(2n)}$. Since $f_n^{(2n+2)} = 0$, $F + F'' = f_n$. Then

$$
\big( F' \sin - F \cos \big)' = F'' \sin + F' \cos - F' \cos + F \sin = (F'' + F) \sin = f_n \sin,
$$

so $I_n = \big[ F'(x) \sin x - F(x) \cos x \big]_0^\pi = F(\pi) + F(0)$, an integer by step 1.

**Step 3: $0 < I_n < 1$ for large $n$.** For $0 < x < \pi = \frac{a}{b}$, we have $0 < x < \pi$ and $0 < a - bx < a$, so $0 < f_n(x) \sin x \leq \frac{\pi^n a^n}{n!}$. The integrand being continuous, nonnegative and not identically zero on $(0, \pi)$:

$$
0 < I_n \leq \pi \, \frac{(\pi a)^n}{n!} \xrightarrow[n \to +\infty]{} 0.
$$

For $n$ large enough, $I_n$ is an integer strictly between $0$ and $1$: a contradiction. So $\pi$ is irrational.

## Remarks

- The same method as for $e$ shows that $e$ is not a root of a degree-$2$ polynomial with integer coefficients either. Showing that $e$ and $\pi$ are **transcendental** (roots of no nonzero polynomial with integer coefficients) takes much more: Hermite (1873) for $e$, Lindemann (1882) for $\pi$, which settles squaring the circle.
- It is still unknown whether $e + \pi$ or $e \pi$ is irrational.

See also: [Proof that √2 is irrational](/en/proof-that-sqrt-2-is-irrational) and [Density of the rationals and of the irrationals in ℝ: proof](/en/density-of-rationals-in-reals-proof).

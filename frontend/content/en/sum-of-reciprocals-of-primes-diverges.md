---
title: Sum of reciprocals of primes diverges: Erdős's proof
kind: proof
french: serie-des-inverses-des-premiers
levels: Second year of university (L2, MP)
description: Erdős's 1938 counting proof that the sum of the reciprocals of the primes diverges, with its log log x growth and the prime number theorem.
updated: 2026-12-15
---

## Statement

> **Theorem (Euler).** If $(p_k)_{k \geq 1}$ is the increasing sequence of prime numbers, the series $\sum_{k \geq 1} \dfrac{1}{p_k}$ diverges.

In particular, there are infinitely many primes, and they are "fairly numerous": far more than the squares, since $\sum \frac{1}{n^2}$ converges. Here is Erdős's proof (1938), by counting.

## Idea

If the series converged, beyond some index $K$ its tails would be less than $\frac{1}{2}$. Then split the integers $n \leq N$ into two groups: those with only small prime factors (among $p_1, \dots, p_K$), very few, and those with a large prime factor, fewer than $\frac{N}{2}$. The two groups are not enough to hold the $N$ integers.

## Proof

Assume $\sum \frac{1}{p_k}$ converges. There is $K \geq 1$ such that $\sum_{k > K} \frac{1}{p_k} < \frac{1}{2}$. Let $N \geq 1$ be an integer. Split the integers $n \in \{1, \dots, N\}$ into two sets:

- $\mathcal{G}$: those with at least one prime factor $p_k$ with $k > K$ (the "big" ones);
- $\mathcal{P}$: those whose prime factors are all among $p_1, \dots, p_K$ (the "small" ones), including $n = 1$.

**There are fewer than $\frac{N}{2}$ big ones.** For a prime $p$, the number of multiples of $p$ in $\{1, \dots, N\}$ is $\left\lfloor \frac{N}{p} \right\rfloor \leq \frac{N}{p}$. Every element of $\mathcal{G}$ is a multiple of some $p_k$ with $k > K$, so

$$
\lvert \mathcal{G} \rvert \leq \sum_{k > K} \frac{N}{p_k} < \frac{N}{2}.
$$

(The sum actually only involves the finitely many $p_k \leq N$.)

**There are at most $2^K \sqrt{N}$ small ones.** Every integer $n \geq 1$ can be written $n = r s^2$, where $s^2$ is the largest square dividing $n$ and $r$ is squarefree. For $n \in \mathcal{P}$, the integer $r$ is a product of **distinct** primes among $p_1, \dots, p_K$: there are at most $2^K$ choices for $r$ (a subset of $\{ p_1, \dots, p_K \}$). And $s^2 \leq n \leq N$ gives $s \leq \sqrt{N}$: at most $\sqrt{N}$ choices for $s$. Since $n$ is determined by $(r, s)$:

$$
\lvert \mathcal{P} \rvert \leq 2^K \sqrt{N}.
$$

**Contradiction.** The two sets cover $\{1, \dots, N\}$, so $N = |\mathcal{G}| + |\mathcal{P}| < \frac{N}{2} + 2^K \sqrt{N}$, that is $\sqrt{N} < 2^{K+1}$. This is false for $N = 2^{2K+2}$. So the series $\sum \frac{1}{p_k}$ diverges.

## Remarks

- **Order of growth.** More precisely, $\sum_{p \leq x} \frac{1}{p} = \ln \ln x + M + o(1)$, where $M \approx 0.2615$ is the Meissel–Mertens constant: the divergence is extremely slow.
- **Link with the prime number theorem.** The number $\pi(x)$ of primes up to $x$ satisfies $\pi(x) \sim \frac{x}{\ln x}$ (Hadamard and de la Vallée Poussin, 1896), which gives $p_k \sim k \ln k$. By comparison with an integral, one recovers the divergence of $\sum \frac{1}{k \ln k}$, hence of $\sum \frac{1}{p_k}$.

See also: [Infinitely many primes: Euclid's proof and factorization](/en/infinitely-many-primes-proof) and [p-series and harmonic series: convergence proof](/en/p-series-and-harmonic-series-proof).

---
title: Standard sums and products
kind: sheet
french: sommes-usuelles
levels: First year of university (L1, MPSI, PCSI)
description: Formula sheet of standard sums: sums of powers of integers, geometric sums, binomial coefficients and Vandermonde, telescoping sums, standard products, trigonometric sums and double sums.
---

## Setting and notation

Throughout this formula sheet, $n$ is a natural number. A sum over an empty set is $0$, a product over an empty set is $1$. The sum $\sum_{k=p}^{q} a_k$, for $p \leq q$, has $q - p + 1$ terms.

The course: [Sums, inequalities and trigonometry](/en/sums-inequalities-and-trigonometry) and [Combinatorics](/en/combinatorics-counting).

## Sums of powers of integers

$$
\sum_{k=1}^{n} k = \frac{n(n + 1)}{2}, \qquad \sum_{k=1}^{n} k^2 = \frac{n(n + 1)(2n + 1)}{6}, \qquad \sum_{k=1}^{n} k^3 = \left( \frac{n(n + 1)}{2} \right)^2.
$$

These three formulas are proved by induction on $n$. The first one also follows by writing the sum twice, forwards and backwards: each pair of terms equals $n + 1$.

## Geometric sums

For $q \in \C$:

$$
\sum_{k=0}^{n} q^k = \frac{1 - q^{n+1}}{1 - q} \quad (q \neq 1), \qquad \sum_{k=0}^{n} 1 = n + 1.
$$

More generally, $\sum_{k=p}^{n} q^k = q^p \, \dfrac{1 - q^{n - p + 1}}{1 - q}$ for $p \leq n$ and $q \neq 1$: first term, times $\dfrac{1 - q^{\text{number of terms}}}{1 - q}$.

**Factorization.** For $a, b \in \C$ and $n \geq 1$:

$$
a^n - b^n = (a - b) \sum_{k=0}^{n-1} a^k b^{n-1-k}.
$$

**Geometric series.** For $\lvert q \rvert < 1$, $\sum_{k=0}^{+\infty} q^k = \dfrac{1}{1 - q}$; for $\lvert q \rvert \geq 1$, the series diverges (its terms do not tend to $0$).

## Binomial theorem and binomial coefficients

For $a, b \in \C$ (more generally, two commuting elements of a ring):

$$
(a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^k b^{n-k}, \qquad \text{with} \quad \binom{n}{k} = \frac{n!}{k! \, (n - k)!} \quad (0 \leq k \leq n).
$$

$$
\sum_{k=0}^{n} \binom{n}{k} = 2^n, \qquad \sum_{k=0}^{n} (-1)^k \binom{n}{k} = 0 \quad (n \geq 1).
$$

**Useful identities.** For $1 \leq k \leq n$:

$$
\binom{n}{k} = \binom{n}{n - k}, \qquad \binom{n}{k - 1} + \binom{n}{k} = \binom{n + 1}{k} \ \text{(Pascal)}, \qquad k \binom{n}{k} = n \binom{n - 1}{k - 1}.
$$

**Vandermonde.** For $p, q, n \in \N$, $\sum_{k=0}^{n} \binom{p}{k} \binom{q}{n - k} = \binom{p + q}{n}$, with the convention $\binom{m}{j} = 0$ if $j > m$.

## Telescoping sums

For every sequence $(u_k)$:

$$
\sum_{k=0}^{n-1} (u_{k+1} - u_k) = u_n - u_0.
$$

Example: $\dfrac{1}{k(k + 1)} = \dfrac{1}{k} - \dfrac{1}{k + 1}$, so $\sum_{k=1}^{n} \dfrac{1}{k(k + 1)} = 1 - \dfrac{1}{n + 1}$.

## Standard products

$$
n! = \prod_{k=1}^{n} k, \qquad \prod_{k=1}^{n} (2k) = 2^n \, n!, \qquad \prod_{k=1}^{n} (2k - 1) = \frac{(2n)!}{2^n \, n!}, \qquad \prod_{k=1}^{n} \left( 1 + \frac{1}{k} \right) = n + 1.
$$

The last one is a telescoping product: $1 + \frac{1}{k} = \frac{k + 1}{k}$, and the factors cancel in pairs. The logarithm turns a product of positive reals into a sum: $\ln \prod a_k = \sum \ln a_k$.

## Trigonometric sums

For $x \notin 2\pi\Z$, summing the geometric sequence $\left( e^{ikx} \right)$ with ratio $e^{ix} \neq 1$:

$$
\sum_{k=0}^{n} e^{ikx} = e^{inx/2} \, \frac{\sin\frac{(n + 1)x}{2}}{\sin\frac{x}{2}},
$$

then, taking real and imaginary parts:

$$
\sum_{k=0}^{n} \cos(kx) = \frac{\cos\frac{nx}{2} \, \sin\frac{(n + 1)x}{2}}{\sin\frac{x}{2}}, \qquad \sum_{k=0}^{n} \sin(kx) = \frac{\sin\frac{nx}{2} \, \sin\frac{(n + 1)x}{2}}{\sin\frac{x}{2}}.
$$

**Roots of unity.** For $n \geq 2$ and $\omega = e^{2i\pi/n}$, $\sum_{k=0}^{n-1} \omega^k = 0$.

## Double sums

$$
\sum_{i=1}^{n} \sum_{j=1}^{n} a_i b_j = \left( \sum_{i=1}^{n} a_i \right) \left( \sum_{j=1}^{n} b_j \right), \qquad \sum_{i=1}^{n} \sum_{j=i}^{n} a_{i,j} = \sum_{j=1}^{n} \sum_{i=1}^{j} a_{i,j} = \sum_{1 \leq i \leq j \leq n} a_{i,j}.
$$

In particular, $\sum_{1 \leq i \leq j \leq n} 1 = \dfrac{n(n + 1)}{2}$, and $\left( \sum_{k=1}^{n} a_k \right)^2 = \sum_{k=1}^{n} a_k^2 + 2 \sum_{1 \leq i < j \leq n} a_i a_j$.

## Common mistakes

- The number of terms of $\sum_{k=p}^{q}$ is $q - p + 1$, not $q - p$.
- The geometric formula assumes $q \neq 1$; for $q = 1$, the sum equals the number of terms.
- $\left( \sum a_k \right)^2 \neq \sum a_k^2$: the cross terms are missing.
- In a change of index $j = k + 1$, shift both bounds as well.

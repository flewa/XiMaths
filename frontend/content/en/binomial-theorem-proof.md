---
title: Binomial theorem: two proofs
kind: proof
french: formule-du-binome-de-newton
levels: First year of university (L1, MPSI)
description: Two proofs of the binomial theorem, by induction with Pascal's rule and by counting, valid in any ring when the two terms commute, with classic sums.
updated: 2026-12-26
---

## Statement

> **Binomial theorem.** Let $A$ be a ring, for instance $\R$, $\C$ or $\mathcal{M}_n(\K)$, and $a, b \in A$ with $ab = ba$. For every $n \in \N$:
>
> $$
> (a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^k b^{n-k}.
> $$

Recall that $\dbinom{n}{k} = \dfrac{n!}{k!(n - k)!}$ for $0 \leq k \leq n$, and $\dbinom{n}{k} = 0$ otherwise.

The first expansions:

$$
\begin{aligned}
(a + b)^3 &= a^3 + 3a^2 b + 3ab^2 + b^3, \\
(a + b)^4 &= a^4 + 4a^3 b + 6a^2 b^2 + 4ab^3 + b^4.
\end{aligned}
$$

Replacing $b$ by $-b$ makes the signs alternate:

$$
(a - b)^n = \sum_{k=0}^{n} (-1)^{n-k} \binom{n}{k} a^k b^{n-k}, \qquad (a - b)^3 = a^3 - 3a^2 b + 3ab^2 - b^3.
$$

## Idea

Two proofs. By induction, using **Pascal's rule** $\dbinom{n}{k - 1} + \dbinom{n}{k} = \dbinom{n + 1}{k}$. By counting: when expanding the product of $n$ factors $(a + b)$, each term $a^k b^{n-k}$ corresponds to the choice of the $k$ factors in which we take $a$.

## Proof

**Pascal's rule.** For $1 \leq k \leq n$:

$$
\begin{aligned}
\binom{n}{k - 1} + \binom{n}{k} &= \frac{n!}{(k - 1)!(n - k + 1)!} + \frac{n!}{k!(n - k)!} \\
&= \frac{n! \, \big(k + (n - k + 1)\big)}{k!(n - k + 1)!} = \frac{(n + 1)!}{k!(n + 1 - k)!} = \binom{n + 1}{k}.
\end{aligned}
$$

It also holds for $k = 0$ and $k = n + 1$ with the convention $\dbinom{n}{k} = 0$ outside $\{0, \dots, n\}$.

**Induction on $n$.** For $n = 0$ both sides equal $1$. Assume the formula holds for $n$. Since $a$ and $b$ commute:

$$
(a + b)^{n+1} = (a + b) \sum_{k=0}^{n} \binom{n}{k} a^k b^{n-k} = \sum_{k=0}^{n} \binom{n}{k} a^{k+1} b^{n-k} + \sum_{k=0}^{n} \binom{n}{k} a^k b^{n+1-k}.
$$

In the first sum, set $j = k + 1$; in the second, keep $j = k$:

$$
\begin{aligned}
(a + b)^{n+1} &= \sum_{j=1}^{n+1} \binom{n}{j - 1} a^j b^{n+1-j} + \sum_{j=0}^{n} \binom{n}{j} a^j b^{n+1-j} \\
&= \sum_{j=0}^{n+1} \left( \binom{n}{j - 1} + \binom{n}{j} \right) a^j b^{n+1-j},
\end{aligned}
$$

using the convention $\dbinom{n}{-1} = \dbinom{n}{n+1} = 0$. By Pascal's rule the coefficient is $\dbinom{n + 1}{j}$: this is the formula for $n + 1$.

**Counting proof, for numbers.** In $(a + b)(a + b) \cdots (a + b)$, with $n$ factors, the full expansion gives $2^n$ products: one for each way of choosing $a$ or $b$ in every factor. The product equals $a^k b^{n-k}$ exactly when $a$ was chosen in $k$ factors; there are $\dbinom{n}{k}$ such choices, the number of $k$-element subsets of an $n$-element set.

## Examples

### One coefficient of an expansion

*What is the coefficient of $x^3$ in $(2x - 1)^5$?*

With $a = 2x$ and $b = -1$, the term in $x^3$ is the one with $k = 3$: $\dbinom{5}{3} (2x)^3 (-1)^2 = 10 \times 8x^3$. The coefficient is $80$.

### The power of a matrix

Let $A = \begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{pmatrix}$. Write $A = I_3 + N$ with

$$
N = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{pmatrix}, \qquad N^2 = \begin{pmatrix} 0 & 0 & 1 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix}, \qquad N^3 = 0.
$$

Since $I_3$ and $N$ **commute**, the formula applies, and only the terms $k = 0, 1, 2$ remain. For every $p \in \N$:

$$
A^p = I_3 + pN + \frac{p(p - 1)}{2} N^2 = \begin{pmatrix} 1 & p & \frac{p(p-1)}{2} \\ 0 & 1 & p \\ 0 & 0 & 1 \end{pmatrix}.
$$

## Remarks

- **Classic sums.** With $a = b = 1$, $\sum_k \dbinom{n}{k} = 2^n$; with $a = -1$, $b = 1$, $\sum_k (-1)^k \dbinom{n}{k} = 0$ for $n \geq 1$. Differentiating $(1 + x)^n$ and setting $x = 1$ gives $\sum_k k \dbinom{n}{k} = n 2^{n-1}$.
- **The hypothesis $ab = ba$ is essential.** For matrices, $(A + B)^2 = A^2 + AB + BA + B^2$, which equals $A^2 + 2AB + B^2$ only if $A$ and $B$ commute.
- **Pascal's triangle.** Pascal's rule computes the coefficients row by row: $1$; $1, 1$; $1, 2, 1$; $1, 3, 3, 1$; $1, 4, 6, 4, 1$.
- **Generalized formula.** For $\alpha \in \R$ and $x \in (-1, 1)$,
  $$(1 + x)^\alpha = \sum_{k=0}^{+\infty} \frac{\alpha(\alpha - 1) \cdots (\alpha - k + 1)}{k!} \, x^k.$$
  This is a [power series](/en/power-series), which does not terminate when $\alpha \notin \N$. For example, $\dfrac{1}{1 + x} = 1 - x + x^2 - \cdots$ and $\sqrt{1 + x} = 1 + \dfrac{x}{2} - \dfrac{x^2}{8} + \cdots$
- **The same shape elsewhere.** The $n$-th derivative of a product has the same coefficients: this is the [Leibniz rule](/en/leibniz-rule-nth-derivative-of-a-product).

See also: [Standard sums and products](/en/standard-sums-and-products) and [Combinatorics: counting](/en/combinatorics-counting).

---
title: Probability spaces and discrete random variables
kind: sheet
french: variables-aleatoires-discretes
levels: Second year of university (L2, MP)
description: Summary on discrete probability: σ-algebras, total probability, expectation, variance, geometric and Poisson laws, generating functions, Chebyshev.
updated: 2026-12-18
---

## Setting and notation

> **Definition.** Let $\Omega$ be a set. A **σ-algebra** on $\Omega$ is a subset $\mathcal{A}$ of $\mathcal{P}(\Omega)$ that contains $\Omega$ and is stable under complement and countable union. A **probability** on $(\Omega, \mathcal{A})$ is a map $P : \mathcal{A} \to [0, 1]$ such that $P(\Omega) = 1$ and, for every sequence $(A_n)$ of pairwise disjoint events, $P\left( \bigcup_{n=0}^{+\infty} A_n \right) = \sum_{n=0}^{+\infty} P(A_n)$ (**σ-additivity**).

Throughout this sheet, $(\Omega, \mathcal{A}, P)$ is a probability space. An event $A$ is **negligible** if $P(A) = 0$, **almost sure** if $P(A) = 1$.

## Properties of a probability

> **Proposition.**
>
> 1. **Continuity from below:** if $(A_n)$ is nondecreasing for inclusion, $P\left( \bigcup_{n} A_n \right) = \lim_{n \to +\infty} P(A_n)$.
> 2. **Continuity from above:** if $(A_n)$ is nonincreasing, $P\left( \bigcap_{n} A_n \right) = \lim_{n \to +\infty} P(A_n)$.
> 3. **Subadditivity:** for every sequence $(A_n)$ of events, $P\left( \bigcup_{n} A_n \right) \leq \sum_{n=0}^{+\infty} P(A_n)$, the sum possibly being $+\infty$.

A **complete system of events** is a finite or countable family $(A_i)_{i \in I}$ of pairwise disjoint events whose union is $\Omega$. For such a system, the **law of total probability** reads $P(B) = \sum_{i \in I} P(B \cap A_i) = \sum_{i \in I} P(A_i) P_{A_i}(B)$, the terms with $P(A_i) = 0$ counting as zero. Bayes' formula is unchanged.

## Discrete random variables

> **Definition.** A **discrete random variable** is a map $X : \Omega \to E$ such that $X(\Omega)$ is finite or countable and $\{X = x\} = X^{-1}(\{x\}) \in \mathcal{A}$ for every $x \in X(\Omega)$. Its **distribution** is determined by the family $\big( P(X = x) \big)_{x \in X(\Omega)}$, whose sum is $1$.

Discrete random variables $X_1, \dots, X_m$ are **mutually independent** if, for all $x_1 \in X_1(\Omega), \dots, x_m \in X_m(\Omega)$, $P(X_1 = x_1, \dots, X_m = x_m) = \prod_{i=1}^{m} P(X_i = x_i)$; a sequence of variables is if every finite subfamily is.

## Expectation and variance

> **Definition.** A real discrete random variable $X$ **has finite expectation** if the family $\big( x \, P(X = x) \big)_{x \in X(\Omega)}$ is summable; its **expectation** is then $E(X) = \sum_{x \in X(\Omega)} x \, P(X = x)$.

> **Law of the unconscious statistician.** Let $f : X(\Omega) \to \R$. The variable $f(X)$ has finite expectation if and only if the family $\big( f(x) P(X = x) \big)_{x \in X(\Omega)}$ is summable, and then $E\big( f(X) \big) = \sum_{x \in X(\Omega)} f(x) \, P(X = x)$.

> **Proposition.**
>
> 1. Expectation is linear, positive and monotone on variables with finite expectation; if $|X| \leq Y$ with $Y$ of finite expectation, $X$ has finite expectation.
> 2. If $X$ takes values in $\N$: $E(X) = \sum_{n=1}^{+\infty} P(X \geq n)$, in $[0, +\infty]$.
> 3. If $X$ and $Y$ are independent with finite expectation, then $XY$ has finite expectation and $E(XY) = E(X) E(Y)$.

> **Definition (variance).** If $E(X^2) < +\infty$, then $X$ has finite expectation, and its **variance** is $V(X) = E\big( (X - E(X))^2 \big) = E(X^2) - E(X)^2$. For $a, b \in \R$, $V(aX + b) = a^2 V(X)$.

> **Proposition.** If $E(X^2)$ and $E(Y^2)$ are finite: $E(XY)^2 \leq E(X^2) E(Y^2)$ (Cauchy–Schwarz), and $V(X + Y) = V(X) + V(Y) + 2 \operatorname{Cov}(X, Y)$ with $\operatorname{Cov}(X, Y) = E(XY) - E(X) E(Y)$. If $X$ and $Y$ are independent, $\operatorname{Cov}(X, Y) = 0$; the converse is false.

## Standard distributions

- **Geometric** $\mathcal{G}(p)$, $p \in (0, 1)$: $P(X = k) = (1 - p)^{k-1} p$ for $k \geq 1$; $E(X) = \frac{1}{p}$, $V(X) = \frac{1 - p}{p^2}$. It is the index of the first success in a sequence of independent Bernoulli trials with parameter $p$. It is **memoryless**: $P(X > n + k \mid X > n) = P(X > k)$ for all $n, k \in \N$.
- **Poisson** $\mathcal{P}(\lambda)$, $\lambda > 0$: $P(X = k) = e^{-\lambda} \frac{\lambda^k}{k!}$ for $k \in \N$; $E(X) = V(X) = \lambda$.
- **Bernoulli** and **binomial**: as on a finite probability space.

If $X \sim \mathcal{P}(\lambda)$ and $Y \sim \mathcal{P}(\mu)$ are independent, then $X + Y \sim \mathcal{P}(\lambda + \mu)$.

## Generating functions

> **Definition.** For $X$ with values in $\N$, the **probability generating function** of $X$ is $G_X(t) = E(t^X) = \sum_{n=0}^{+\infty} P(X = n) \, t^n$; the radius of convergence of this power series is at least $1$.

> **Proposition.**
>
> 1. $G_X$ determines the distribution of $X$: $P(X = n) = \dfrac{G_X^{(n)}(0)}{n!}$.
> 2. $X$ has finite expectation if and only if $G_X$ is (left) differentiable at $1$, and then $E(X) = G_X'(1)$.
> 3. If $X$ and $Y$ are independent with values in $\N$, then $G_{X+Y} = G_X \, G_Y$ on $[-1, 1]$.

## Inequalities and the weak law of large numbers

> **Markov's inequality.** If $X$ is nonnegative with finite expectation, for every $a > 0$: $P(X \geq a) \leq \dfrac{E(X)}{a}$.

> **Chebyshev's inequality.** If $E(X^2) < +\infty$, for every $\varepsilon > 0$: $P\big( |X - E(X)| \geq \varepsilon \big) \leq \dfrac{V(X)}{\varepsilon^2}$.

> **[Weak law of large numbers](/en/weak-law-of-large-numbers-proof).** Let $(X_n)_{n \geq 1}$ be a sequence of real discrete random variables, mutually independent and identically distributed, with $E(X_1^2) < +\infty$. Let $m = E(X_1)$ and $S_n = X_1 + \dots + X_n$. For every $\varepsilon > 0$:
>
> $$
> P\left( \left| \frac{S_n}{n} - m \right| \geq \varepsilon \right) \xrightarrow[n \to +\infty]{} 0.
> $$

## Common mistakes

- Writing $E(X)$ without checking that the sum converges absolutely.
- Confusing the geometric distribution on $\{1, 2, \dots\}$ (index of the first success) with a variant on $\N$ (number of failures before the first success), whose expectation is $\frac{1 - p}{p}$.
- Deducing independence from zero covariance.

See also: [Second moment of a random variable](/en/second-moment-of-a-random-variable), computed for the standard laws.

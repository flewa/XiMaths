---
title: Statistics: estimation, confidence intervals and tests
kind: sheet
french: statistiques
levels: Second and third year of university (L2, L3)
description: Statistics summary: bias and mean squared error, maximum likelihood, confidence intervals for a mean or a proportion, hypothesis tests and p-values.
updated: 2026-12-15
---

## Setting and notation

We observe $x_1, \dots, x_n$, realizations of **independent, identically distributed** variables $X_1, \dots, X_n$ with distribution $P_\theta$, depending on an unknown parameter $\theta$: this is a **sample** of size $n$. We write $\overline{X}_n$ for the **sample mean** and $S_n^2$ for the **unbiased sample variance**:

$$
\overline{X}_n = \frac{1}{n} \sum_{i=1}^{n} X_i, \qquad S_n^2 = \frac{1}{n - 1} \sum_{i=1}^{n} \left(X_i - \overline{X}_n\right)^2.
$$

## Estimators

An **estimator** of $\theta$ is a random variable $T_n = g(X_1, \dots, X_n)$ that does not depend on $\theta$.

- **Bias**: $b(T_n) = E(T_n) - \theta$; $T_n$ is **unbiased** if $b(T_n) = 0$.
- **Mean squared error**: $E\big((T_n - \theta)^2\big) = V(T_n) + b(T_n)^2$.
- $T_n$ is **consistent** if it converges in probability to $\theta$; this holds as soon as its mean squared error tends to $0$, by Markov's inequality.

If $E(X_1) = m$ and $V(X_1) = \sigma^2$: $\overline{X}_n$ is an unbiased, consistent estimator of $m$, with variance $\dfrac{\sigma^2}{n}$, and $S_n^2$ is an unbiased estimator of $\sigma^2$. The uncorrected version, with $\dfrac{1}{n}$, has bias $-\dfrac{\sigma^2}{n}$.

## Two estimation methods

- **Method of moments.** Write $E(X_1) = h(\theta)$ and solve $\overline{X}_n = h(\hat\theta)$. Example: for $\mathcal{E}(\lambda)$, $E(X_1) = \dfrac{1}{\lambda}$ gives $\hat\lambda = \dfrac{1}{\overline{X}_n}$.
- **Maximum likelihood.** Maximize in $\theta$ the likelihood $L(\theta) = \prod_{i=1}^{n} p_\theta(x_i)$, where $p_\theta$ is the (discrete) distribution or the density; in practice, maximize $\ln L$. Examples: for $\mathcal{B}(p)$, $\hat p = \overline{x}_n$; for $\mathcal{N}(m, \sigma^2)$, $\hat m = \overline{x}_n$ and $\hat\sigma^2 = \dfrac{1}{n} \sum (x_i - \overline{x}_n)^2$; for $\mathcal{U}([0, \theta])$, $\hat\theta = \max_i x_i$.

## Confidence intervals

A **confidence interval** at level $1 - \alpha$ is an interval $[A_n, B_n]$, with bounds computed from the sample, such that $P(A_n \leq \theta \leq B_n) \geq 1 - \alpha$. Let $u_\alpha$ be the real number such that $P(|Z| \leq u_\alpha) = 1 - \alpha$ for $Z \sim \mathcal{N}(0, 1)$: $u_{0.05} \approx 1.96$ and $u_{0.01} \approx 2.58$.

- **Mean of a normal distribution, known $\sigma$**: $\left[\overline{X}_n - u_\alpha \dfrac{\sigma}{\sqrt{n}}, \ \overline{X}_n + u_\alpha \dfrac{\sigma}{\sqrt{n}}\right]$, at level exactly $1 - \alpha$.
- **Mean, unknown $\sigma$, Gaussian sample**: replace $\sigma$ by $S_n$ and $u_\alpha$ by the quantile of Student's $t$-distribution with $n - 1$ degrees of freedom.
- **Large sample, any distribution**: by the central limit theorem, $\left[\overline{X}_n \pm u_\alpha \dfrac{S_n}{\sqrt{n}}\right]$ has **asymptotic** level $1 - \alpha$.
- **Proportion**: for $\mathcal{B}(p)$, $\left[\overline{X}_n \pm \dfrac{u_\alpha}{2\sqrt{n}}\right]$ has asymptotic level at least $1 - \alpha$, since $p(1 - p) \leq \dfrac{1}{4}$. With Chebyshev's inequality, $\left[\overline{X}_n \pm \dfrac{1}{2\sqrt{n\alpha}}\right]$ has level at least $1 - \alpha$ for every $n$.

## Hypothesis tests

We test a **null hypothesis** $H_0$ against an **alternative** $H_1$ using a statistic $T$ and a **rejection region** $W$: reject $H_0$ if $T \in W$.

- **Type I error**: rejecting $H_0$ when it is true; its maximum probability is the **significance level** $\alpha$ of the test, fixed in advance (often $5\,\%$).
- **Type II error**: keeping $H_0$ when $H_1$ is true; $1 - P(\text{type II error})$ is the **power**.
- The **p-value** is the probability, under $H_0$, of observing a statistic at least as extreme as the one obtained; reject $H_0$ at level $\alpha$ if the p-value is less than $\alpha$.

Example: is a coin fair? Over $n = 400$ tosses, we get $220$ heads. Under $H_0 : p = \dfrac{1}{2}$, $Z = \dfrac{\overline{X}_n - 1/2}{1/(2\sqrt{n})}$ approximately follows $\mathcal{N}(0, 1)$. Here $Z = \dfrac{0.55 - 0.5}{0.025} = 2 > 1.96$: reject $H_0$ at level $5\,\%$.

**Chi-squared goodness-of-fit test.** For observed counts $N_1, \dots, N_k$ and theoretical probabilities $p_1, \dots, p_k$, the statistic $\displaystyle \sum_{j=1}^{k} \frac{(N_j - np_j)^2}{np_j}$ approximately follows, under $H_0$, the $\chi^2$ distribution with $k - 1$ degrees of freedom, when the expected counts $np_j$ are large enough (at least $5$).

## Common mistakes

- A confidence interval is **random**, not the parameter: "$\theta$ has a $95\,\%$ chance of being in $[0.48, 0.53]$" makes no sense once the sample has been observed.
- Not rejecting $H_0$ does not prove $H_0$: the test may simply lack power.
- Divide by $n - 1$, not by $n$, to estimate the variance without bias.
- The width of a confidence interval decreases like $\dfrac{1}{\sqrt{n}}$: to halve it, you need four times as many observations.

See also: [Weak law of large numbers: proof with Chebyshev's inequality](/en/weak-law-of-large-numbers-proof) and [Probability: continuous distributions and limit theorems](/en/continuous-random-variables-and-limit-theorems).

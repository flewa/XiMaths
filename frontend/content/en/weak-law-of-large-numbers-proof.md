---
title: Weak law of large numbers: proof with Chebyshev's inequality
kind: proof
french: loi-faible-des-grands-nombres
levels: Second year of university (L2, MP)
description: Proof of the weak law of large numbers from Markov's and Chebyshev's inequalities, with the variance of the sample mean and a worked example on frequencies.
updated: 2026-12-18
---

## Statement

> **Theorem (weak law of large numbers).** Let $(X_n)_{n \geq 1}$ be a sequence of independent, identically distributed discrete real random variables with finite variance. Let $m$ be their expectation, $\sigma^2$ their variance and $S_n = X_1 + \dots + X_n$. Then, for every $\varepsilon > 0$,
>
> $$
> P\left( \left| \frac{S_n}{n} - m \right| \geq \varepsilon \right) \leq \frac{\sigma^2}{n \varepsilon^2} \xrightarrow[n \to +\infty]{} 0.
> $$

## Idea

The mean $\frac{S_n}{n}$ has expectation $m$ and variance $\frac{\sigma^2}{n}$, which tends to $0$: it concentrates around $m$. Chebyshev's inequality turns this concentration into a probability bound.

## Proof

**Markov's inequality.** If $Y$ is a nonnegative random variable with finite expectation and $a > 0$, then $P(Y \geq a) \leq \frac{E(Y)}{a}$. Indeed, $a \mathbf{1}_{\{Y \geq a\}} \leq Y$ (if $Y \geq a$, the left-hand side is $a \leq Y$; otherwise it is $0 \leq Y$). By monotonicity of expectation, $a P(Y \geq a) = E\left( a \mathbf{1}_{\{Y \geq a\}} \right) \leq E(Y)$.

**Chebyshev's inequality.** If $Z$ has finite variance and $\varepsilon > 0$, then $P\big( |Z - E(Z)| \geq \varepsilon \big) \leq \frac{V(Z)}{\varepsilon^2}$. Apply Markov's inequality to $Y = \big( Z - E(Z) \big)^2$, nonnegative with expectation $V(Z)$, and $a = \varepsilon^2$, noting that $|Z - E(Z)| \geq \varepsilon \iff Y \geq \varepsilon^2$.

**Expectation and variance of the mean.** By linearity, $E(S_n) = \sum_{i=1}^{n} E(X_i) = nm$, so $E\left( \frac{S_n}{n} \right) = m$. Since the $X_i$ are independent, they are pairwise uncorrelated ($\operatorname{Cov}(X_i, X_j) = 0$ for $i \neq j$), so

$$
V(S_n) = \sum_{i=1}^{n} V(X_i) + 2 \sum_{1 \leq i < j \leq n} \operatorname{Cov}(X_i, X_j) = n\sigma^2, \qquad V\left( \frac{S_n}{n} \right) = \frac{1}{n^2} V(S_n) = \frac{\sigma^2}{n}.
$$

**Conclusion.** Chebyshev's inequality applied to $Z = \frac{S_n}{n}$ gives exactly the claimed inequality, and the bound tends to $0$.

## Remarks

- **Frequency interpretation.** If $X_i = \mathbf{1}_{A_i}$ indicates success in the $i$-th independent repetition of an experiment with success probability $p$, then $\frac{S_n}{n}$ is the success frequency, $m = p$ and $\sigma^2 = p(1 - p) \leq \frac{1}{4}$: $P\left( \left| \frac{S_n}{n} - p \right| \geq \varepsilon \right) \leq \frac{1}{4n\varepsilon^2}$. To guarantee an error of at most $0.01$ with probability at least $0.95$, $n = 50\,000$ repetitions are enough.
- **Hypotheses.** The proof only uses pairwise uncorrelation, and bounded variances would suffice instead of a common distribution. The **strong** law of large numbers (almost sure convergence of $\frac{S_n}{n}$ to $m$) needs other tools.

See also: [Probability spaces and discrete random variables](/en/probability-spaces-and-discrete-random-variables), [Second moment of a random variable](/en/second-moment-of-a-random-variable) and [Classic inequalities](/en/classic-inequalities).

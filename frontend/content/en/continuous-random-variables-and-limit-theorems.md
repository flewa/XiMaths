---
title: Probability: continuous distributions and limit theorems
kind: sheet
french: probabilites-densite-convergences
levels: Second and third year of university (L2, L3)
description: Probability summary: densities (uniform, exponential, normal), expectation, convolution, modes of convergence, law of large numbers and CLT.
updated: 2026-12-18
---

## Setting and notation

A **probability space** $(\Omega, \mathcal{A}, P)$ is a measure space with $P(\Omega) = 1$. A **real random variable** is a measurable function $X : \Omega \to \R$; its **distribution** is the measure $P_X(B) = P(X \in B)$, and its **cumulative distribution function** $F_X(x) = P(X \leq x)$ is nondecreasing, right-continuous, with limits $0$ at $-\infty$ and $1$ at $+\infty$. It characterizes the distribution.

## Continuous distributions

$X$ has **density** $f$ if $f \geq 0$, $\int_\R f = 1$ and $P(X \in B) = \int_B f(x) \, \mathrm{d}x$ for every Borel set $B$. Then $F_X$ is continuous, $P(X = a) = 0$ for every $a$, and $F_X' = f$ at the points where $f$ is continuous.

$$
\begin{array}{lll}
\text{distribution} & \text{density} & E(X), \ V(X) \\[0.8ex] \hline
\mathcal{U}([a, b]) & \frac{1}{b - a} \text{ on } [a, b] & \frac{a + b}{2}, \ \frac{(b - a)^2}{12} \\[1.2ex]
\mathcal{E}(\lambda) & \lambda e^{-\lambda x} \text{ on } [0, +\infty) & \frac{1}{\lambda}, \ \frac{1}{\lambda^2} \\[1.2ex]
\mathcal{N}(m, \sigma^2) & \frac{1}{\sigma\sqrt{2\pi}} \exp\left(-\frac{(x - m)^2}{2\sigma^2}\right) & m, \ \sigma^2 \\[1.2ex]
\Gamma(a, \lambda) & \frac{\lambda^a}{\Gamma(a)} x^{a-1} e^{-\lambda x} \text{ on } (0, +\infty) & \frac{a}{\lambda}, \ \frac{a}{\lambda^2} \\[1.2ex]
\text{Cauchy} & \frac{1}{\pi(1 + x^2)} & \text{no expectation}
\end{array}
$$

The exponential distribution is **memoryless**: $P(X > s + t \mid X > s) = P(X > t)$. If $X \sim \mathcal{N}(m, \sigma^2)$, then $\dfrac{X - m}{\sigma} \sim \mathcal{N}(0, 1)$, and $aX + b \sim \mathcal{N}(am + b, a^2\sigma^2)$ for $a \neq 0$.

## Expectation and variance

$E(X) = \int_\Omega X \, \mathrm{d}P$ when $X$ is integrable. **Law of the unconscious statistician**: if $X$ has density $f$, then $E(g(X)) = \int_\R g(x) f(x) \, \mathrm{d}x$ as soon as this integral converges absolutely. The variance is $V(X) = E\big((X - E(X))^2\big) = E(X^2) - E(X)^2$.

> **Inequalities.** If $X \geq 0$ and $a > 0$, $P(X \geq a) \leq \dfrac{E(X)}{a}$ (**Markov**). If $X$ has a variance, $P\big(|X - E(X)| \geq \varepsilon\big) \leq \dfrac{V(X)}{\varepsilon^2}$ (**Chebyshev**). If $\varphi$ is convex, $\varphi(E(X)) \leq E(\varphi(X))$ (**Jensen**).

## Independence and sums

$X$ and $Y$ are **independent** if $P(X \in A, Y \in B) = P(X \in A) \, P(Y \in B)$ for all Borel sets $A$, $B$. Then $E(XY) = E(X) E(Y)$ and $V(X + Y) = V(X) + V(Y)$ when these quantities exist. If independent $X$ and $Y$ have densities $f$ and $g$, $X + Y$ has as density the **convolution**

$$
(f * g)(t) = \int_{\R} f(x) \, g(t - x) \, \mathrm{d}x.
$$

Examples: the sum of $n$ independent variables with distribution $\mathcal{E}(\lambda)$ follows $\Gamma(n, \lambda)$; if $X_i \sim \mathcal{N}(m_i, \sigma_i^2)$ are independent, $X_1 + X_2 \sim \mathcal{N}(m_1 + m_2, \sigma_1^2 + \sigma_2^2)$.

The **characteristic function** $\varphi_X(t) = E\left(e^{itX}\right)$ characterizes the distribution, and $\varphi_{X+Y} = \varphi_X \varphi_Y$ if $X$ and $Y$ are independent. For $\mathcal{N}(0, 1)$, $\varphi(t) = e^{-t^2/2}$.

## Modes of convergence

Let $(X_n)$ and $X$ be real random variables.

- **Almost sure**: $P(X_n \to X) = 1$.
- **In probability**: for every $\varepsilon > 0$, $P(|X_n - X| > \varepsilon) \to 0$.
- **In $L^p$**: $E(|X_n - X|^p) \to 0$.
- **In distribution**: $F_{X_n}(x) \to F_X(x)$ at every point of continuity of $F_X$; equivalently, $E(h(X_n)) \to E(h(X))$ for every bounded continuous $h$, or $\varphi_{X_n} \to \varphi_X$ pointwise (Lévy's continuity theorem).

Almost sure $\implies$ in probability $\implies$ in distribution, and $L^p$ $\implies$ in probability. A sequence that converges in probability has a subsequence that converges almost surely.

> **Borel–Cantelli lemmas.** Let $(A_n)$ be events.
>
> 1. If $\sum P(A_n) < +\infty$, almost surely only finitely many of the $A_n$ occur.
> 2. If the $A_n$ are **independent** and $\sum P(A_n) = +\infty$, almost surely infinitely many of the $A_n$ occur.

## Limit theorems

Let $(X_n)$ be a sequence of **independent, identically distributed** variables, and $\overline{X}_n = \dfrac{X_1 + \dots + X_n}{n}$.

> **Theorem (strong law of large numbers).** If $E(|X_1|) < +\infty$, then $\overline{X}_n \to E(X_1)$ almost surely.

The [**weak** law](/en/weak-law-of-large-numbers-proof) (convergence in probability) is proved in one line with Chebyshev's inequality when $X_1$ has a variance.

> **Central limit theorem.** If $X_1$ has variance $\sigma^2 > 0$ and expectation $m$, then
>
> $$
> \sqrt{n} \, \frac{\overline{X}_n - m}{\sigma} \xrightarrow[n \to +\infty]{\text{dist.}} \mathcal{N}(0, 1).
> $$

In practice: for large $n$, $P\left(\left|\overline{X}_n - m\right| \leq 1.96 \dfrac{\sigma}{\sqrt{n}}\right) \approx 0.95$, which gives confidence intervals.

## Common mistakes

- A density is not a probability: it can exceed $1$, and $P(X = a) = 0$ for a continuous variable.
- The Cauchy distribution has no expectation: the mean of $n$ independent Cauchy variables still follows the Cauchy distribution, and the law of large numbers does not apply.
- Zero covariance does not imply independence, except for a Gaussian **vector**.
- Convergence in distribution says nothing about the values: if $X \sim \mathcal{N}(0, 1)$, the constant sequence equal to $-X$ converges in distribution to $X$, but not in probability.
- The second Borel–Cantelli lemma requires independence.

See also: [Second moment of a random variable](/en/second-moment-of-a-random-variable), for the exponential, uniform and normal laws.

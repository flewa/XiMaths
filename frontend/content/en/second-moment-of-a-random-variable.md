---
title: Second moment of a random variable: E(X²)
kind: article
french: moment-d-ordre-2
levels: Second year of university (L2, MP)
description: Second moment E(X²) of a random variable: existence, link with the variance, and its value for the standard distributions: binomial, Poisson, normal…
updated: 2026-12-18
---

## The problem

Let $X$ be a real random variable. $X$ **has a second moment** if $X^2$ has finite expectation, that is $E(X^2) < +\infty$; we then write $X \in L^2$. The number $E(X^2)$ is the **second moment** of $X$.

- If $X$ is discrete, by the law of the unconscious statistician, $X$ has a second moment if and only if the family $\big( x^2 \, P(X = x) \big)_{x \in X(\Omega)}$ is summable, and then $E(X^2) = \displaystyle\sum_{x \in X(\Omega)} x^2 \, P(X = x)$.
- If $X$ has a density $f$, $X$ has a second moment if and only if $\displaystyle\int_{-\infty}^{+\infty} x^2 f(x) \, \mathrm{d}x$ converges, and $E(X^2)$ is that integral.

Two questions come up in exercises: does $X$ have a second moment? What is it? The answer almost always goes through the variance.

## The method

**1. A second moment gives a finite expectation.** For every real $x$, $(\lvert x \rvert - 1)^2 \geq 0$ gives $\lvert x \rvert \leq \dfrac{1 + x^2}{2}$. Hence $\lvert X \rvert \leq \dfrac{1 + X^2}{2}$, and if $X^2$ has finite expectation, so does $X$, with
$$E(\lvert X \rvert) \leq \frac{1 + E(X^2)}{2}.$$

**2. The link with the variance (König–Huygens formula).** If $X \in L^2$, let $m = E(X)$, which exists by point 1. The variance is $V(X) = E\big( (X - m)^2 \big)$, the second moment of $X - m$, also called the **second central moment**. Expanding $(X - m)^2 = X^2 - 2mX + m^2$, a sum of variables with finite expectation, linearity gives $V(X) = E(X^2) - 2m^2 + m^2$, that is
$$E(X^2) = V(X) + E(X)^2.$$
In practice, $E(X^2)$ is computed from the mean and the variance, or the other way round.

**3. For an integer-valued variable: go through $E\big( X(X - 1) \big)$.** For Poisson, geometric or binomial distributions, the sum $\sum k(k - 1) \, P(X = k)$ is easier than $\sum k^2 \, P(X = k)$, because $k(k - 1)$ cancels against $k!$ or appears as a second derivative. Since $X^2 = X(X - 1) + X$, when $X$ has finite expectation, $X \in L^2$ if and only if $X(X - 1)$ has finite expectation, and
$$E(X^2) = E\big( X(X - 1) \big) + E(X).$$

**4. Cauchy–Schwarz inequality.** If $X$ and $Y$ are in $L^2$, then $XY$ has finite expectation and $E(XY)^2 \leq E(X^2) \, E(Y^2)$. First, $\lvert XY \rvert \leq \dfrac{X^2 + Y^2}{2}$, from $(\lvert X \rvert - \lvert Y \rvert)^2 \geq 0$. Then, for every real $t$, $E\big( (X + tY)^2 \big) = E(X^2) + 2t \, E(XY) + t^2 E(Y^2) \geq 0$. If $E(Y^2) > 0$, this quadratic in $t$ keeps a constant sign, so its discriminant $4 E(XY)^2 - 4 E(X^2) E(Y^2)$ is at most $0$. If $E(Y^2) = 0$, the affine function $t \mapsto E(X^2) + 2t \, E(XY)$ stays nonnegative on $\R$, so $E(XY) = 0$. With $Y = 1$, this gives $E(X)^2 \leq E(X^2)$. The bound $2 \lvert XY \rvert \leq X^2 + Y^2$ also gives $(X + Y)^2 \leq 2X^2 + 2Y^2$: $L^2$ is closed under sums, hence a vector space. And since $XY$ has finite expectation, the covariance $\operatorname{Cov}(X, Y) = E(XY) - E(X) E(Y)$ is well defined.

## Worked example

The second moments of the standard distributions. Write $q = 1 - p$, with $p \in [0, 1]$ for the Bernoulli and binomial distributions, and $p \in (0, 1]$ for the geometric distribution. The Bernoulli, binomial, Poisson and geometric cases are discrete; the uniform, exponential and normal cases have a density.

**Bernoulli distribution $\mathcal{B}(p)$.** $X^2 = X$ since $X$ is $0$ or $1$, so $E(X^2) = p$.

**Binomial distribution $\mathcal{B}(n, p)$.** $E(X) = np$ and $V(X) = npq$, so $E(X^2) = npq + n^2 p^2 = np(1 - p + np)$. For $n = 10$ and $p = \frac{1}{2}$: $E(X^2) = 2.5 + 25 = 27.5$.

**Poisson distribution $\mathcal{P}(\lambda)$, $\lambda > 0$.** The terms $k = 0$ and $k = 1$ vanish, then shift the index:
$$E\big( X(X - 1) \big) = \sum_{k = 2}^{+\infty} k(k - 1) \, e^{-\lambda} \frac{\lambda^k}{k!} = \lambda^2 e^{-\lambda} \sum_{k = 2}^{+\infty} \frac{\lambda^{k - 2}}{(k - 2)!} = \lambda^2 e^{-\lambda} e^{\lambda} = \lambda^2.$$
With $E(X) = \lambda$: $E(X^2) = \lambda^2 + \lambda$, and $V(X) = \lambda^2 + \lambda - \lambda^2 = \lambda$.

**Geometric distribution $\mathcal{G}(p)$ on $\{1, 2, \dots\}$, $P(X = k) = q^{k - 1} p$.** Differentiating $\sum_{k \geq 0} x^k = \frac{1}{1 - x}$ twice on $(-1, 1)$ gives $\sum_{k \geq 2} k(k - 1) x^{k - 2} = \frac{2}{(1 - x)^3}$. Hence
$$E\big( X(X - 1) \big) = \sum_{k = 2}^{+\infty} k(k - 1) \, q^{k - 1} p = pq \cdot \frac{2}{(1 - q)^3} = \frac{2q}{p^2}.$$
With $E(X) = \frac{1}{p}$: $E(X^2) = \dfrac{2q}{p^2} + \dfrac{1}{p} = \dfrac{2 - p}{p^2}$, and $V(X) = \dfrac{2 - p}{p^2} - \dfrac{1}{p^2} = \dfrac{1 - p}{p^2}$. For the number of rolls of a die until the first six ($p = \frac{1}{6}$): $E(X^2) = 66$, $E(X) = 6$, $V(X) = 30$.

**Uniform distribution on $[a, b]$, $a < b$.** $E(X^2) = \dfrac{1}{b - a} \displaystyle\int_a^b x^2 \, \mathrm{d}x = \dfrac{b^3 - a^3}{3(b - a)} = \dfrac{a^2 + ab + b^2}{3}$. On $[0, 1]$: $\frac{1}{3}$, and $V(X) = \frac{1}{3} - \frac{1}{4} = \frac{1}{12}$.

**Exponential distribution $\mathcal{E}(\lambda)$, $\lambda > 0$.** Integrating by parts on $[0, A]$, then letting $A \to +\infty$,
$$E(X^2) = \int_0^{+\infty} x^2 \lambda e^{-\lambda x} \, \mathrm{d}x = \Big[ -x^2 e^{-\lambda x} \Big]_0^{+\infty} + 2 \int_0^{+\infty} x e^{-\lambda x} \, \mathrm{d}x = \frac{2}{\lambda} E(X) = \frac{2}{\lambda^2},$$
and $V(X) = \frac{2}{\lambda^2} - \frac{1}{\lambda^2} = \frac{1}{\lambda^2}$.

**Normal distribution.** If $Z$ follows $\mathcal{N}(0, 1)$, with density $\varphi(x) = \frac{1}{\sqrt{2\pi}} e^{-x^2/2}$, then $\varphi'(x) = -x \varphi(x)$, and integrating by parts on $[-A, A]$ gives
$$E(Z^2) = \int_{-\infty}^{+\infty} x \cdot x \varphi(x) \, \mathrm{d}x = \Big[ -x \varphi(x) \Big]_{-\infty}^{+\infty} + \int_{-\infty}^{+\infty} \varphi(x) \, \mathrm{d}x = 0 + 1 = 1,$$
the last integral being $1$ by the [Gaussian integral](/en/gaussian-integral-proof). Moreover $E(Z) = 0$, since $x \varphi(x)$ is odd and integrable on $\R$. If $X$ follows $\mathcal{N}(m, \sigma^2)$ with $\sigma > 0$, then $Z = \frac{X - m}{\sigma}$ is standard normal and $X = m + \sigma Z$, so $E(X^2) = m^2 + 2m\sigma E(Z) + \sigma^2 E(Z^2) = m^2 + \sigma^2$.

## Pitfalls

- **$E(X^2)$ is not $E(X)^2$.** The difference is the variance, which is nonnegative: $E(X)^2 \leq E(X^2)$, with equality if and only if $X$ is almost surely constant. For a fair die, $E(X^2) = \frac{91}{6}$ while $E(X)^2 = \frac{49}{4}$.
- **A finite expectation does not give a second moment.** Let $X$ take values in $\{1, 2, \dots\}$ with $P(X = n) = \dfrac{4}{n(n + 1)(n + 2)}$. This is a distribution, since $\dfrac{2}{n(n + 1)(n + 2)} = \dfrac{1}{n(n + 1)} - \dfrac{1}{(n + 1)(n + 2)}$ and the telescoping sum is $\frac{1}{2}$. Then $E(X) = \displaystyle\sum_{n = 1}^{+\infty} \frac{4}{(n + 1)(n + 2)} = 2$, but $n^2 P(X = n) = \dfrac{4n}{(n + 1)(n + 2)} \sim \dfrac{4}{n}$: the series diverges and $E(X^2) = +\infty$.
- **Second moment or second central moment.** Depending on the text, "second moment" means $E(X^2)$ or, less often, the variance $E\big( (X - E(X))^2 \big)$. They agree only when $E(X) = 0$.
- **A distribution may have no moment at all.** The Cauchy distribution, with density $\frac{1}{\pi(1 + x^2)}$, has neither an expectation nor a second moment: $\frac{\lvert x \rvert}{\pi(1 + x^2)} \sim \frac{1}{\pi \lvert x \rvert}$ at $\pm\infty$, which is not integrable; and without an expectation there is no second moment, by point 1.
- **The variance of a sum needs second moments.** The formula $V(X + Y) = V(X) + V(Y) + 2 \operatorname{Cov}(X, Y)$ assumes $X, Y \in L^2$. Likewise, the [weak law of large numbers](/en/weak-law-of-large-numbers-proof) proved with Chebyshev's inequality assumes the $X_n$ are in $L^2$.

See also: [Probability spaces and discrete random variables](/en/probability-spaces-and-discrete-random-variables), [Continuous random variables and limit theorems](/en/continuous-random-variables-and-limit-theorems) and the [Cauchy–Schwarz inequality](/en/cauchy-schwarz-inequality-proof).

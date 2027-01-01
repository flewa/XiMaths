---
title: Classic inequalities
kind: sheet
french: inegalites-classiques
levels: First year of university (L1, MPSI, PCSI)
description: Formula sheet of classic inequalities with their equality cases: triangle, Bernoulli, AM-GM, Cauchy–Schwarz, Jensen, Young, Markov and Chebyshev.
updated: 2026-12-15
---

## Setting and notation

Numbers are real unless stated otherwise. A **non-strict** inequality ($\leq$) is preserved when taking limits; a strict inequality becomes non-strict in the limit. For each inequality, the **equality case** matters as much as the inequality itself: it is what is used in optimization exercises.

The course: [Sums, inequalities and trigonometry](/en/sums-inequalities-and-trigonometry), [Real inner product spaces](/en/real-inner-product-spaces) and [Finite probability spaces](/en/finite-probability-spaces).

## Absolute value and the triangle inequality

For $x, y \in \C$ (in particular real):

$$
\big\lvert \lvert x \rvert - \lvert y \rvert \big\rvert \leq \lvert x + y \rvert \leq \lvert x \rvert + \lvert y \rvert, \qquad \left\lvert \sum_{k=1}^{n} x_k \right\rvert \leq \sum_{k=1}^{n} \lvert x_k \rvert.
$$

For nonzero complex numbers, the equality $\lvert x + y \rvert = \lvert x \rvert + \lvert y \rvert$ holds if and only if $x$ and $y$ have the same argument. For $f$ piecewise continuous on $[a, b]$ with $a \leq b$:

$$
\left\lvert \int_a^b f(t) \, dt \right\rvert \leq \int_a^b \lvert f(t) \rvert \, dt \leq (b - a) \sup_{[a, b]} \lvert f \rvert.
$$

## Standard function inequalities

$$
e^x \geq 1 + x \quad (x \in \R), \qquad \ln(1 + x) \leq x \quad (x > -1), \qquad \lvert \sin x \rvert \leq \lvert x \rvert \quad (x \in \R),
$$

$$
\cos x \geq 1 - \frac{x^2}{2} \quad (x \in \R), \qquad \sin x \geq \frac{2}{\pi} x \quad \left( 0 \leq x \leq \frac{\pi}{2} \right), \qquad \arctan x \leq x \quad (x \geq 0).
$$

The first three are convexity inequalities (tangent at $0$), with equality only at $x = 0$. The lower bound for $\sin$ (Jordan's inequality) comes from the concavity of $\sin$ on $\left[ 0, \frac{\pi}{2} \right]$: the curve lies above its chord.

**Bernoulli.** For $x \geq -1$ and $n \in \N$, $(1 + x)^n \geq 1 + nx$.

## Means

For $a, b \geq 0$:

$$
\sqrt{ab} \leq \frac{a + b}{2}, \qquad \text{that is} \quad 2ab \leq a^2 + b^2 \ \text{ for all real } a, b,
$$

with equality if and only if $a = b$; this comes from $(a - b)^2 \geq 0$.

**Arithmetic, geometric and harmonic means.** For $x_1, \dots, x_n > 0$:

$$
\frac{n}{\dfrac{1}{x_1} + \dots + \dfrac{1}{x_n}} \leq \sqrt[n]{x_1 \cdots x_n} \leq \frac{x_1 + \dots + x_n}{n},
$$

with equality if and only if all the $x_k$ are equal. The right-hand inequality follows from the concavity of the logarithm.

## Cauchy–Schwarz inequality

**Sums.** For real numbers $a_1, \dots, a_n$ and $b_1, \dots, b_n$:

$$
\left( \sum_{k=1}^{n} a_k b_k \right)^2 \leq \left( \sum_{k=1}^{n} a_k^2 \right) \left( \sum_{k=1}^{n} b_k^2 \right),
$$

with equality if and only if the families $(a_k)$ and $(b_k)$ are proportional. With $b_k = 1$: $\left( \sum a_k \right)^2 \leq n \sum a_k^2$.

**Integrals.** For $f, g$ continuous on $[a, b]$:

$$
\left( \int_a^b f(t) g(t) \, dt \right)^2 \leq \int_a^b f(t)^2 \, dt \int_a^b g(t)^2 \, dt.
$$

**Inner product space.** For all $x, y$: $\lvert \langle x, y \rangle \rvert \leq \lVert x \rVert \, \lVert y \rVert$, with equality if and only if $x$ and $y$ are collinear ([proof](/en/cauchy-schwarz-inequality-proof)).

## Convexity: Jensen and Young

If $f$ is **convex** on an interval $I$, for $x_1, \dots, x_n \in I$ and $\lambda_1, \dots, \lambda_n \geq 0$ with sum $1$:

$$
f\left( \sum_{k=1}^{n} \lambda_k x_k \right) \leq \sum_{k=1}^{n} \lambda_k f(x_k).
$$

A convex function lies above its tangents and below its chords; a twice differentiable function is convex if and only if $f'' \geq 0$.

**Young.** For $a, b \geq 0$ and $p, q > 1$ with $\frac{1}{p} + \frac{1}{q} = 1$:

$$
ab \leq \frac{a^p}{p} + \frac{b^q}{q}.
$$

It follows from the concavity of the logarithm; with $p = q = 2$, we get back $ab \leq \frac{a^2 + b^2}{2}$.

## Inequalities in probability

Let $X$ be a real random variable.

**Markov.** If $X \geq 0$ has an expectation, for every $a > 0$:

$$
P(X \geq a) \leq \frac{E(X)}{a}.
$$

**Chebyshev.** If $X$ has a variance, for every $\varepsilon > 0$:

$$
P\big( \lvert X - E(X) \rvert \geq \varepsilon \big) \leq \frac{V(X)}{\varepsilon^2}.
$$

## Common mistakes

- Multiplying both sides by a **negative** number reverses the inequality; by a number of unknown sign, nothing can be concluded.
- Two inequalities cannot be **subtracted** or **divided** side by side: from $a \leq b$ and $c \leq d$, you get neither $a - c \leq b - d$ nor $\frac{a}{c} \leq \frac{b}{d}$.
- Squaring preserves order only between **nonnegative** numbers: $-3 \leq 2$ but $9 > 4$.
- An inequality holds only on the stated interval: $\sin x \geq \frac{2}{\pi} x$ is false as soon as $x > \frac{\pi}{2}$ (for instance at $x = \pi$).

See also: [Hölder's and Minkowski's inequalities](/en/holder-and-minkowski-inequalities-proof).

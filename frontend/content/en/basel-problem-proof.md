---
title: Basel problem: proof that the sum of 1/n² is π²/6
kind: proof
french: probleme-de-bale
levels: Second year of university (L2, MP)
description: An elementary proof of Euler's result that the sum of the reciprocals of the squares equals π²/6, using de Moivre's formula, Vieta's formulas and a trigonometric squeeze.
---

## Statement

> **Theorem (Euler).**
>
> $$
> \sum_{n=1}^{+\infty} \frac{1}{n^2} = \frac{\pi^2}{6}.
> $$

Here is an elementary proof, using only de Moivre's formula, the relations between coefficients and roots (Vieta's formulas) and a trigonometric squeeze.

## Idea

The numbers $\cot^2\left( \frac{k\pi}{2m+1} \right)$, $1 \leq k \leq m$, are the roots of an explicit polynomial: their sum can be computed exactly. And $\cot^2 x$ and $\frac{1}{x^2}$ differ by less than $1$ on $\left( 0, \frac{\pi}{2} \right)$: we squeeze the partial sum of $\sum \frac{1}{k^2}$, and both bounds tend to $\frac{\pi^2}{6}$.

## Proof

**Step 1: a squeeze.** For $0 < x < \frac{\pi}{2}$, we have $0 < \sin x < x < \tan x$, so $\frac{1}{\tan^2 x} < \frac{1}{x^2} < \frac{1}{\sin^2 x}$, that is, with $\cot = \frac{\cos}{\sin}$ and $\frac{1}{\sin^2} = 1 + \cot^2$:

$$
\cot^2 x < \frac{1}{x^2} < 1 + \cot^2 x. \qquad (1)
$$

**Step 2: a polynomial whose roots are the $\cot^2$.** Let $m \geq 1$ and $\theta \in \R$ with $\sin \theta \neq 0$. De Moivre's formula and the binomial theorem give

$$
\cos\big( (2m+1)\theta \big) + i \sin\big( (2m+1)\theta \big) = (\cos \theta + i \sin \theta)^{2m+1} = \sum_{p=0}^{2m+1} \binom{2m+1}{p} \cos^{2m+1-p} \theta \, (i \sin \theta)^p.
$$

The imaginary terms are those with odd index $p = 2j + 1$, with $i^{2j+1} = (-1)^j i$. Taking imaginary parts and factoring out $\sin^{2m+1} \theta$:

$$
\sin\big( (2m+1)\theta \big) = \sum_{j=0}^{m} (-1)^j \binom{2m+1}{2j+1} \cos^{2m-2j} \theta \, \sin^{2j+1} \theta = \sin^{2m+1} \theta \; P\big( \cot^2 \theta \big),
$$

where $P = \sum_{j=0}^{m} (-1)^j \binom{2m+1}{2j+1} X^{m-j} = \binom{2m+1}{1} X^m - \binom{2m+1}{3} X^{m-1} + \cdots$, of degree $m$. For $\theta_k = \frac{k\pi}{2m+1}$ with $k \in \{1, \dots, m\}$, $\sin\big( (2m+1)\theta_k \big) = \sin(k\pi) = 0$ and $\sin \theta_k \neq 0$, so $P(\cot^2 \theta_k) = 0$. The $\theta_k$ are distinct in $\left( 0, \frac{\pi}{2} \right)$, where $\cot^2$ is strictly decreasing: the $m$ real numbers $\cot^2 \theta_k$ are distinct. They are therefore **all** the roots of $P$, which has degree $m$. By Vieta's formulas:

$$
\sum_{k=1}^{m} \cot^2 \theta_k = \frac{\binom{2m+1}{3}}{\binom{2m+1}{1}} = \frac{(2m+1)(2m)(2m-1)}{6(2m+1)} = \frac{m(2m-1)}{3}. \qquad (2)
$$

**Step 3: squeezing the partial sum.** Apply (1) at $x = \theta_k$ and sum for $k$ from $1$ to $m$, with $\frac{1}{\theta_k^2} = \frac{(2m+1)^2}{\pi^2 k^2}$ and (2):

$$
\frac{m(2m-1)}{3} < \frac{(2m+1)^2}{\pi^2} \sum_{k=1}^{m} \frac{1}{k^2} < m + \frac{m(2m-1)}{3} = \frac{2m(m+1)}{3}.
$$

Multiplying by $\frac{\pi^2}{(2m+1)^2}$:

$$
\frac{\pi^2}{6} \cdot \frac{2m(2m-1)}{(2m+1)^2} < \sum_{k=1}^{m} \frac{1}{k^2} < \frac{\pi^2}{6} \cdot \frac{4m(m+1)}{(2m+1)^2}.
$$

Both fractions tend to $1$ as $m \to +\infty$. By squeezing, $\sum_{k=1}^{m} \frac{1}{k^2} \to \frac{\pi^2}{6}$.

## Remarks

- **Consequences.** Splitting even and odd indices, $\sum_{n \geq 0} \frac{1}{(2n+1)^2} = \frac{\pi^2}{6} - \frac{1}{4} \cdot \frac{\pi^2}{6} = \frac{\pi^2}{8}$, and $\sum_{n \geq 1} \frac{(-1)^{n+1}}{n^2} = \frac{\pi^2}{12}$.
- **Other proofs.** Fourier series (Parseval's identity applied to $x \mapsto x$ on $[-\pi, \pi]$, see [Fourier series](/en/fourier-series)), a double integral over $[0, 1]^2$, or Euler's infinite product for $\frac{\sin x}{x}$. More generally, $\zeta(2p)$ is a rational multiple of $\pi^{2p}$; by contrast almost nothing is known about $\zeta(3)$, except that it is irrational (Apéry, 1978).

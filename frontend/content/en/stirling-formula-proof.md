---
title: Stirling's formula: proof with Wallis integrals
kind: proof
french: formule-de-stirling
levels: First and second year of university (L1, L2, MPSI)
description: A complete proof of Stirling's formula n! ~ √(2πn)(n/e)^n, with a telescoping series for the constant and Wallis integrals to identify √(2π).
updated: 2026-12-15
---

## Statement

> **Theorem (Stirling).** As $n \to +\infty$,
>
> $$
> n! \sim \sqrt{2\pi n} \left( \frac{n}{e} \right)^n.
> $$

## Idea

First show that $n! \sim C \sqrt{n} \left( \frac{n}{e} \right)^n$ for some constant $C > 0$, by studying a telescoping series. Then identify $C = \sqrt{2\pi}$ using the Wallis integrals, for which we know both an equivalent and an expression with factorials.

## Proof

**Step 1: existence of the constant.** Let $u_n = \dfrac{n! \, e^n}{n^{n + 1/2}}$ for $n \geq 1$. Then

$$
\frac{u_{n+1}}{u_n} = e \left( \frac{n}{n+1} \right)^{n + 1/2}, \qquad \ln \frac{u_{n+1}}{u_n} = 1 - \left( n + \frac{1}{2} \right) \ln\left( 1 + \frac{1}{n} \right).
$$

With $\ln(1 + h) = h - \frac{h^2}{2} + \frac{h^3}{3} + O(h^4)$ for $h = \frac{1}{n}$:

$$
\left( n + \frac{1}{2} \right) \left( \frac{1}{n} - \frac{1}{2n^2} + \frac{1}{3n^3} + O\left( \frac{1}{n^4} \right) \right) = 1 + \left( \frac{1}{3} - \frac{1}{4} \right) \frac{1}{n^2} + O\left( \frac{1}{n^3} \right) = 1 + \frac{1}{12 n^2} + O\left( \frac{1}{n^3} \right).
$$

So $\ln u_{n+1} - \ln u_n = -\frac{1}{12n^2} + O\left( \frac{1}{n^3} \right) = O\left( \frac{1}{n^2} \right)$: the telescoping series $\sum (\ln u_{n+1} - \ln u_n)$ converges absolutely, so $(\ln u_n)$ converges to a real number $L$, and $u_n \to C = e^L > 0$. In other words:

$$
n! \sim C \sqrt{n} \left( \frac{n}{e} \right)^n.
$$

**Step 2: Wallis integrals.** Let $W_n = \int_0^{\pi/2} \sin^n t \, dt$. Then $W_0 = \frac{\pi}{2}$, $W_1 = 1$, and $W_n > 0$. Integration by parts ($u = \sin^{n+1} t$, $v' = \sin t$) gives, for $n \geq 0$, $W_{n+2} = (n+1)(W_n - W_{n+2})$, that is

$$
W_{n+2} = \frac{n+1}{n+2} W_n.
$$

*Equivalent.* Since $0 \leq \sin t \leq 1$ on $\left[ 0, \frac{\pi}{2} \right]$, the sequence $(W_n)$ is nonincreasing; so $\frac{n+1}{n+2} = \frac{W_{n+2}}{W_n} \leq \frac{W_{n+1}}{W_n} \leq 1$, and $W_{n+1} \sim W_n$. Moreover the sequence $(n+1) W_{n+1} W_n$ is constant (by the recurrence), equal to $W_1 W_0 = \frac{\pi}{2}$. So $n W_n^2 \sim (n+1) W_{n+1} W_n = \frac{\pi}{2}$, and

$$
W_n \sim \sqrt{\frac{\pi}{2n}}.
$$

*Exact expression.* Iterating the recurrence from $W_0$:

$$
W_{2p} = \frac{2p - 1}{2p} \cdot \frac{2p - 3}{2p - 2} \cdots \frac{1}{2} \cdot \frac{\pi}{2} = \frac{(2p)!}{2^{2p} (p!)^2} \cdot \frac{\pi}{2},
$$

multiplying numerator and denominator by $(2p)(2p - 2) \cdots 2 = 2^p p!$.

**Step 3: identifying $C$.** By step 1, $(2p)! \sim C \sqrt{2p} \left( \frac{2p}{e} \right)^{2p}$ and $(p!)^2 \sim C^2 p \left( \frac{p}{e} \right)^{2p}$. Hence

$$
W_{2p} \sim \frac{\pi}{2} \cdot \frac{C \sqrt{2p} \, 2^{2p} p^{2p} e^{-2p}}{2^{2p} \, C^2 p \, p^{2p} e^{-2p}} = \frac{\pi \sqrt{2}}{2 C \sqrt{p}}.
$$

Step 2 also gives $W_{2p} \sim \sqrt{\frac{\pi}{4p}} = \frac{\sqrt{\pi}}{2\sqrt{p}}$. By uniqueness of the limit of $\sqrt{p} \, W_{2p}$, $\frac{\pi\sqrt{2}}{2C} = \frac{\sqrt{\pi}}{2}$, that is $C = \sqrt{2\pi}$.

## Remarks

- The computation of step 1 gives more: $\ln u_n = L + \sum_{k \geq n} \left( \frac{1}{12k^2} + O\left( \frac{1}{k^3} \right) \right) = L + \frac{1}{12n} + O\left( \frac{1}{n^2} \right)$, hence $n! = \sqrt{2\pi n} \left( \frac{n}{e} \right)^n \left( 1 + \frac{1}{12n} + O\left( \frac{1}{n^2} \right) \right)$.
- **Applications.** $\binom{2n}{n} \sim \frac{4^n}{\sqrt{\pi n}}$; the probability that a simple random walk returns to $0$ at time $2n$ is $\binom{2n}{n} 4^{-n} \sim \frac{1}{\sqrt{\pi n}}$, the general term of a divergent series.

See also: [Standard limits and asymptotic equivalents](/en/standard-limits-and-asymptotic-equivalents) and [Gaussian integral: proof that ∫ e^(−x²) dx = √π](/en/gaussian-integral-proof).

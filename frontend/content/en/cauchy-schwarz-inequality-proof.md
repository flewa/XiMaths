---
title: Cauchy–Schwarz inequality: statement and proof
kind: proof
french: inegalite-de-cauchy-schwarz
levels: First year of university (L1, MPSI)
description: Proof of the Cauchy–Schwarz inequality with the discriminant of a quadratic, the equality case, and the versions for sums and integrals.
updated: 2026-12-15
---

## Statement

> **Theorem (Cauchy–Schwarz inequality).** Let $E$ be a real inner product space, with inner product $\langle \cdot, \cdot \rangle$ and norm $\|x\| = \sqrt{\langle x, x \rangle}$. For all $x, y \in E$:
>
> $$
> |\langle x, y \rangle| \leq \|x\| \, \|y\|,
> $$
>
> with equality if and only if $x$ and $y$ are linearly dependent.

Applied to $\R^n$ with the usual inner product, then to $\mathcal{C}([a, b], \R)$ with $\langle f, g \rangle = \int_a^b fg$, it gives

$$
\left( \sum_{k=1}^{n} a_k b_k \right)^2 \leq \sum_{k=1}^{n} a_k^2 \sum_{k=1}^{n} b_k^2, \qquad \left( \int_a^b f g \right)^2 \leq \int_a^b f^2 \int_a^b g^2.
$$

## Idea

For $y \neq 0$, the function $\lambda \mapsto \|x + \lambda y\|^2$ is a quadratic polynomial in $\lambda$, nonnegative on $\R$: its discriminant is therefore nonpositive. That is exactly the inequality.

## Proof

If $y = 0$, both sides vanish and $x$, $y$ are linearly dependent: everything holds. Assume from now on that $y \neq 0$.

For every real $\lambda$, by bilinearity and symmetry of the inner product,

$$
0 \leq \|x + \lambda y\|^2 = \langle x + \lambda y, x + \lambda y \rangle = \|y\|^2 \lambda^2 + 2 \langle x, y \rangle \lambda + \|x\|^2.
$$

Since $\|y\|^2 > 0$, this is a quadratic polynomial in $\lambda$ taking only nonnegative values. It has at most one real root, so its discriminant is nonpositive:

$$
\Delta = 4 \langle x, y \rangle^2 - 4 \|x\|^2 \|y\|^2 \leq 0,
$$

that is $\langle x, y \rangle^2 \leq \|x\|^2 \|y\|^2$. Taking square roots, $|\langle x, y \rangle| \leq \|x\| \, \|y\|$.

*Equality case.* If $x = \mu y$, then $|\langle x, y \rangle| = |\mu| \, \|y\|^2 = \|x\| \, \|y\|$. Conversely, if $|\langle x, y \rangle| = \|x\| \, \|y\|$, then $\Delta = 0$: the polynomial has a double root $\lambda_0$, for which $\|x + \lambda_0 y\|^2 = 0$. By definiteness of the inner product, $x + \lambda_0 y = 0$, so $x = -\lambda_0 y$: $x$ and $y$ are linearly dependent.

## Remarks

- It implies the **triangle inequality** $\|x + y\| \leq \|x\| + \|y\|$: expand $\|x + y\|^2 = \|x\|^2 + 2\langle x, y \rangle + \|y\|^2$ and bound $\langle x, y \rangle$ by $\|x\| \, \|y\|$. This is what makes $\|\cdot\|$ a norm.
- Without absolute values, $\langle x, y \rangle = \|x\| \, \|y\|$ holds if and only if one of the vectors is a **nonnegative** multiple of the other.
- For a Hermitian inner product on a complex vector space the statement still holds; in the proof, replace $\lambda$ by $\lambda e^{i\theta}$, with $\theta$ chosen so that $e^{-i\theta}\langle x, y \rangle$ is a nonnegative real number.
- The proof only uses the **positivity** of the inner product: the inequality holds for any positive semidefinite symmetric bilinear form, for instance $(X, Y) \mapsto E(XY)$ for random variables, which gives $|\operatorname{Cov}(X, Y)| \leq \sigma(X) \sigma(Y)$.

See also: [Real inner product spaces](/en/real-inner-product-spaces), [Classic inequalities](/en/classic-inequalities) and [Hölder's and Minkowski's inequalities](/en/holder-and-minkowski-inequalities-proof).

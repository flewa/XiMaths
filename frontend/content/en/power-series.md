---
title: Power series
kind: sheet
french: series-entieres
levels: Second year of university (L2, MP)
description: Power series summary: Abel's lemma and radius of convergence, ratio test and comparison, sum and Cauchy product, term-by-term differentiation and integration, analytic functions, standard expansions and methods.
---

## Setting and notation

Throughout this sheet, $(a_n)_{n \in \N}$ and $(b_n)_{n \in \N}$ are sequences of complex numbers. The **power series** with coefficients $(a_n)$ is the series of functions $\sum a_n z^n$, where the variable $z$ ranges over $\C$. For $r > 0$, $D(0, r) = \{ z \in \C : |z| < r \}$ is the open disc with center $0$ and radius $r$, and $\overline{D}(0, r) = \{ z \in \C : |z| \leq r \}$ the closed disc; we set $D(0, +\infty) = \C$.

## Radius of convergence

> **[Abel's lemma](/en/abel-lemma-radius-of-convergence).** Let $z_0 \in \C$ be such that the sequence $(a_n z_0^n)_{n \in \N}$ is bounded. Then, for every $z \in \C$ with $|z| < |z_0|$, the series $\sum a_n z^n$ converges absolutely.

> **Definition (radius of convergence).** The radius of convergence of the power series $\sum a_n z^n$ is
>
> $$
> R = \sup \left\{ r \in \R_+ : \text{the sequence } (a_n r^n)_{n \in \N} \text{ is bounded} \right\} \in [0, +\infty].
> $$
>
> The set contains $0$, so the supremum exists in $[0, +\infty]$.

> **Theorem.** Let $R$ be the radius of convergence of $\sum a_n z^n$ and $z \in \C$.
>
> 1. If $|z| < R$, the series $\sum a_n z^n$ converges absolutely.
> 2. If $|z| > R$, the sequence $(a_n z^n)$ is unbounded; the series $\sum a_n z^n$ diverges.

The disc $D(0, R)$ is called the **open disc of convergence**; for a real variable, we speak of the **open interval of convergence** $(-R, R)$.

**On the circle $|z| = R$, nothing can be said in general.** The following three series have radius $1$:

- $\sum z^n$ diverges at every point of the circle $|z| = 1$;
- $\sum \frac{z^n}{n^2}$ converges absolutely at every point of the circle $|z| = 1$;
- $\sum_{n \geq 1} \frac{z^n}{n}$ diverges at $z = 1$ and converges at $z = -1$.

## Finding a radius of convergence

> **Proposition (ratio test).** Assume $a_n \neq 0$ from some index on and
>
> $$
> \frac{|a_{n+1}|}{|a_n|} \xrightarrow[n \to +\infty]{} \ell \in [0, +\infty].
> $$
>
> Then $R = \frac{1}{\ell}$, with the conventions $\frac{1}{0} = +\infty$ and $\frac{1}{+\infty} = 0$.

> **Proposition (comparison).** Let $R_a$ and $R_b$ be the radii of convergence of $\sum a_n z^n$ and $\sum b_n z^n$.
>
> 1. If $a_n = O(b_n)$ as $n \to +\infty$ (in particular if $|a_n| \leq |b_n|$ from some index on), then $R_a \geq R_b$.
> 2. If $a_n \sim b_n$ as $n \to +\infty$, then $R_a = R_b$.

> **Proposition (a well-chosen point).** Let $R$ be the radius of convergence of $\sum a_n z^n$ and $z_0 \in \C$.
>
> 1. If the sequence $(a_n z_0^n)$ is bounded (in particular if $\sum a_n z_0^n$ converges), then $R \geq |z_0|$.
> 2. If the sequence $(a_n z_0^n)$ is unbounded, or if the series $\sum a_n z_0^n$ diverges, then $R \leq |z_0|$.
> 3. If $\sum a_n z_0^n$ converges without converging absolutely, then $R = |z_0|$.

**Method.** For a "lacunary" series such as $\sum a_n z^{2n}$, the odd coefficients are zero: do not apply the ratio test to the coefficients, but the ratio test for numerical series to the general term $u_n(z) = a_n z^{2n}$, for fixed $z \neq 0$.

## Operations

> **Proposition.** Let $R_a$ and $R_b$ be the radii of convergence of $\sum a_n z^n$ and $\sum b_n z^n$.
>
> 1. **Sum.** The radius $R$ of $\sum (a_n + b_n) z^n$ satisfies $R \geq \min(R_a, R_b)$, with equality if $R_a \neq R_b$; and for $|z| < \min(R_a, R_b)$, $\sum_{n=0}^{+\infty} (a_n + b_n) z^n = \sum_{n=0}^{+\infty} a_n z^n + \sum_{n=0}^{+\infty} b_n z^n$.
> 2. **Cauchy product.** Let $c_n = \sum_{k=0}^{n} a_k b_{n-k}$. The radius of $\sum c_n z^n$ is at least $\min(R_a, R_b)$, and for $|z| < \min(R_a, R_b)$:
>
> $$
> \sum_{n=0}^{+\infty} c_n z^n = \left( \sum_{n=0}^{+\infty} a_n z^n \right) \left( \sum_{n=0}^{+\infty} b_n z^n \right).
> $$

> **Proposition.** The power series $\sum a_n z^n$, $\sum_{n \geq 1} n a_n z^{n-1}$ and $\sum \frac{a_n}{n+1} z^{n+1}$ have the same radius of convergence.

## Regularity of the sum

> **Theorem (normal convergence).** If $R > 0$, the series of functions $\sum a_n z^n$ converges normally on every closed disc $\overline{D}(0, r)$ with $0 \leq r < R$. Its sum is therefore continuous on the open disc $D(0, R)$.

In the rest of this section, $R > 0$ and $f : (-R, R) \to \C$ is defined by $f(x) = \sum_{n=0}^{+\infty} a_n x^n$.

> **Theorem (term-by-term differentiation).** The function $f$ is $\mathcal{C}^\infty$ on $(-R, R)$ and, for every $k \in \N$ and every $x \in (-R, R)$,
>
> $$
> f^{(k)}(x) = \sum_{n=k}^{+\infty} \frac{n!}{(n-k)!} \, a_n x^{n-k}.
> $$
>
> In particular, $a_n = \dfrac{f^{(n)}(0)}{n!}$ for every $n \in \N$.

> **Theorem (term-by-term integration).** The function $F : x \mapsto \sum_{n=0}^{+\infty} \frac{a_n}{n+1} x^{n+1}$ is defined on $(-R, R)$; it is the antiderivative of $f$ on $(-R, R)$ that vanishes at $0$.

> **Corollary (uniqueness of coefficients).** If there is $r > 0$ such that both series have radius at least $r$ and $\sum_{n=0}^{+\infty} a_n x^n = \sum_{n=0}^{+\infty} b_n x^n$ for every $x \in (-r, r)$, then $a_n = b_n$ for every $n \in \N$.

Consequence: if $f$ is even, its odd coefficients are zero; if it is odd, its even coefficients are zero.

## Functions given by a power series

> **Definition.** Let $r \in (0, +\infty]$. A function $f : (-r, r) \to \C$ is **expandable in a power series on $(-r, r)$** if there is a power series $\sum a_n x^n$ with radius at least $r$ such that $f(x) = \sum_{n=0}^{+\infty} a_n x^n$ for every $x \in (-r, r)$.

Such a function is $\mathcal{C}^\infty$ on $(-r, r)$, and the series is necessarily its **Taylor series** at $0$: $a_n = \frac{f^{(n)}(0)}{n!}$.

**Warning: a $\mathcal{C}^\infty$ function is not always expandable in a power series.** The function $f$ defined on $\R$ by $f(x) = e^{-1/x^2}$ if $x \neq 0$ and $f(0) = 0$ is $\mathcal{C}^\infty$ and satisfies $f^{(n)}(0) = 0$ for every $n$; its Taylor series at $0$ is zero, while $f$ vanishes only at $0$. It is not expandable in a power series on any interval $(-r, r)$ with $r > 0$.

> **Proposition (criterion via the Taylor remainder).** Let $f$ be $\mathcal{C}^\infty$ on $(-r, r)$. Then $f$ is expandable in a power series on $(-r, r)$ if and only if, for every $x \in (-r, r)$,
>
> $$
> f(x) - \sum_{k=0}^{n} \frac{f^{(k)}(0)}{k!} x^k \xrightarrow[n \to +\infty]{} 0.
> $$

## Standard expansions

With, in parentheses, where each equality holds:

$$
e^z = \sum_{n=0}^{+\infty} \frac{z^n}{n!} \quad (z \in \C), \qquad \frac{1}{1-z} = \sum_{n=0}^{+\infty} z^n \quad (z \in \C, \ \lvert z \rvert < 1),
$$

$$
\cos x = \sum_{n=0}^{+\infty} \frac{(-1)^n x^{2n}}{(2n)!}, \qquad \sin x = \sum_{n=0}^{+\infty} \frac{(-1)^n x^{2n+1}}{(2n+1)!} \qquad (x \in \R),
$$

$$
\cosh x = \sum_{n=0}^{+\infty} \frac{x^{2n}}{(2n)!}, \qquad \sinh x = \sum_{n=0}^{+\infty} \frac{x^{2n+1}}{(2n+1)!} \qquad (x \in \R),
$$

$$
\ln(1+x) = \sum_{n=1}^{+\infty} \frac{(-1)^{n-1}}{n} x^n, \qquad \arctan x = \sum_{n=0}^{+\infty} \frac{(-1)^n}{2n+1} x^{2n+1} \qquad (x \in (-1, 1)),
$$

$$
(1+x)^\alpha = 1 + \sum_{n=1}^{+\infty} \frac{\alpha (\alpha - 1) \cdots (\alpha - n + 1)}{n!} x^n \qquad (\alpha \in \R, \ x \in (-1, 1)).
$$

The radii of convergence are $+\infty$ for $e^z$, $\cos$, $\sin$, $\cosh$ and $\sinh$, and $1$ for $\frac{1}{1-z}$, $\ln(1+x)$ and $\arctan x$. For $(1+x)^\alpha$, the radius is $1$ if $\alpha \notin \N$, and $+\infty$ if $\alpha \in \N$ (the sum is then a polynomial).

## Methods

- **Computing a sum.** Reduce to a standard expansion by term-by-term differentiation or integration (on the open interval of convergence), partial fraction decomposition, or Cauchy product.
- **Showing that a function is expandable in a power series.** Either obtain it by operations on the standard expansions, or find a linear differential equation it satisfies, look for the solutions given by a power series (recurrence relation on the coefficients, computation of the radius), then conclude by uniqueness of the solution of an initial value problem, on the interval where the linear Cauchy–Lipschitz theorem applies.
- **The equalities hold a priori only on the open interval of convergence.** An equality at an endpoint ($x = \pm R$) requires an extra argument (for instance [Abel's theorem](/en/abel-theorem-radial-limit-proof), or uniform convergence on $[0, R]$).

## Common mistakes

- Concluding about convergence at a point $z$ with $|z| = R$ without studying it.
- Applying the ratio test to the coefficients when infinitely many of them are zero, or when the ratio $\frac{|a_{n+1}|}{|a_n|}$ has no limit: the test then says nothing.
- Confusing "the Taylor series of $f$ converges" with "$f$ equals the sum of its Taylor series".

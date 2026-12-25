---
title: Abel's lemma and radius of convergence: proof
kind: proof
french: lemme-d-abel-rayon-de-convergence
levels: Second year of university (L2, MP)
description: Proof of Abel's lemma and the radius of convergence of a power series: absolute convergence inside the disc, divergence outside, normal convergence.
updated: 2026-12-15
---

## Statement

> **Abel's lemma.** Let $(a_n)$ be a complex sequence and $z_0 \in \C$ such that the sequence $(a_n z_0^n)$ is bounded. Then, for every $z \in \C$ with $|z| < |z_0|$, the series $\sum a_n z^n$ converges absolutely.

> **Theorem (radius of convergence).** Let $R = \sup \{ r \geq 0 : (a_n r^n) \text{ is bounded} \} \in [0, +\infty]$. Then:
>
> 1. if $|z| < R$, the series $\sum a_n z^n$ converges absolutely;
> 2. if $|z| > R$, its general term does not tend to $0$, so it diverges;
> 3. for every $r \in [0, R)$, it converges normally on the closed disc $\overline{D}(0, r)$.

## Idea

If $(a_n z_0^n)$ is bounded by $M$, then $|a_n z^n| \leq M q^n$ with $q = \frac{|z|}{|z_0|} < 1$: compare with a geometric series. Everything else follows from this lemma and the definition of $R$ as a supremum.

## Proof

**Abel's lemma.** If $z_0 = 0$, there is no $z$ with $|z| < |z_0|$. Otherwise let $M$ be such that $|a_n z_0^n| \leq M$ for every $n$, and $|z| < |z_0|$. Then

$$
\lvert a_n z^n \rvert = |a_n z_0^n| \left| \frac{z}{z_0} \right|^n \leq M q^n, \qquad q = \frac{|z|}{|z_0|} \in [0, 1).
$$

The geometric series $\sum M q^n$ converges, so $\sum |a_n z^n|$ converges by comparison of series with nonnegative terms.

The set $\{ r \geq 0 : (a_n r^n) \text{ bounded} \}$ contains $0$, so $R$ is well defined in $[0, +\infty]$. It is moreover an interval: if $(a_n r^n)$ is bounded and $0 \leq r' \leq r$, then $|a_n r'^n| \leq |a_n r^n|$.

**Point 1.** Let $|z| < R$. By definition of the supremum, there is $r$ with $|z| < r$ such that $(a_n r^n)$ is bounded. Abel's lemma with $z_0 = r$ gives the absolute convergence of $\sum a_n z^n$.

**Point 2.** Let $|z| > R$. If $(a_n z^n)$ tended to $0$, it would be bounded, hence so would $(a_n |z|^n)$, and $|z|$ would belong to the set whose supremum is $R$: $|z| \leq R$, a contradiction. The general term does not tend to $0$: the series diverges.

**Point 3.** Let $r \in [0, R)$. Choose $\rho$ with $r < \rho < R$ such that $(a_n \rho^n)$ is bounded by $M$. For $|z| \leq r$:

$$
\lvert a_n z^n \rvert \leq |a_n| r^n = |a_n \rho^n| \left( \frac{r}{\rho} \right)^n \leq M \left( \frac{r}{\rho} \right)^n.
$$

The bound does not depend on $z$ and is the general term of a convergent geometric series: the convergence is normal on $\overline{D}(0, r)$.

## Remarks

- **On the circle $|z| = R$, anything can happen.** $\sum z^n$ diverges at every point of the unit circle; $\sum \frac{z^n}{n^2}$ converges absolutely at every point; $\sum \frac{z^n}{n}$ converges at every point except $z = 1$.
- **The convergence is not normal on the open disc in general**: for $\sum z^n$, $\sup_{|z| < 1} |z^n| = 1$. This is why one works on the closed discs $\overline{D}(0, r)$, $r < R$; continuity of the sum on the open disc follows, since every point of the open disc lies inside one of them.
- **In practice:** if $\left| \frac{a_{n+1}}{a_n} \right| \to \ell \in [0, +\infty]$, then $R = \frac{1}{\ell}$ (ratio test), with the conventions $\frac{1}{0} = +\infty$ and $\frac{1}{+\infty} = 0$.

See also: [Power series](/en/power-series) and [Abel's theorem on the radial limit of a power series: proof](/en/abel-theorem-radial-limit-proof).
